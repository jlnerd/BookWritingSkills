---
name: book-voice
description: Find and refine a book's writing style by brainstorming admired authors, books and genres, interviewing the author, and comparing sample passages until one feels right. Writes the voice guide every chapter is checked against. Use to choose, change or sharpen a book's voice, or when the user says a draft doesn't sound like them.
argument-hint: "[authors, genres, samples or a complaint about the current voice]"
---

# Book voice

People can rarely describe the style they want, but they know it when they read it. So get to samples quickly, and learn from the reactions. Read [the book repo rules](../../references/book-repo.md) `plan/promise.md`, [prose and revision](../../references/craft/prose-and-revision.md) and [AI habits](../../references/craft/ai-habits.md) first.

## 1. Brainstorm influences

Ask which authors, books and genres the author loves, which they can't stand, and what it is about each. Suggest a few they may not have considered, including one from outside the book's own genre.

Turn each into **craft traits**, not a name to imitate:

- sentence length and rhythm;
- distance and point of view: how close to a mind, and how it moves;
- whether the narrator addresses the reader, names feelings outright, and how much gets explained;
- how chapters open and close;
- humor, warmth, formality;
- how it explains, describes or handles dialogue;
- what it leaves out.

For genres, note what readers expect and which clichés are worn out.

**Sources:** for named authors, work from published criticism, reviews and interviews, and link what you used. Don't fetch or quote the authors' books. If nothing reliable turns up for a trait, say it is your general impression.

## 2. Learn the author's own voice

- Interview them about the book's subject and listen to **how** they answer: phrases, jokes, what they get heated about. Dictated answers are ideal.
- If they give you writing to follow, study it for traits. Ask whether they wrote it, and whether it still sounds like them. Don't commit someone else's text to the repo.

## 3. Compare samples

1. Pick one passage from the outline that the book really needs, 150 to 250 words.
2. Write it three ways that differ in more than word choice. Give each a plain label and one line on the idea behind it.
   Show the three in an HTML page, as [the book repo rules](../../references/book-repo.md) describe.
3. Ask which is closest, then what to keep, lose or borrow from the others.
4. Repeat with a new round until the author says it feels right. Change one or two things per round.
5. **Test the winner on a different kind of passage**, such as a hard explanation or a tense scene. A voice that works only once isn't settled. Always include a scene of 400 words or more with one person working alone: short samples hide repetitive action-by-action prose. Where the book has them, also test the places AI defaults show: strong feeling without a catalogue of body parts, dialogue where nobody says what they mean, a hard idea explained, a chapter ending; for memoir, a passage holding both the one living it and the one looking back.
6. Run `review-chapter`'s `prose_lint.py` on the samples and show the author the numbers beside them.
7. Before the author approves a passage, suggest they hear it read aloud: offer a short recording with `audiobook`.

The choice is the author's. Never pick for them.

## 4. Write voice.md

- **In a sentence:** what it sounds like.
- **Do:** 6 to 10 specific habits, each with a line of example.
- **Distance, feeling and explanation:** how close the narration sits, how feeling is shown, how much the narrator explains.
- **Openings and endings** this book likes.
- **Avoid:** habits, words and clichés, including common AI habits such as tidy three-part lists, "not just X but Y", a moral at the end of every section, stated themes, inflated significance and trailing "-ing" commentary.
- **By situation:** how it shifts for explanation, action, dialogue or emotion.
- **Approved passages:** the winning samples in full. These matter more than the rules.
- **Changes:** dated notes of what was learned later.

## Narrators

Once the voice is settled, choose the audiobook cast with `audiobook`'s cast step, so chapter 1 is recorded in voices the author picked. If they would rather decide later, a provisional cast is used.

## Refining later

When an edit or complaint shows the guide is wrong, change the guide, note why, and list published chapters that no longer match. Don't rewrite them unasked.
