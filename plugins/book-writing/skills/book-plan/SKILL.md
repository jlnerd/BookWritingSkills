---
name: book-plan
description: Turn a book idea into an approved promise, main arcs and a light chapter outline by interviewing the author, testing the idea and structuring the argument or story. Works for any kind of book. Use when the user has a book idea, wants to outline or restructure a book, or asks whether an idea is a book.
argument-hint: "[idea, notes or existing outline]"
---

# Book plan

Produce two short files the author approves: the promise, and an outline that sketches the whole book. **Stay at a high level.** Each chapter's detail is worked out when it is that chapter's turn. Read [the book repo rules](../../references/book-repo.md) first.

## 1. Interview

Follow `plan-through-questioning` from `aifactory-base`: rounds of questions through `AskUserQuestion`, recommended answer first. Read any notes, drafts or talks the author has before asking. Settle, in this order:

1. **What it is**, in the author's own words. Offer a few starting directions as options and invite a typed answer.
2. **The reader:** who picks it up, what they already know or love, and what has changed for them by the last page.
3. **Why this author:** the experience, access or obsession that nobody else brings.
4. **The spine:** the one claim the book argues, or the one question that keeps a reader turning pages.
5. **The edges:** what the book leaves out.
6. **Practicalities:** length, publishing route and deadline. Figures and chapter pictures are on by default ([figures and pictures](../../references/figures.md)): don't ask about them, but say so and record any change the author wants.

## 2. Test the idea

Read [planning](../../references/craft/planning.md). Before outlining, look for reasons it won't work:

- **Say it short.** Fiction: about 15 words, no names, who has most to lose and what they want. Nonfiction: "They say ___, but my experience tells me ___". A topic is not yet a story or an argument.
- **Name one reader** and what they would be looking for. A technical book also gets a one-page reader profile with prerequisites and one level.

- Search for the closest existing books. List three to five that you confirmed exist, each one's strength and weakness, and what this one offers that they don't. Look for both demand and a gap.
- Name the strongest reason a reader would put it down.
- Check there is a book's worth of material. If it is really an essay, say so.

Give the author the result plainly, even when it is unwelcome.

## 3. Structure

Read [planning](../../references/craft/planning.md), [chapters](../../references/craft/chapters.md), and [fiction](../../references/craft/fiction.md) or [nonfiction](../../references/craft/nonfiction.md) as the book needs. [Unverified lore](../../references/craft/unverified-lore.md) may prompt a question, nothing more.

**Start from the material.** Put the author's stories, scenes, findings and images one to a line and see which belong together. Then offer two or three different shapes that hold them, each with a few lines on how it would feel to read, and let the author choose. At least one shouldn't rest on conflict or strict chronology. Then write the outline.

**Main arcs first.** An arc is anything that has to develop across chapters: a character's change, a relationship, a mystery, a line of argument, the reader's growing skill. Most books have two to five. Settle where each **ends** before where it starts, then its two or three turning points. Ask what gets worse or harder at each, what chance or other people decide, and who else has a story of their own.

**Then sketch each chapter in four or five lines:**

- its job in one sentence, and what is different when it ends;
- the arcs it moves, and how far;
- anything it must set up or pay off;
- how it opens and how it ends, as types from [chapters](../../references/craft/chapters.md), and for the ending, what becomes of each main character, by [endings](../../references/craft/endings.md);
- its target length in words, checked against the lengths there, with a total for the whole work;
- a rough length.

Don't plan scenes, sections or examples yet. Give the next two or three chapters a little more detail than the rest, and mark guesses as guesses.

**Test:**

- Read only the one-sentence jobs, top to bottom. They should tell the story or make the argument. Cut or merge any chapter that doesn't move it along.
- Read only the openings, then only the endings. Vary any run of the same type.
- Is it too tidy: every thread resolved by the lead, every chapter closing neatly, no side story? Leave a loose thread where the book wants one.
- Look hardest at chapter 1, chapter 2 and the last.

## 4. Approve and save

Show the promise, the arcs and the outline as an HTML page (see [the book repo rules](../../references/book-repo.md)), name the weakest chapter, and ask for approval. **Don't continue without it.** Then save `book.yml`, `plan/promise.md` and `plan/outline.md`, and start `reference.md` with what is already fixed.

## 5. Draft the back cover

With the premise approved, write the back cover in `book/back-cover.md`, following [the book repo rules](../../references/book-repo.md). Have it reviewed by an Opus sub-agent as those rules say, then show it as an HTML page and get the author's approval before it is published. Once approved, record it with `audiobook` so the title page has its player. Then run `book-cover` **by default** to design a full-color cover (skip it only if the author explicitly asks not to).
