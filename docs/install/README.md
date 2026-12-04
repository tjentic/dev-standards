# Install the dev plugin

Add the tjentic marketplace and install the `dev` plugin in the host you use.
Every tjentic plugin comes from that one marketplace as `<name>@tjentic`, at
the commit it pins. The plugin provides the development conventions and
`dev:review`. The bundled standards resolver uses Python 3.12 or newer.

**Claude Code**

```sh
claude plugin marketplace add tjentic/marketplace
claude plugin install dev@tjentic --scope local
```

**Codex**

```sh
codex plugin marketplace add tjentic/marketplace
codex plugin add dev@tjentic
```

Codex enables the install for your user. For project-only use, disable
`[plugins."dev@tjentic"]` in your user config and set `enabled = true`
under that table in the trusted project's `.codex/config.toml`, then start a
fresh session in the checkout.

A project can select the plugin in both hosts' project files with
`repo-standards apply . --select dev` from
[plugin-template](https://github.com/tjentic/plugin-template). New plugins are
registered in
[`plugins.toml`](https://github.com/tjentic/marketplace/blob/main/plugins.toml)
in `tjentic/marketplace`; this repository publishes no marketplace of its own.

## Contributing to this repository

This repository contains Python and Markdown skills. Its project settings select
`python`, `documentation`, `design`, `personal` and `template` from `@tjentic` for
Claude Code and Codex. Install them in the host you use, then start a fresh
session in this checkout. A consumer
installing `dev` chooses its own contributor plugins.
[Python plugin setup](https://github.com/tjentic/python-standards#load-the-conventions-in-an-agent-session)
