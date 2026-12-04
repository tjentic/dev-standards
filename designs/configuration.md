# Configuration convention

| | |
| --- | --- |
| Status | Proposed |
| Level | Brief: a convention every session loads through the `dev` pin (B2, B4), and TJentic's settings readers will be built on it (B2). Reverts cleanly, writes no data (B1 yes, B3 and B5 no). |
| Work item | [dev-standards#38](https://github.com/tjentic/dev-standards/issues/38) |
| Waiting on it | [tjentic#330](https://github.com/tjentic/tjentic/issues/330), stages 3, 9 and 10 of its Rust-only design, decision R10 |

## Requirements

**Problem.** Nothing says how a project's settings files are shaped, so each new setting picks its own. TJentic, on 4 Dec 2026: `review` and `review-documents` are sibling keys where one `[review]` table belongs; each area has its own file (`.tjentic/tracker.toml`, `lanes.toml`, `azure.toml`); `work_item_type` is snake case beside kebab-case `review-documents`; and TJ rewrites `azure.toml`, a file people also edit, dropping their comments. Tommy, 4 Dec 2026: settings must nest, and long-term standards must stop a flat, ad hoc layout happening again.

**Who it's for:** anyone writing or reviewing a program that reads settings files, the agents among them, and the people who edit those files. TJentic is the first consumer.

**Goals**
- From the convention alone, a writer or reviewer can say which file, table and name a new setting gets.
- Project, clone and user settings have one home each, on Linux, macOS and Windows.
- A missing key, an unknown key, a renamed key and an invalid value each have one stated outcome.
- An error tells the person which file, line and key to fix, and how.

**Non-goals:** other tools' files (`.claude/settings.json`, `.codex/config.toml`, `Cargo.toml`, `pyproject.toml`); databases, caches and other state a program writes for itself; where credentials are stored; TJentic's own key names, which its design picks by applying this.

**Constraints:** generic, with no TJentic name in a rule; written as a `dev` convention skill that a review can check; works without any harness.

**Done when**
- Applied to each of TJentic's current settings, the convention gives one answer for its file, table and name (the table below).
- An independent reviewer places three settings the convention doesn't name using only the skill, and gets the same answers as the author.
- `dev:configuration` merges with a Check section, and the publisher's checks pass.

**Open questions:** none.

## Design

A new convention skill, `plugins/dev/skills/conventions/configuration/SKILL.md`, listed in the README. Its rules:

**Files and where they live**
1. Settings are TOML in UTF-8. A reader skips a leading byte-order mark, which Windows editors write.
2. Each scope has one file, `config.toml`. An area is a table in it, never a file of its own.
3. The project's committed settings: `<repository root>/.<tool>/config.toml`.
4. One clone's own settings, never committed and shared by its worktrees: `<Git common folder>/<tool>/config.toml`.
5. The user's settings: `$XDG_CONFIG_HOME/<tool>/config.toml`, otherwise `~/.config/<tool>/config.toml`, on Linux and macOS; `%APPDATA%\<tool>\config.toml` on Windows. The reader reads those variables itself, so tests can redirect them.
6. A program never writes a file people edit. What it records, such as an approval, a trust answer or a cache, goes in its state or cache folder.
7. No secret goes in a settings file. A setting may name where a credential comes from.

**Nesting and names**
8. The top level holds only tables, one per area a person thinks of, such as a feature or command (`[review]`, `[lanes]`), never one per code module. A lone top-level key is where siblings like `review-documents` start.
9. Keys sharing a prefix become a table: `review-documents` is `[review] documents`. A key never repeats its table's name.
10. A set people refer to by name is a table of tables (`[trackers.issues]`). An array of tables is only for an ordered list.
11. Table and key names are lowercase kebab-case English words without abbreviations. Names people choose, such as a tracker's, are data and keep their own spelling.
12. A choice is a lowercase kebab-case string; a boolean only where a third state can't arise. A quantity names its unit in its key (`timeout-minutes`).
13. A path or glob in a project file is relative to the repository root and uses `/` on every platform.

**Scopes, defaults and missing keys**
14. Each key's documentation names the scopes that may set it. A gate, such as merge authority, required checks or a review procedure, is set only in the committed file and read at the base branch, so a change can't loosen its own gate.
15. Where several scopes may set a key, the more specific wins: clone, then project, then user, then the default. A value replaces whole, a list included; a key that adds to a list says so in its name (`extra-plugins`).
16. A flag overrides a setting for one run. Environment variables carry only folder locations and credentials, never settings.
17. Defaults live in code, in one place, and in each key's documentation. Files hold only what differs; no program writes defaults into one.
18. A missing file, an empty table and a missing key all mean the default. A key with no safe default is required once its table is present. A missing key takes another key's value only where its documentation says so, and no value (`""`, `"default"`) stands for unset.

**Changing a key**
19. Renaming, moving, retyping or removing a key is one cutover: the reader, every settings file its maintainers can reach, the documentation and the examples change in one release. No alias, no reading both, no deprecation period, no version key.
20. The reader keeps a list of retired keys and refuses each with an error naming its replacement, or saying it was removed. It never reads the old value.

**Validation and errors**
21. A reader parses a file strictly into typed settings: an unknown key, a wrong type or an invalid value is an error, never a warning, a default or ignored.
22. A command reads and validates every settings file it needs before it acts. An invalid file fails only the commands that read it.
23. An error names the file, the line, the key in dotted form (`review.documents`), the problem and the fix, such as the allowed values or the replacement key, and the command exits non-zero.
24. Another reader, such as a CI script, reads only the keys it needs, refuses invalid TOML and applies the same defaults. The owning program's documentation lists it.

| Decision | Chosen | Options and why |
| --- | --- | --- |
| Format | TOML | **JSON:** no comments. **YAML:** implicit typing (`no` is false) and indentation errors. TOML has comments, tables and parsers in Python's and Rust's ecosystems. |
| Case | kebab-case | **snake_case:** Codex's and serde's default. kebab-case matches Cargo, `pyproject.toml`, Ruff and GitHub Actions, and TJentic's existing keys; serde's `rename_all` makes it free in Rust. |
| Files | One per scope | **One per area:** how TJentic drifted into four files with four readers. Given up: TJentic's `tracker.toml` and `lanes.toml` merge into `config.toml` at its switch. |
| Clone scope | The Git common folder | **A git-ignored `.<tool>/config.local.toml`:** visible in the editor, but one missing ignore line commits it, and each worktree would need its own. |
| macOS | `~/.config` | **`~/Library/Application Support`:** what the `dirs` crate picks, but command-line users look in `~/.config`, and one rule covers Linux and macOS. |
| Retired keys | Refused, naming the replacement | **An alias with a warning:** two spellings live on and readers drift. **Ignored:** the setting silently stops working. |
| Unknown keys | Refused | **A warning:** a typo is silently ignored. Given up: an older program refuses a newer file, and its error says so. |

**What it means for TJentic** (stage 10 of its Rust-only design picks the final names):

| Today | Under the convention |
| --- | --- |
| `review`, `review-documents` | `[review] code`, `documents` |
| Top-level `merge`, `items` | Each in the table of its area, such as `[merge]` and `[items]` |
| `.tjentic/tracker.toml` | `[trackers.<name>]` in `.tjentic/config.toml`; `work_item_type` becomes `work-item-type` |
| `lanes.toml`, `config.toml`'s `[lanes]` | `[lanes]` in the user's `config.toml` only |
| `azure.toml`, which TJ rewrites | The approvals move to TJ's state folder |
| `.git/tjentic/config.toml` | Unchanged: already the clone scope |

**Tests:** the publisher's skill and Python checks in CI; the table above for the first "done when"; the reviewer's three placements recorded in the pull request for the second.

**Risks:** a newer file refused by an older program. Rule 20's error and one cutover per change keep that to one visible failure.

**Checklists:** `python:design-checklist` unchanged: no Python changes.
