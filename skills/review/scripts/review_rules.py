"""Read the convention skills of active plugins selected by the target Git checkout."""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path
from typing import Any

type Rules = dict[str, list[dict[str, str]]]


def selections(host: str, root: Path, cwd: Path) -> set[str]:
    enabled: dict[str, bool] = {}
    if host == "claude":
        for name in ("settings.json", "settings.local.json"):
            path = root / ".claude" / name
            if path.is_file():
                entries = json.loads(path.read_text(encoding="utf-8-sig"))
                if not isinstance(entries, dict):
                    raise ValueError(f"invalid Claude settings: {path}")
                plugins = entries.get("enabledPlugins", {})
                if not isinstance(plugins, dict):
                    raise ValueError(f"invalid enabledPlugins in {path}")
                enabled.update(plugins)
    else:
        directory = root
        for component in (".", *cwd.relative_to(root).parts):
            directory = directory / component
            path = directory / ".codex/config.toml"
            if path.is_file():
                entries = tomllib.loads(path.read_text(encoding="utf-8"))
                plugins = entries.get("plugins", {})
                if not isinstance(plugins, dict):
                    raise ValueError(f"invalid plugins table in {path}")
                for identity, settings in plugins.items():
                    if not isinstance(settings, dict):
                        raise ValueError(f"invalid settings for {identity} in {path}")
                    if "enabled" in settings:
                        enabled[identity] = settings["enabled"]
    if not all(isinstance(value, bool) for value in enabled.values()):
        raise ValueError(f"expected boolean plugin selections in {cwd}")
    return {identity for identity, active in enabled.items() if active}


def installed_root(
    host: str,
    identity: str,
    inventory: list[dict[str, Any]],
    cwd: Path,
    codex_home: Path,
) -> Path:
    if host == "codex":
        matches = [row for row in inventory if row.get("pluginId") == identity]
        if len(matches) != 1 or matches[0].get("enabled") is not True:
            raise ValueError("missing, disabled, or ambiguous in the Codex inventory")
        row = matches[0]
        parts = (row["marketplaceName"], row["name"], row["version"])
        if any(
            not isinstance(p, str) or not p or Path(p).name != p or p in {".", ".."}
            for p in parts
        ):
            raise ValueError("invalid installed plugin identity")
        market, name, _ = parts
        if f"{name}@{market}" != identity:
            raise ValueError("inconsistent installed plugin identity")
        cache = (codex_home / "plugins/cache").resolve()
        package = cache.joinpath(*parts)
        if package.resolve() != package:
            raise ValueError("installed identity redirects to another package path")
        return package

    matches_by_scope: dict[tuple[int, int], list[dict[str, Any]]] = {}
    for row in inventory:
        if row.get("id") != identity:
            continue
        scope = row.get("scope")
        if scope in ("local", "project"):
            owner = row.get("projectPath")
            if not isinstance(owner, str) or not Path(owner).is_absolute():
                continue
            if not cwd.is_relative_to(Path(owner).resolve()):
                continue
            rank = (len(Path(owner).resolve().parts), int(scope == "local"))
        elif scope in ("managed", "user"):
            rank = (sys.maxsize if scope == "managed" else -1, 0)
        else:
            continue
        matches_by_scope.setdefault(rank, []).append(row)
    matches = matches_by_scope[max(matches_by_scope)] if matches_by_scope else []
    if len(matches) != 1 or matches[0].get("enabled") is not True:
        raise ValueError("missing, disabled, or ambiguous in the Claude inventory")
    location = matches[0].get("readFromFolder") or matches[0].get("installPath")
    if not isinstance(location, str) or not Path(location).is_absolute():
        raise ValueError("Claude did not report an absolute plugin root")
    return Path(location)


def run(cwd: Path, program: str, *args: str) -> str:
    binary = shutil.which(program)
    if not binary:
        raise ValueError(f"{program} is unavailable")
    result = subprocess.run(
        [Path(binary).absolute(), *args],
        cwd=cwd,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        check=True,
        timeout=45,
    )
    return result.stdout.decode("utf-8")


LOADER = "${CLAUDE_PLUGIN_ROOT}/hooks/load_markdown.py"


def add_rule(rules: Rules, origin: dict[str, str], contents: bytes) -> None:
    lines = contents.decode("utf-8-sig").replace("\r\n", "\n").split("\n")
    if lines[0] == "---" and "---" in lines[1:]:
        lines = lines[lines.index("---", 1) + 1 :]  # A session never sees frontmatter.
    body = "\n".join(lines).strip()
    if not body or "\0" in body:
        raise ValueError("expected a nonempty UTF-8 convention")
    origin["sha256"] = hashlib.sha256(contents).hexdigest()
    sources = rules.setdefault(body, [])
    if origin not in sources:
        sources.append(origin)


def convention_skills(package: Path) -> list[str]:
    """Name the skills the plugin's SessionStart hook sends as its conventions."""
    try:
        manifest = json.loads(
            (package / "hooks/hooks.json").read_text(encoding="utf-8-sig")
        )
    except FileNotFoundError:
        return []  # A selected plugin can ship only tools or skills.
    names: list[str] = []
    groups = manifest.get("hooks", {}).get("SessionStart", [])
    if not isinstance(groups, list):
        raise ValueError("invalid SessionStart hooks")
    for group in groups:
        for handler in group.get("hooks", []):
            arguments = handler.get("args", [])
            if isinstance(arguments, list) and LOADER in arguments:
                names.extend(arguments[arguments.index(LOADER) + 1 :])
    return names


def installed_rules(
    package: Path, identity: str, rules: Rules, gaps: list[str]
) -> None:
    directory = package / "skills"
    for name in convention_skills(package):
        path = directory / str(name) / "SKILL.md"
        try:
            if (
                not isinstance(name, str)
                or Path(name).name != name
                or name
                in {
                    ".",
                    "..",
                }
            ):
                raise ValueError("expected a skill name")
            if path.resolve(strict=True) != path or not path.is_file():
                raise ValueError("expected a skill file in its declared directory")
            add_rule(rules, {"plugin": identity, "path": str(path)}, path.read_bytes())
        except (OSError, ValueError, RuntimeError) as error:
            gaps.append(f"{identity} {path}: {error}")


def resolve(host: str, cwd: Path, codex_home: Path) -> dict[str, object]:
    cwd = cwd.resolve(strict=True)
    root = Path(run(cwd, "git", "rev-parse", "--show-toplevel").strip()).resolve()
    wanted = selections(host, root, cwd)
    rules: Rules = {}
    gaps = []
    if wanted:
        inventory: list[dict[str, Any]] = []
        markets = (
            sorted({key.partition("@")[2] for key in wanted})
            if host == "codex"
            else [""]
        )
        for market in markets:
            args = ["--marketplace", market] if host == "codex" else []
            try:
                data = json.loads(run(cwd, host, "plugin", "list", "--json", *args))
                if host == "codex" and not isinstance(data, dict):
                    raise ValueError("unexpected Codex plugin inventory")
                rows = data["installed"] if host == "codex" else data
                if not isinstance(rows, list) or not all(
                    isinstance(row, dict) for row in rows
                ):
                    raise ValueError("unexpected plugin inventory")
                inventory.extend(rows)
            except (OSError, KeyError, ValueError, subprocess.SubprocessError) as error:
                gaps.append(f"Could not read {host} inventory {market}: {error}")
        for identity in sorted(wanted):
            try:
                package = installed_root(
                    host, identity, inventory, cwd, codex_home
                ).resolve(strict=True)
                if not package.is_dir():
                    raise ValueError("installed plugin directory is missing")
                installed_rules(package, identity, rules, gaps)
            except (
                KeyError,
                OSError,
                ValueError,
                RuntimeError,
                AttributeError,
                TypeError,
            ) as error:
                gaps.append(f"{identity}: {error}")
    return {
        "scope": str(cwd),
        "selected": sorted(wanted),
        "rules": [
            {**sources[0], "body": body, "also_from": sources[1:]}
            for body, sources in rules.items()
        ],
        "gaps": gaps,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--host", choices=("claude", "codex"), required=True)
    args = parser.parse_args()
    try:
        codex_home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
        result = resolve(args.host, args.project, codex_home)
    except (
        OSError,
        KeyError,
        ValueError,
        TypeError,
        subprocess.SubprocessError,
    ) as error:
        print(
            f"Could not resolve standards in {args.project}: {error}", file=sys.stderr
        )
        return 1
    print(json.dumps(result, indent=2))
    return int(bool(result["gaps"]))


if __name__ == "__main__":
    raise SystemExit(main())
