---
name: write-chapter
description: Take one book chapter from the outline to a published page, by interviewing the author for real material, researching, drafting in the book's voice, reviewing, merging, publishing and recording it. Use when the user asks to write, draft or continue a chapter. Merges and publishes once the review passes, then waits for the author's sign-off.
argument-hint: "<chapter number or ticket> [owner/repo]"
---

# Write chapter

One chapter, one branch, one pull request. Read [the book repo rules](../../references/book-repo.md), then `plan/`, `voice.md`, `reference.md`, the chapter's brief, and the full text of the previous chapter. Skim the rest.

If `plan/outline.md` or `voice.md` is missing, stop and suggest `book-plan` or `book-voice`.

## 1. Interview

Skip this if `briefs/NN-slug.md` already has the answers.

Ask 3 to 6 questions, the kind that bring out things only the author knows:

- What happened? What did you see, get wrong, or change your mind about?
- What do people usually misunderstand here?
- What must this chapter make the reader feel or be able to do?
- For a story: what does each person in the scene want, and what are they hiding?

Ask them with `AskUserQuestion`, as [the book repo rules](../../references/book-repo.md) describe, never as a list in chat. Follow up on the most interesting answer. Save the answers in the brief, in the author's own words.

**In a writing session started by `book-wayfinder`, never ask.** The interview and plan are already in the brief. Leave a specific placeholder for anything missing.

## 2. Gather

Research what the chapter needs. Open and read each source, then add its claims to `reference.md`. For fiction, research the real details the story leans on.

## 3. Plan the chapter

Write a short plan: the opening, each section or scene with its purpose, the turn, and the ending. Check it against the chapter's job and arcs in the outline.

- **A scene** needs someone who wants something, something in the way, and a change by the end. Choose whose eyes we see it through, and write down what they **want**, what they **fear** and what they **get wrong**. Someone working alone needs this most, or the scene becomes a list of actions.
- **An explanation** needs a question the reader already cares about, a concrete example before the general rule, and one good analogy whose limits you admit.

Show the author the plan as an HTML page, as [the book repo rules](../../references/book-repo.md) describe, and agree it before drafting. Save it in the brief. If the interview shows the outline is wrong for this chapter, say so now.

## 4. Draft

- Reread the approved passages in `voice.md` immediately before writing.
- Use the author's stories and phrases from the brief. They are the best material you have.
- Start where it gets interesting. End when it's done, without a summary.
- Vary how chapters open and close. Look at the last three.
- Write the whole draft, then revise it once from the top: cut anything the reader would skip.

Save it in `chapters/`, with title, number and status in the frontmatter, and update `reference.md`.

## 5. Review

Run `review-chapter`. Fix what it confirms, then have it check again. After three rounds with the same serious problem, stop and tell the author.

## 6. Merge and publish

Open a pull request, and merge it when all of these hold:

- the review has no open serious finding;
- no `[Author: ...]` or `[Verify: ...]` placeholder is left;
- nothing is waiting on a privacy or confidentiality answer;
- the site builds.

Otherwise leave it as a draft pull request and say exactly what is needed.

After merging, run `publish-book` for this chapter, then `audiobook`, then publish again with the recording. **A chapter is not finished until its player is at the top of the live page and plays.** Open the page and check before asking for sign-off.

Never skip or postpone the recording because no voices were chosen: record with a provisional cast, as `audiobook` describes. The text goes live first. If recording fails, say so plainly and fix it before calling the chapter done.

Finish with the link, a two-line summary, and the part you're least sure of, and ask the author to read it and sign off. **Don't start the next chapter** until they do.
