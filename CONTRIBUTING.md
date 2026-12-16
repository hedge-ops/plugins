# Maintaining the People Work plugins

The marketplace version is independent of the People Work app version. Update
both clients’ manifests for both plugins and add the release notes to
[CHANGELOG.md](./CHANGELOG.md).

## Test both plugins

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

## Publish a release

After the checks pass and the change is on `main`, tag the tested commit and
push the tag. The tag must match the manifest versions.

```sh
git tag -a v2.0.0 -m "People Work marketplace v2.0.0"
git push origin v2.0.0
```

GitHub Actions validates the tagged commit, builds the OpenAI ZIP, and attaches
it to the corresponding GitHub Release. To build and inspect the same package
from a clean checkout at the tag, run these commands.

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
