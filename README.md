# People Work Plugin Marketplace

Install People Work from this GitHub marketplace in Codex or Claude Code. Both
plugins use your People Work workspace.

| Plugin | Connection |
| --- | --- |
| **People Work** (`people-work`) | Connects to the hosted MCP service. Open and unlock the People Work app, enable Agent Mode, and approve the connection when prompted. |
| **People Work Local** (`people-work-local`) | Starts `people mcp` on this computer. Install the People Work CLI, sign in with `people auth login` if needed, and enable Agent Mode in the app. |

Install the plugin for the connection you want to use.

## Install in Codex

```sh
codex plugin marketplace add hedge-ops/plugins --ref main
codex plugin add people-work@hedge-ops
```

For the local connection, run `codex plugin add people-work-local@hedge-ops`
in the second step.

## Install in Claude Code

```sh
claude plugin marketplace add hedge-ops/plugins
claude plugin install people-work@hedge-ops
```

For the local connection, run `claude plugin install people-work-local@hedge-ops`
in the second step. Start a new session or run `/reload-plugins`. For the hosted
plugin, run `/mcp` if Claude prompts you to authenticate the server.

With either plugin, ask **“What’s due in People Work?”** to confirm the
connection.

## Validate and release

The marketplace version is independent of the People Work app version. Update
both clients’ manifests for both plugins and add the release notes to
[CHANGELOG.md](./CHANGELOG.md).

Run these checks from the repository root. GitHub Actions runs the Python
validation and packaging check on pull requests.

```sh
python3 scripts/validate.py
claude plugin validate .
claude plugin validate ./plugins/people-work
claude plugin validate ./plugins/people-work-local
```

Before merging, register the candidate checkout using
`codex plugin marketplace add "$PWD"` or
`claude plugin marketplace add "$PWD"` in
separate test profiles. Install each entry and ask for the overview using a
disposable workspace.

After the checks pass and the change is on `main`, tag the tested commit and
push the tag. The tag must match the manifest versions.

```sh
git tag -a v2.0.0 -m "People Work marketplace v2.0.0"
git push origin v2.0.0
```

GitHub Actions validates the tagged commit, builds the OpenAI ZIP, and attaches
it to the corresponding GitHub Release. To build and inspect the same package
from a clean checkout at the tag, run:

```sh
python3 scripts/package_openai.py /tmp/people-work-openai.zip --tag v2.0.0
unzip -l /tmp/people-work-openai.zip
```

To publish a release manually if the workflow is unavailable, run
`gh release create v2.0.0 /tmp/people-work-openai.zip --verify-tag --generate-notes`
after validating the tagged checkout and pushing its tag.

## Directory submission sources

- **OpenAI** uses the `people-work-openai.zip` asset from the tagged GitHub
  Release.
- **Anthropic** uses `hedge-ops/plugins` at the same release tag, with
  `plugins/people-work` as the plugin folder. The hosted connector URL is
  `https://mcp.people-work.io/`.

Enter reviewer access privately with each provider. Keep reviewer credentials
and account-specific instructions out of this repository and package.

## Licensing

Downloading, installing, caching, updating, running, and redistribution are
governed by the [People Work Proprietary Software License](./LICENSE).
