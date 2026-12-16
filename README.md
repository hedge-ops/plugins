# People Work for Codex and Claude Code

Ask your agent who needs a follow-up, schedule your next conversation, or
record what you discussed in People Work.

## Install the plugin

We recommend the hosted plugin. You don’t need to install the People Work CLI.
Run the commands for your agent in a terminal.

### Codex

```sh
codex plugin marketplace add hedge-ops/plugins --ref main
codex plugin add people-work@hedge-ops
```

### Claude Code

```sh
claude plugin marketplace add hedge-ops/plugins
claude plugin install people-work@hedge-ops
```

Start a new Claude Code session or run `/reload-plugins`.

## Connect your account

1. Open and unlock People Work. Go to **Settings → Manage Account → Agents**
   and select **Allow agent access**.
2. Sign in to People Work when your agent prompts you. In Claude Code, run
   `/mcp` if you need to start sign-in.
3. Return to **Manage Account** and approve your agent. Keep People Work open
   and unlocked while you use it.

Ask **“What’s due in People Work?”** to see your upcoming tasks.

[Get help connecting your agent](https://people-work.io/docs/getting-started/ai/)

<details>
<summary>Advanced setup with the People Work CLI</summary>

If you want your agent to run `people mcp` on this computer, install the
People Work CLI and sign in with `people auth login`. Enable agent access
in People Work.

Add the marketplace using the first command for your agent above. Replace
the second command with the one for your agent below.

**Codex**

```sh
codex plugin add people-work-local@hedge-ops
```

**Claude Code**

```sh
claude plugin install people-work-local@hedge-ops
```

</details>

[Contributing](./CONTRIBUTING.md) · [People Work Proprietary Software License](./LICENSE)
