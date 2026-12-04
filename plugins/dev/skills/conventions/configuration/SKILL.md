---
name: configuration
description: Use when adding, renaming, moving, retyping or removing a command-line tool's setting, changing its default, editing or reviewing its settings files or the code that reads them, or deciding where a setting lives and what happens when it is missing or invalid.
---

# Configuration

Owns a command-line tool's own settings files: their format, where each scope's file lives, how tables nest, the shape of keys and values, defaults, precedence, changing a key and validation.

### Files

- Write settings in TOML, in UTF-8. A reader skips a leading byte-order mark.
- Give each scope one file, `config.toml`, with each area a table in it.
  - **Project**, committed: `<repository root>/.<tool>/config.toml`.
  - **Clone**, uncommitted and shared by its worktrees: `<Git common folder>/<tool>/config.toml`.
  - **User**: `$XDG_CONFIG_HOME/<tool>/config.toml` when it is a non-empty absolute path, otherwise `~/.config/<tool>/config.toml`, on Linux and macOS; `%APPDATA%\<tool>\config.toml` on Windows. Put a value true of one machine only in the clone scope or a flag.
- A program writes what it records, such as an approval, a trust answer or a cache, to its state or cache folder.
- Keep credentials in their own store.

### Scopes

- Put what every contributor shares in the project file, one person's preference in the user file and a choice for one clone in the clone file. Each key's documentation names the scopes that may set it; setting it in another is an error.
- Set a gate, what decides whether a pull request may merge or which review it gets, only in the project file, with its strictest value as its default. Read it at the current tip of the pull request's target branch with an installed reader, never one built from the change. When that reader refuses the base's file, the gate fails closed until the reader is upgraded or a person merges the pull request that updates the file. Read other project settings from the working tree.
- Where several scopes set a key, the more specific wins: clone, project, user, then the default. Merge scopes key by key; a value, a list or a named entry replaces whole. An `extra-` list adds to the list it names: `extra-paths` adds to `paths`, and every scope's `extra-paths` entries are added. Give an optional key more than one scope may set a default that can be written, and check required keys after merging.
- A flag overrides a setting other than a gate for one run. Environment variables carry only folder locations and credentials.

### Tables and names

- Hold only tables at the top level, one per area, named for the feature a person uses (`[review]`, `[items]`). Give an area with one setting a table and a key naming what it sets (`[merge] authority`).
- Group keys by meaning, and drop the table's name from its keys: `[review] documents`, not `review-documents`.
- Give a set of named entries one key of its area holding only the entries (`[items.trackers.issues]`), with settings about the whole set beside it (`[items] default-tracker`). Use an array of tables only for an ordered list.
- Spell names in lowercase kebab-case words, abbreviating only where the field says it as a word (`ci`, `url`). Keep the spelling of names people choose and names another tool fixed, such as `L1`.
- Write a choice as a lowercase kebab-case string, and a boolean only where no third state can arise. Put a quantity's unit in its key (`timeout-minutes`).
- Write a path in a project file relative to the repository root with `/`. Match a glob case-sensitively against `/`-separated paths: `*` within one folder, `**` across any number.

### Defaults

- Keep each default in code, in one place, and in the key's documentation.
- Treat a missing file, an empty table and a missing key as the default. A key with no safe default is required. A missing key takes another key's value only where its documentation says so. Leave a key out to mean unset.
- Name a changed default in the release notes.

### Changing a key

- Rename, move, retype or remove a key or file in one cutover: the reader, every settings file the maintainers can reach on every branch that takes pull requests, the documentation and the examples change in one release, with the old name replaced outright.
- Keep a list of retired keys and files in the reader, and refuse each with an error naming its replacement or saying it was removed.

### Validation and errors

- Parse strictly into typed settings: an unknown table or key, a wrong type or an invalid value is an error.
- Read and validate every settings file a command needs before it acts. Help, version and update read none. A settings check reads every file and reports each error; CI runs it, with the change's own reader, on a pull request that changes the project file.
- Name in an error the file, the key in dotted form (`review.documents`), the line where the parser gives one, the problem and the fix, such as the allowed values or the replacement. Say in an unknown key's error that a newer version may know it. Exit non-zero.
- Have a second reader, such as a CI script, ask the owning program for the validated value. Where it can't, it checks each table it reads as strictly as the owner, fails closed on a gate, and a test runs both readers over the same files. The owner's documentation lists it.

```toml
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

Check that each setting sits in its area's table in the one `config.toml` of a scope its documentation allows, with a gate only in the project file, strictest by default and read at the target branch's tip by an installed reader; names are kebab-case except those people chose or another tool fixed; each default is in code and the key's documentation; a rename was one cutover with the old name refused; and the reader refuses unknown and invalid values naming the file, key and fix.
