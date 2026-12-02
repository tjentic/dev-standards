import hashlib
import json
import subprocess
import sys
from pathlib import Path

import codex_review
import conventions
import pytest

SCRIPT = Path(conventions.__file__)


def write_skill(root: Path, name: str, body: bytes, newline: bytes = b"\n") -> bytes:
    """Write a convention skill and return the file's bytes."""
    contents = newline.join(
        (
            b"---",
            b"name: " + name.encode("utf-8"),
            b"description: Use for " + name.encode("utf-8") + b".",
            b"---",
            b"",
            body,
        )
    )
    path = root / "skills/conventions" / name / "SKILL.md"
    path.parent.mkdir(parents=True)
    path.write_bytes(contents)
    return contents


@pytest.mark.parametrize("host", ["codex", "claude"])
def test_no_project_selection_needs_no_host(tmp_path: Path, host: str) -> None:
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    manifest = tmp_path / ".tjentic/standards.toml"
    manifest.parent.mkdir()
    manifest.write_text("unparseable external selection!", encoding="utf-8")
    check = subprocess.run(
        [sys.executable, "-I", str(SCRIPT), "--host", host],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
        timeout=10,
    )
    result = json.loads(check.stdout)
    assert result["rules"] == []
    assert result["gaps"] == []


@pytest.mark.parametrize("host", ["codex", "claude"])
def test_mixed_project_excludes_global_install_and_reports_missing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, host: str
) -> None:
    project = tmp_path / "consumer"
    config = project / (
        ".codex/config.toml" if host == "codex" else ".claude/settings.json"
    )
    config.parent.mkdir(parents=True)
    wanted = [
        "python@demo",
        "rust@demo",
        "missing@demo",
        "disabled@demo",
        "utility@demo",
    ]
    text = (
        "".join(f'[plugins."{name}"]\nenabled=true\n' for name in wanted)
        if host == "codex"
        else json.dumps({"enabledPlugins": dict.fromkeys(wanted, True)})
    )
    config.write_text(text, encoding="utf-8")
    payloads = []
    shared = {}
    for name in ("python", "rust", "unrelated", "disabled", "utility"):
        root = tmp_path / "plugins/cache/demo" / name / "1"
        if name != "utility":
            write_skill(root, "error", name.encode("utf-8"))
            newline = b"\r\n" if name == "rust" else b"\n"
            shared[name] = write_skill(root, "shared", b"common" + newline, newline)
        for relative in (
            "standards/convention/legacy.md",
            "standards/guide/example.md",
            "standards/tool/check.md",
            "skills/tasks/utility/SKILL.md",
        ):
            decoy = root / relative
            decoy.parent.mkdir(parents=True)
            decoy.write_text("nonconvention", encoding="utf-8")
        payloads.append(
            {
                "id": f"{name}@demo",
                "pluginId": f"{name}@demo",
                "version": "1",
                "marketplaceName": "demo",
                "name": name,
                "enabled": name != "disabled",
                "scope": "local",
                "projectPath": str(project),
                "installPath": str(root),
            }
        )
    inventory = {"installed": payloads} if host == "codex" else payloads

    def inventory_in_target(cwd: Path, program: str, *args: str) -> str:
        assert cwd == project
        return str(project) if program == "git" else json.dumps(inventory)

    monkeypatch.setattr(conventions, "run", inventory_in_target)
    result = conventions.resolve(host, project, tmp_path)
    assert result["selected"] == sorted(wanted)
    gaps = result["gaps"]
    assert isinstance(gaps, list)
    assert [gap.split(":", 1)[0] for gap in gaps] == ["disabled@demo", "missing@demo"]
    rules_out = result["rules"]
    assert isinstance(rules_out, list)
    assert [row["body"] for row in rules_out] == ["python", "common", "rust"]
    assert [row["plugin"] for row in rules_out] == [
        "python@demo",
        "python@demo",
        "rust@demo",
    ]
    assert rules_out[1]["sha256"] == hashlib.sha256(shared["python"]).hexdigest()
    assert rules_out[1]["also_from"] == [
        {
            "plugin": "rust@demo",
            "path": str(
                tmp_path
                / "plugins/cache/demo/rust/1/skills/conventions/shared/SKILL.md"
            ),
            "sha256": hashlib.sha256(shared["rust"]).hexdigest(),
        }
    ]


def test_subtree_disable_overrides_codex_root(tmp_path: Path) -> None:
    child = tmp_path / "crates"
    for folder, active in [(tmp_path, "true"), (child, "false")]:
        path = folder / ".codex/config.toml"
        path.parent.mkdir(parents=True)
        path.write_text(
            f'[plugins."python@demo"]\nenabled = {active}\n', encoding="utf-8"
        )
    assert conventions.selections("codex", tmp_path, tmp_path) == {"python@demo"}
    assert conventions.selections("codex", tmp_path, child) == set()


def test_scope_uses_active_claude_copy_only(tmp_path: Path) -> None:
    project = tmp_path / "project"
    rows = [
        {
            "id": "stack@m",
            "enabled": True,
            "installPath": str(tmp_path / label),
            "scope": scope,
            "projectPath": str(owner),
        }
        for label, scope, owner in [
            ("global", "user", tmp_path),
            ("other", "local", tmp_path / "sibling"),
            ("shared", "project", project),
            ("local", "local", project),
        ]
    ]
    assert (
        conventions.installed_root("claude", "stack@m", rows, project / "src", tmp_path)
        == tmp_path / "local"
    )
    rows[-1]["enabled"] = False
    with pytest.raises(ValueError, match="disabled"):
        conventions.installed_root("claude", "stack@m", rows, project, tmp_path)


def test_claude_uses_the_newest_install_recorded_for_another_folder(
    tmp_path: Path,
) -> None:
    project = tmp_path / "new-worktree"
    rows = [
        {
            "id": "stack@m",
            "enabled": True,
            "scope": "local",
            "projectPath": str(tmp_path / owner),
            "installPath": str(tmp_path / revision),
            "lastUpdated": updated,
        }
        for owner, revision, updated in [
            ("main", "old", "2026-01-01T00:00:00.000Z"),
            ("other", "new", "2026-02-01T00:00:00.000Z"),
        ]
    ]
    assert (
        conventions.installed_root("claude", "stack@m", rows, project, tmp_path)
        == tmp_path / "new"
    )
    rows.append(
        {
            "id": "stack@m",
            "enabled": True,
            "scope": "user",
            "installPath": str(tmp_path / "user"),
        }
    )
    assert (
        conventions.installed_root("claude", "stack@m", rows, project, tmp_path)
        == tmp_path / "user"
    )


def test_redirected_nonconvention_is_a_reported_gap(tmp_path: Path) -> None:
    tool = tmp_path / "standards/tool.md"
    tool.parent.mkdir()
    tool.write_text("utility body", encoding="utf-8")
    alias = tmp_path / "skills/conventions/alias/SKILL.md"
    alias.parent.mkdir(parents=True)
    try:
        alias.symlink_to(tool)
    except OSError as error:
        pytest.skip(f"file symlinks unavailable: {error}")
    write_skill(tmp_path, "valid", b"selected")
    rules: conventions.Rules = {}
    gaps: list[str] = []
    conventions.installed_rules(tmp_path, "plugin@m", rules, gaps)
    assert list(rules) == ["selected"]
    assert [gap.rsplit(": ", 1)[1] for gap in gaps] == [
        "expected a skill file in its declared directory",
    ]


@pytest.mark.parametrize("host", ["codex", "claude"])
def test_malformed_selection_fails_visibly(tmp_path: Path, host: str) -> None:
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    path = tmp_path / (
        ".codex/config.toml" if host == "codex" else ".claude/settings.json"
    )
    path.parent.mkdir()
    path.write_text("plugins = []" if host == "codex" else "[]", encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-I", str(SCRIPT), "--host", host],
        cwd=tmp_path,
        text=True,
        capture_output=True,
        check=False,
        timeout=10,
    )
    assert result.returncode == 1
    assert str(path) in result.stderr


def test_native_codex_pins_and_scopes_the_candidate(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    monkeypatch.chdir(tmp_path)

    def commit() -> str:
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=Fixture",
                "-c",
                "user.email=fixture@example.invalid",
                "-c",
                "commit.gpgSign=false",
                "-c",
                "core.hooksPath=",
                "commit",
                "--allow-empty",
                "-qm",
                "fixture",
            ],
            check=True,
        )
        return codex_review.git("rev-parse", "HEAD")

    base, head = commit(), commit()
    assert codex_review.native_target([base, head], []) == ["--base", base]
    assert codex_review.native_target([head], []) == ["--commit", head]
    paths = ["src/a file.py", "src/[literal].rs"]
    (scoped,) = codex_review.native_target([base, head], paths)
    assert all(token in scoped for token in (base, head, json.dumps(paths)))
    with pytest.raises(ValueError, match="clean checkout"):
        codex_review.native_target([head, base], [])
    (tmp_path / "untracked.txt").write_text("pending", encoding="utf-8")
    with pytest.raises(ValueError, match="clean checkout"):
        codex_review.native_target([head], [])
    assert codex_review.native_target([], []) == ["--uncommitted"]
    (working,) = codex_review.native_target([], paths)
    assert "untracked" in working and json.dumps(paths) in working
    (staged,) = codex_review.native_target([], paths, staged=True)
    assert "git diff --cached" in staged and json.dumps(paths) in staged


def test_native_child_uses_installed_identity_and_returns_its_failure(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    script = (
        tmp_path
        / "plugins/cache/local-market/dev/1/skills/tasks/review/scripts/codex_review.py"
    )
    monkeypatch.setattr(codex_review, "__file__", str(script))
    monkeypatch.setenv("CODEX_HOME", str(tmp_path))
    monkeypatch.setattr(sys, "argv", [str(script), "--uncommitted"])
    monkeypatch.setattr(codex_review, "git", lambda *_: "")

    def native(command: list[str], *, check: bool) -> subprocess.CompletedProcess[str]:
        assert command == [
            "codex",
            "-s",
            "read-only",
            "-c",
            "plugins.dev@local-market.enabled=false",
            "review",
            "--uncommitted",
        ]
        return subprocess.CompletedProcess(command, 23)

    monkeypatch.setattr(subprocess, "run", native)
    assert codex_review.main() == 23
