"""Locate installed conventions selected by the target Git checkout."""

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


def selections(host: str, root: Path, cwd: Path) -> set[str]:
    enabled: dict[str, bool] = {}
    if host == "claude":
        for name in ("settings.json", "settings.local.json"):
            path = root / ".claude" / name
            if path.is_file():
                entries = json.loads(path.read_text(encoding="utf-8-sig"))
                enabled.update(entries.get("enabledPlugins", {}))
    else:
        directory = root
        for component in (".", *cwd.relative_to(root).parts):
            directory = directory / component
            path = directory / ".codex/config.toml"
            if path.is_file():
                entries = tomllib.loads(path.read_text(encoding="utf-8"))
                for identity, settings in entries.get("plugins", {}).items():
                    if "enabled" in settings:
                        enabled[identity] = settings["enabled"]
    return {identity for identity, active in enabled.items() if active is True}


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
        return codex_home.joinpath("plugins", "cache", *parts)

    matches_by_scope: dict[tuple[int, int], list[dict[str, Any]]] = {}
    for row in inventory:
        if row.get("id") != identity:
            continue
        scope = row.get("scope")
        if scope in ("local", "project"):
            owner = row.get("projectPath")
            if not owner or not cwd.is_relative_to(Path(owner).resolve()):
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
        [binary, *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
        timeout=45,
    )
    return result.stdout


def resolve(host: str, cwd: Path, codex_home: Path) -> dict[str, object]:
    cwd = cwd.resolve(strict=True)
    root = Path(run(cwd, "git", "rev-parse", "--show-toplevel").strip()).resolve()
    wanted = selections(host, root, cwd)
    rules = []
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
                for path in sorted((package / "standards/convention").glob("*.md")):
                    if not path.resolve().is_relative_to(package):
                        raise ValueError(
                            f"convention outside installed package: {path}"
                        )
                    rules.append(
                        {
                            "plugin": identity,
                            "path": str(path),
                            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                        }
                    )
            except (KeyError, OSError, ValueError) as error:
                gaps.append(f"{identity}: {error}")
    manifest = root / ".tjentic/standards.toml"
    return {
        "scope": str(cwd),
        "selected": sorted(wanted),
        "rules": rules,
        "standards_manifest": str(manifest) if manifest.is_file() else None,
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
