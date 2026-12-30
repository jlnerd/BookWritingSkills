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
- What odd, specific detail do you remember or picture: a name, an object, something someone said?
- What would surprise even you here?

The author's particulars are the best defence against prose that could be anyone's.

Ask them with `AskUserQuestion`, as [the book repo rules](../../references/book-repo.md) describe, never as a list in chat. Follow up on the most interesting answer. Save the answers in the brief, in the author's own words.

**In a writing session started by `book-wayfinder`, never ask.** The interview and plan are already in the brief. Leave a specific placeholder for anything missing.

## 2. Gather

Research what the chapter needs, including the data for its figures ([figures and pictures](../../references/figures.md)). Open and read each source, then add its claims to `reference.md`. For fiction, research the real details the story leans on.

## 3. Plan the chapter

Read [chapters](../../references/craft/chapters.md), [AI habits](../../references/craft/ai-habits.md), and [fiction](../../references/craft/fiction.md), [nonfiction](../../references/craft/nonfiction.md) or both, as the chapter needs. For any scene with talk, read [dialogue](../../references/craft/dialogue.md).

**Length first.** Check the target against [chapters](../../references/craft/chapters.md) and the whole work's length, and agree it with the author. Plan enough scenes, reactions and passing time to fill it.

Write a short plan: the opening, each section or scene with its purpose, the turn, the ending, and what is different by the end. Check it against the chapter's job and arcs in the outline.

- **Opening and ending:** choose a type for each, unlike the last three chapters'.
- **A scene** needs someone who wants something, something in the way, and a change by the end. Choose whose eyes we see it through, and write down what they **want**, what they **fear** and what they **get wrong**. Someone working alone needs this most, or the scene becomes a list of actions. Say how the scene's question is answered ("yes, but", "no, and worse") and where the reaction falls.
- **An explanation** needs a question the reader already cares about, a concrete example before the general rule, and one good analogy whose limits you admit. Say what the reader can't know yet.
- **Memoir:** note what the one living it doesn't know and the narrator does.
- **The obvious choice:** write down the most predictable version of the turn and the ending. Then decide on purpose whether to use it.
- **The first or last chapter** of the book has its own checks in [chapters](../../references/craft/chapters.md).
- **An ending** (the last chapter, or the last in a main character's view): read [endings](../../references/craft/endings.md) and put its before-drafting table in the plan.

- **Picture and figures:** read [figures and pictures](../../references/figures.md), which every book follows unless the author turned it off. List the chapter's picture (the scene, in a line) and each figure: what it shows, the point it makes, and its data's source.

Show the author the plan as an HTML page, as [the book repo rules](../../references/book-repo.md) describe, and agree it before drafting. Save it in the brief. If the interview shows the outline is wrong for this chapter, say so now.

## 4. Draft and self-revise

- Reread the approved passages in `voice.md` immediately before writing.
- Use the author's stories and phrases from the brief. They are the best material you have.
- Start where it gets interesting, and don't stop to polish the opening.
- End when it's done. Fiction and most memoir don't sum up; technical and argument books may open with an overview and close with a recap.
- Write the whole draft before changing any of it.

Make the planned figures and the chapter picture as [figures and pictures](../../references/figures.md) says, and look at each one. Keep to the agreed list; if a figure turns out to have no honest data, drop it and say so at sign-off.

Then revise it, big things first, using [prose and revision](../../references/craft/prose-and-revision.md):

1. **Reverse outline** the draft: 5 to 10 words per paragraph or scene. Fix what says nothing or comes out of order.
2. Cut whatever the chapter survives without, and anything the reader would skip.
3. Is the real opening on page two? Did the chapter end before the last lines?
4. Delete sentences that state the theme. Check the other habits of the story in [AI habits](../../references/craft/ai-habits.md).
5. **Connection pass:** for every remark, memory and aside, name what prompts it and what picks it up, by [the connected-lines rule](../../references/book-repo.md). Connect or cut the ones that have neither. Invented details are the usual offenders.
6. **Knowledge pass:** read each line of speech and thought as the character, with only what they have seen by then, by [what a character knows](../../references/book-repo.md). Rewrite any that assume what the author knows.
7. **Dialogue pass:** run the checks in [dialogue](../../references/craft/dialogue.md) on every exchange.
8. Sentences last.

Save it in `chapters/`, starting with the heading `# Chapter N: Title` ([chapter headings](../../references/book-repo.md)), with title, number and status in the frontmatter, and update `reference.md`.

## 5. Review

Run `review-chapter`. Fix what it confirms, then have it check again. After three rounds with the same serious problem, stop and tell the author.

## 6. Merge and publish

Open a pull request, and merge it when all of these hold:

- the review has no open serious finding;
- no `[Author: ...]` or `[Verify: ...]` placeholder is left;
- the chapter picture and the planned figures are in place;
- nothing is waiting on a privacy or confidentiality answer;
- the site builds.

Otherwise leave it as a draft pull request and say exactly what is needed.

After merging, run `publish-book` for this chapter, then `audiobook` (its `draft` command takes the words from the chapter and asks you only for who is speaking and what each figure or table shows), then publish again with the recording. **A chapter is not finished until its player is at the top of the live page and plays.** Open the page and check before asking for sign-off.

Never skip or postpone the recording because no voices were chosen: record with a provisional cast, as `audiobook` describes. The text goes live first. If recording fails, say so plainly and fix it before calling the chapter done.

Finish with the link, a two-line summary, and the part you're least sure of, and ask the author to read it and sign off. In a `book-wayfinder` session, close the draft/implement ticket once merged, pushed, and recorded, and post the sign-off request on the chapter map's `Author sign-off` ticket. **Don't start the next chapter** until they do.
