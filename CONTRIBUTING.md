# Maintaining the People Work plugins

The marketplace version is independent of the People Work app version. Update
both clients’ manifests for both plugins and add the release notes to
[CHANGELOG.md](./CHANGELOG.md).

## Test both plugins

Run these checks from the repository root. GitHub Actions runs the Python
validation and packaging check on pull requests.

```sh
python3 -m unittest discover -s scripts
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

1. Increase the version in the Codex and Claude manifests for both plugins.
   Use the same version in all four files and update the changelog.
2. Merge the reviewed change into `main`. GitHub Actions validates every push.
   An unchanged version skips publication. A version increase starts a release
   for the commit that introduced it.
3. Open the [workflow run](https://github.com/hedge-ops/plugins/actions/workflows/marketplace.yml)
   and check the proposed tag and commit. Either designated reviewer can
   approve the `release` deployment, including the person who merged the PR.

After approval, GitHub Actions builds and checks the ZIP, creates the version
tag, and publishes the GitHub Release with the ZIP attached. You do not need
to push a tag. If the tag already exists, the workflow checks that it points
to the approved commit and stops if it points elsewhere.

The `release` environment accepts only `main`. Its deploy key pushes new tags.
GitHub applies the [creation rule](https://github.com/hedge-ops/plugins/rules/29732412)
to all write deploy keys, so keep the release key as the only one. Only the
two maintainers can [move or delete release tags](https://github.com/hedge-ops/plugins/rules/29730469).

To inspect the package locally, use the matching tag for your checkout.

```sh
python3 scripts/package_openai.py /tmp/people-work-openai.zip --tag v2.0.0
unzip -l /tmp/people-work-openai.zip
```

If the workflow fails, fix the cause and rerun the job so publication goes
through the same approval process.

## Directory submission sources

- **OpenAI** uses the `people-work-openai.zip` asset from the tagged GitHub
  Release.
- **Anthropic** uses `hedge-ops/plugins` at the same release tag, with
  `plugins/people-work` as the plugin folder. The hosted connector URL is
  `https://mcp.people-work.io/`.

Enter reviewer access privately with each provider. Keep reviewer credentials
and account-specific instructions out of this repository and package.
