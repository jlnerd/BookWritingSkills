# BookWritingSkills

**📖 Website: https://jlnerd.github.io/BookWritingSkills/**

A [Claude Code](https://code.claude.com) plugin for writing a book with Claude as your co-author. One map holds the whole book, each chapter gets its own map, and nothing moves on until you sign off.

> **Status:** early and in progress. The skills are drafted, and are being tried for the first time on the sample story in [the sample story](docs/the-relay/01-the-echo.md), planned in [`examples/the-relay`](examples/the-relay).

## Install

```
/plugin install book-writing --marketplace jlnerd/BookWritingSkills
```

It brings in [`aifactory-base`](https://github.com/jlnerd/AiFactory-BaseSkills), whose `wayfinder` and `plan-through-questioning` skills it extends.

## Skills

- `book-wayfinder`: runs the book as a map of maps, one chapter at a time.
- `book-plan`: interviews you, then writes the promise, main arcs and a light outline.
- `book-cover`: draws the cover and title page, and lets you choose.
- `book-voice`: finds the style by comparing samples until one feels right.
- `write-chapter`: interview, research, draft, review, publish.
- `review-chapter`: independent reviewers for voice, reader, and truth and consistency.
- `revise-chapter`: applies your notes and follows their effects into other chapters.
- `publish-book`: the reading site as you write, and EPUB and print PDF at the end.

## License

[Apache License 2.0](LICENSE)
