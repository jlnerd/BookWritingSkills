# BookWritingSkills

**📖 Website: https://jlnerd.github.io/BookWritingSkills/**

A [Claude Code](https://code.claude.com) plugin for writing a book with Claude as your co-author. One map holds the whole book, each chapter gets its own map, and nothing moves on until you sign off.

> **Status:** early and in progress. The skills are drafted, and are being tried for the first time on the sample story in [the sample story](docs/the-relay/01-the-echo.md), planned in [`examples/the-relay`](examples/the-relay).

## Install

`book-writing` needs [`aifactory-base`](https://github.com/jlnerd/AiFactory-BaseSkills), whose skills it extends. Add `aifactory-base` first: without it, `book-writing` installs but fails to load.

The `jlnerd/BookWritingSkills` repository is private, so you need a GitHub account that can read it.

### claude.ai and the Claude desktop app

This adds the plugin to your account, so you have it in chat, Cowork and Claude Code, including cloud sessions.

1. Open [Customize > Plugins](https://claude.ai/customize/plugins).
2. Select **Add > Add marketplace > Add from a repository**, enter `jlnerd/AiFactory-BaseSkills`, and add the `aifactory-base` plugin.
3. Do the same with `jlnerd/BookWritingSkills`, and add the `book-writing` plugin. When the dialog asks, connect GitHub and give the Claude GitHub App access to the repository.
4. Start a new session.

### Claude Code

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

### Check that it worked

Skills are named after the plugin, for example `/book-writing:book-plan`. Type `/` to see them, or run `claude plugin list` in a shell.

## Skills

- `book-wayfinder`: runs the book as a map of maps, one chapter at a time.
- `book-plan`: interviews you, then writes the promise, main arcs and a light outline.
- `book-cover`: draws the cover and title page, and lets you choose.
- `book-voice`: finds the style by comparing samples until one feels right.
- `write-chapter`: interview, research, draft, review, publish.
- `review-chapter`: independent reviewers for structure, reader, voice, and truth, then a line edit.
- `revise-chapter`: applies your notes and follows their effects into other chapters.
- `publish-book`: the reading site as you write, and EPUB and print PDF at the end.

## Craft references

The writing skills draw on [research notes about books and chapters](plugins/book-writing/references/craft), with a link for each sourced point and unverified lore kept apart. They are defaults: your voice guide and choices win.

## License

[Apache License 2.0](LICENSE)

## About the author

Learn more about John Leonard on his [Portfolio page](https://jlnerd.github.io/Portfolio/).
