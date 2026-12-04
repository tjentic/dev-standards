---
name: configuration
description: Use when adding, renaming, moving or removing a setting, writing or reviewing code that reads a settings file, or deciding where a setting lives and what happens when it is missing or invalid.
---

# Configuration

Owns a program's own settings files: their format, where each scope's file lives, how tables nest, the shape of keys and values, defaults, precedence, changing a key and validation. How plainly a name is worded belongs to the project's naming convention; other tools' files and a program's own state are out.

### Files

- Write settings in TOML, in UTF-8. A reader skips a leading byte-order mark, which Windows editors write.
- Give each scope one file, `config.toml`. An area is a table in it, never a file of its own.
  - **Project**, committed: `<repository root>/.<tool>/config.toml`.
  - **Clone**, never committed, shared by the clone's worktrees: `<Git common folder>/<tool>/config.toml`.
  - **User**: `$XDG_CONFIG_HOME/<tool>/config.toml`, otherwise `~/.config/<tool>/config.toml`, on Linux and macOS; `%APPDATA%\<tool>\config.toml` on Windows, which roams, so a value true of one machine only belongs in the clone scope or a flag. The reader reads these variables itself, so a test can redirect them.
- Never write a file people edit. What a program records itself, such as an approval, a trust answer or a cache, goes in its state or cache folder.
- Keep secrets out. A setting may name where a credential comes from.

### Scopes

- Put a key where its effect falls: what every contributor must share in the project file, one person's preference in the user file, a choice for one clone in the clone file. Each key's documentation names the scopes that may set it; setting it in any other is an error.
- A gate, what decides whether a change may merge, run, be sent or which review it gets, is set only in the project file and has its strictest value as its default. On a pull request it is read at the base, so the change can't loosen its own gate; no flag, clone or user setting overrides it. Other project settings are read from the working tree.
- Where several scopes set a key, the more specific wins: clone, project, user, then the default. Scopes merge table by table and key by key, and a value, a list included, replaces whole. A list that adds to a less specific scope's list says so in its key (`extra`). Required keys are checked after merging; to restore a default in a more specific scope, write the default value.
- A flag overrides a setting other than a gate for one run. Environment variables carry only folder locations and credentials.

### Tables and names

- Hold only tables at the top level, one per area, named for the feature a person uses (`[review]`, `[items]`) rather than a command or code module. An area with one setting is still a table, with a key naming what it sets (`[merge] authority`), so the next setting joins it without a move.
- Group keys by meaning. A key never repeats its table's name: `[review] documents`, not `review-documents`. Keys that only share a word, such as `extra` in two areas, stay in their own areas.
- A set of entries people name is one key of its area holding only entries (`[items.trackers.issues]`); a setting about the whole set goes beside it (`[items] default-tracker`). An array of tables is only for an ordered list.
- Spell table and key names in lowercase kebab-case words, abbreviating only where the field says it as a word (`ci`, `url`). Names people choose and names another tool fixed, such as `L1`, are data and keep their spelling.
- Write a choice as a lowercase kebab-case string, and a boolean only where no third state can arise. Put a quantity's unit in its key (`timeout-minutes`).
- Write a path in a project file relative to the repository root with `/`. A glob matches `/`-separated paths case-sensitively on every platform: `*` within one folder, `**` across any number.

### Defaults

- Keep defaults in code, in one place, and in each key's documentation. No program writes a default into a file.
- A missing file, an empty table and a missing key all mean the default. A key with no safe default is required. A missing key takes another key's value only where its documentation says so, and no value (`""`, `"default"`, `"auto"`) stands for unset.
- Name a changed default in the release notes: it changes every file that omits the key.

### Changing a key

- Rename, move, retype or remove a key or file in one cutover: the reader, every settings file the maintainers can reach on every branch that takes pull requests, the documentation and the examples change in one release. No alias, no reading both, no deprecation period, no version key.
- Keep a list of retired keys and files in the reader, and refuse each with an error naming its replacement or saying it was removed. The list reads no old value, so it is an error, not a fallback.

### Validation and errors

- Parse strictly into typed settings: an unknown table or key, a wrong type or an invalid value is an error, never a warning, a default or ignored.
- Read and validate every settings file a command needs before it acts. Help, version, update and a settings check read none, so a bad or newer file never blocks its own fix.
- Name in an error the file, the key in dotted form (`review.documents`), the line where the parser gives one, the problem and the fix, such as the allowed values or the replacement. An unknown key's error says a newer version may know it. Exit non-zero.
- A second reader, such as a CI script, asks the owning program for the validated value where it can. Otherwise it checks each table it reads as strictly as the owner, fails closed on a gate, and a test runs both readers over the same files. The owner's documentation lists it.

```toml
# Not: review = "dev:review" and review-documents = "documentation:review" at the top level
[review]
code = "dev:review"
documents = "documentation:review"
critical-paths = ["migrations/**"]

[items]
default-tracker = "issues"

[items.trackers.issues]
provider = "github"
```

```text
tool: .tool/config.toml:4: review-documents was replaced by review.documents
```

## Check

Check that each setting sits in its area's table in the one `config.toml` of a scope its documentation allows, with a gate only in the project file; names are kebab-case; defaults live only in code; a rename was one cutover with the old key refused; and the reader refuses unknown and invalid values with the file, key and fix.
