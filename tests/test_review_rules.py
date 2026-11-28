import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest
import review_rules

SCRIPT = Path(review_rules.__file__)


@pytest.mark.parametrize("host", ["codex", "claude"])
def test_no_project_selection_needs_no_host(tmp_path: Path, host: str) -> None:
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    check = subprocess.run(
        [sys.executable, "-I", str(SCRIPT), "--host", host],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
        timeout=10,
    )
    assert json.loads(check.stdout)["rules"] == []


@pytest.mark.parametrize("host", ["codex", "claude"])
def test_mixed_project_excludes_global_install_and_reports_missing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, host: str
) -> None:
    project = tmp_path / "consumer"
    config = project / (
        ".codex/config.toml" if host == "codex" else ".claude/settings.json"
    )
    config.parent.mkdir(parents=True)
    wanted = ["python@demo", "rust@demo", "missing@demo"]
    text = (
        "".join(f'[plugins."{name}"]\nenabled=true\n' for name in wanted)
        if host == "codex"
        else json.dumps({"enabledPlugins": dict.fromkeys(wanted, True)})
    )
    config.write_text(text, encoding="utf-8")
    payloads = []
    for name in ("python", "rust", "unrelated"):
        root = tmp_path / "plugins/cache/demo" / name / "1"
        rules = root / "standards/convention"
        rules.mkdir(parents=True)
        (rules / "error.md").write_bytes(name.encode("utf-8"))
        payloads.append(
            {
                "id": f"{name}@demo",
                "pluginId": f"{name}@demo",
                "version": "1",
                "marketplaceName": "demo",
                "name": name,
                "enabled": True,
                "scope": "local",
                "projectPath": str(project),
                "installPath": str(root),
            }
        )
    inventory = {"installed": payloads} if host == "codex" else payloads

    def inventory_in_target(cwd: Path, program: str, *args: str) -> str:
        assert cwd == project
        return str(project) if program == "git" else json.dumps(inventory)

    monkeypatch.setattr(review_rules, "run", inventory_in_target)
    result = review_rules.resolve(host, project, tmp_path)
    assert result["selected"] == sorted(wanted)
    assert result["gaps"] and "missing@demo" in str(result["gaps"])
    rules_out = result["rules"]
    assert isinstance(rules_out, list)
    assert [(row["plugin"], row["sha256"]) for row in rules_out] == [
        (f"{name}@demo", hashlib.sha256(name.encode()).hexdigest())
        for name in ("python", "rust")
    ]


def test_subtree_disable_overrides_codex_root(tmp_path: Path) -> None:
    child = tmp_path / "crates"
    for folder, active in [(tmp_path, "true"), (child, "false")]:
        path = folder / ".codex/config.toml"
        path.parent.mkdir(parents=True)
        path.write_text(
            f'[plugins."python@demo"]\nenabled = {active}\n', encoding="utf-8"
        )
    assert review_rules.selections("codex", tmp_path, tmp_path) == {"python@demo"}
    assert review_rules.selections("codex", tmp_path, child) == set()
