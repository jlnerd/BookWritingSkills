# Install

`book-writing` needs [`aifactory-base`](https://github.com/jlnerd/AiFactory-BaseSkills), whose skills it extends. Add `aifactory-base` first: without it, `book-writing` installs but fails to load.

The `jlnerd/BookWritingSkills` repository is private, so you need a GitHub account that can read it.

## claude.ai and the Claude desktop app

This adds the plugin to your account, so you have it in chat, Cowork and Claude Code, including cloud sessions.

1. Open [Customize > Plugins](https://claude.ai/customize/plugins).
2. Select **Add > Add marketplace > Add from a repository**, enter `jlnerd/AiFactory-BaseSkills`, and add the `aifactory-base` plugin.
3. Do the same with `jlnerd/BookWritingSkills`, and add the `book-writing` plugin. When the dialog asks, connect GitHub and give the Claude GitHub App access to the repository.
4. Start a new session.

## Claude Code

Skip this if you added the plugin on claude.ai and Claude Code is signed in to the same account: it syncs on its own. A plugin installed this way stays on that machine.

In a session (2.1.275 or later):

```text
/plugin install aifactory-base --marketplace jlnerd/AiFactory-BaseSkills
/plugin install book-writing --marketplace jlnerd/BookWritingSkills
```

From a shell or setup script (2.1.292 or later):

```bash
claude plugin install aifactory-base --marketplace jlnerd/AiFactory-BaseSkills
claude plugin install book-writing --marketplace jlnerd/BookWritingSkills
```

On older versions, add the marketplaces and then install, which brings in `aifactory-base`:

```text
/plugin marketplace add jlnerd/AiFactory-BaseSkills
/plugin marketplace add jlnerd/BookWritingSkills
/plugin install book-writing@book-writing
```

In a terminal, Claude Code clones with the git credentials already on your machine and never prompts for them, so sign in first, for example with `gh auth login` or an SSH key.

## Check that it worked

Skills are named after the plugin, for example `/book-writing:book-plan`. Type `/` to see them, or run `claude plugin list` in a shell.

## Start

Tell `/book-writing:book-wayfinder` your idea to run a whole book.
