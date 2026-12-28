---
name: publish-book
description: Publish a book from its Markdown chapters as a reading website, and as EPUB and print-ready PDF files. Use when the user asks to set up or update the book's site, publish a chapter, or export the book for e-readers or print.
argument-hint: "[setup | chapter number | final]"
---

# Publish book

Publishes only what is merged on the main branch. Read [the book repo rules](../../references/book-repo.md) first.

**Never publish** `briefs/`, `reviews/`, `plan/`, `voice.md` or `reference.md`. They hold private material. Build from a list of what is allowed, `chapters/`, their figures and their pictures (`docs/public/chapters/`), not a list of what to leave out.

## setup

1. Confirm the author agreed to a public site (see `book-wayfinder`, step 1). Without a clear yes, build it locally only.
2. Create a VitePress site: a title page with the cover, author, back cover and its audio player, a contents page, and one page per chapter, each headed `Chapter N: Title` ([chapter headings](../../references/book-repo.md)), with its picture and AI label on top ([figures and pictures](../../references/figures.md)). Design it for long reading: a book typeface, about 65 characters a line, light and dark themes, and previous and next links. Check it at phone width.
3. While `book.yml` says draft, show a draft banner on every page and add a no-index tag. This asks search engines to stay away. It doesn't stop anyone with the link.
4. Publish by pushing the built site to the `gh-pages` branch, which uses no build minutes of the author's own. Give the author the one-time setting: **Settings > Pages > Deploy from a branch > gh-pages**.

## A chapter

1. Build, and stop on any error or dead link.
2. Replace the site's pages on `gh-pages`, but **keep its `audio/` folder**, where recordings live. If the text of a recorded chapter changed, mark its player "recorded from an earlier version".
3. **Check the voices.** Put any new recording into the `audio/` folder you are about to push, then run `audiobook`'s `status --recordings <that folder>`. If the title page or any chapter shows a changed cast, re-record it before pushing. Never publish a book whose chapters are read in different voices.
4. Push normally, never with force.
5. Open the live page and check that the new text is there, and that a player at the top of the chapter loads its recording. A successful push isn't proof. A chapter with no player is not fully published: record it with `audiobook` and publish again.

## final

1. Confirm that the whole-book review passed and that no placeholder is left.
2. Ask for what only the author can give: the name on the cover, dedication, acknowledgments, ISBN and cover art.
3. Build the EPUB with Pandoc and check it with EPUBCheck.
4. Build the print PDF at the chosen page size, with chapters starting on a right-hand page, page numbers and a contents page. Look at the pages: check for stranded lines, stretched spacing and images outside the margins.
5. Remove the draft banner and the no-index tag only if the author wants the full text to stay public. Many will want a sample chapter instead, so ask.

Uploading to a store, sending to a publisher and setting a price are the author's to do.
