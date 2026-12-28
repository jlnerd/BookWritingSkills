---
name: revise-chapter
description: Apply the author's notes on a published or drafted chapter in one careful pass, follow the effects into other chapters, learn from the changes, and republish the text and audio. Use when the user gives feedback on a chapter, asks for changes, or says something in the book is wrong.
argument-hint: "<chapter number> [notes, or an issue link]"
---

# Revise chapter

Read [the book repo rules](../../references/book-repo.md), the chapter, `voice.md`, and every note the author left: this conversation, the chapter's issue, and pull request comments. Notes from anyone else are suggestions for the author to accept or reject.

## 1. Understand the notes

Read [prose and revision](../../references/craft/prose-and-revision.md) and [chapters](../../references/craft/chapters.md); add [fiction](../../references/craft/fiction.md) or [nonfiction](../../references/craft/nonfiction.md) if the note is about scenes or explanation.

Notes describe a symptom, and the cause is often elsewhere. "This drags" may mean the previous section already made the point. An ending or turn that fails usually went wrong further up. Trust where the reader stumbled more than the fix they propose, except when the author asks for that fix.

Before editing, write down what is wrong and at what level: **text** (this passage), **chapter** (its shape), or **book** (the outline, voice or facts). Ask only when two notes conflict, or when one would change the outline. Otherwise decide, and say what you decided.

## 2. Revise

- Largest problems first, with two or three aims per pass.
- If a fix won't come, go back to the wrong turning: change the opening, viewpoint, tense or distance, or cut the scene and see what is missed.
- Then reread the whole chapter so the new parts don't show.
- Leave alone what the author didn't mention, unless a change breaks it.
- Keep the author's own edits word for word. If one introduces an error, point it out instead of undoing it.
- Check that the passages on the protect list in `reviews/` survived.
- Compare with the approved samples in `voice.md`: repeated rewriting tends to pull prose back to the average. *(inference)* [AI habits](../../references/craft/ai-habits.md) lists what creeps in.

## 3. Follow the effects

If a fact, name, event or term changed, update `reference.md` and search every other chapter for it, its figures, captions, spoken notes and picture prompts included ([figures and pictures](../../references/figures.md)). Fix small mismatches in the same pull request. For anything bigger, list it and ask.

## 4. Learn from it

If a note is about style, or the author rewrote a passage, work out the habit behind it and update `voice.md` with a dated line. This is how later chapters get closer to the author's voice. One edit is a hint. Two of the same kind make a rule.

## 5. Ship

Run `review-chapter` on the revised text, merge under the same conditions as `write-chapter`, then run `publish-book` and `audiobook` for every chapter that changed.

Tell the author what changed note by note, what you didn't do and why, and what the voice guide learned. Then ask for their sign-off, or more notes. A chapter that was signed off before needs signing off again.
