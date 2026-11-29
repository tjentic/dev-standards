# Install the dev plugin

Register the repository's marketplace and install the `dev` plugin in the
host you use. The plugin loads the development conventions at session start
and provides `dev:review`. The startup hooks need Python 3 on PATH, and the
bundled standards resolver uses Python 3.12 or newer.

**Claude Code**

```sh
claude plugin marketplace add tjentic/dev-standards
claude plugin install dev@tjentic-dev --scope local
```

**Codex**

```sh
codex plugin marketplace add https://github.com/tjentic/dev-standards.git
codex plugin add dev@tjentic-dev
```

Codex enables the install for your user. For project-only use, disable
`[plugins."dev@tjentic-dev"]` in your user config and set `enabled = true`
under that table in the trusted project's `.codex/config.toml`. Review the
plugin hooks when prompted or through `/hooks`, then start a fresh session in
the checkout.

## Contributing to this repository

This repository contains Python. Its project settings select
`python@tjentic-python` for Claude Code and Codex. Install the Python plugin
and accept the hook review in the host you use, then start a fresh session in
this checkout. A consumer installing `dev` chooses its own contributor plugins.
[Python plugin setup](https://github.com/tjentic/python-standards#load-the-conventions-in-an-agent-session)
