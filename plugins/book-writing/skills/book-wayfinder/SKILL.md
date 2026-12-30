---
name: book-wayfinder
description: Run a whole book as a map of maps, by extending wayfinder. One book map holds the promise, main arcs and a light outline. Each chapter then gets its own map, one at a time, and the next opens only after the author signs off on the last. Use only when the user asks to start, run or continue a book.
argument-hint: "[book idea | book or chapter map number] [owner/repo]"
disable-model-invocation: true
---

# Book wayfinder

This is `wayfinder` from the `aifactory-base` plugin, used at two levels. **Read that skill first and follow all of it**, except where this file changes it. If the plugin is not loaded, read it with `gh api repos/jlnerd/AiFactory-BaseSkills/contents/plugins/aifactory-base/skills/wayfinder/SKILL.md -H "Accept: application/vnd.github.raw"`.

Also read [the book repo rules](../../references/book-repo.md).

Request: `$ARGUMENTS`

| | Book map | Chapter map |
| --- | --- | --- |
| **How many** | One | One per chapter, one open at a time |
| **Destination** | A finished book that keeps its promise | One chapter the author has signed off |
| **Decides** | Promise, main arcs, voice, what each chapter is for | How this chapter does its job |
| **Leaves open** | The detail of every chapter not yet reached | Nothing |
| **Closes when** | The whole-book read passes and the files are built | The author signs off and the book map is updated |

Never write the book in one pass. What a chapter turns out to be changes what the next one should be.

## 1. Set up

- Use a **private** repo for the book. If there is none, ask before creating one.
- Ask whether the reading site may be public. GitHub Pages sites from personal accounts can be read by anyone, even when the repo is private. If the author says no, or hopes to sell the book to a publisher and is unsure, leave publishing off until they choose a private host.
- Create the files in the book repo layout, and enable this plugin in the repo's `.claude/settings.json` so chapter sessions load it.

## 2. The book map

| Ticket | Type | Runs |
| --- | --- | --- |
| Agree the promise, main arcs and outline | questioning | `book-plan` |
| Choose the voice | prototype | `book-voice` |
| Design the cover and title page | prototype | `book-cover` |
| Set up the site | implement, after the go | `publish-book` |
| Chapter 1 | chapter map, after the go | section 3 |

Keep it a sketch. Later chapters are **not** tickets: they stay under "Not yet specified", one line each, because their detail depends on chapters not yet written.

**Cover by default:** always include designing a full-color book cover via `book-cover` unless the author explicitly asks to skip it.

Ask for the go once the voice is chosen. It allows chapters to be merged and published to the reading site as they are finished. It does **not** allow starting the next chapter without a sign-off.

## 3. A chapter map

Create it as a map issue that is a child of the book map, titled with its own number: `[wayfinder:map:57:P0] Chapter 3: <title>`. Its Notes quote the chapter's outline entry, the arcs it touches, and what the previous sign-off changed.

| Ticket | Type | Runs | Blocked by |
| --- | --- | --- | --- |
| Interview, and agree the chapter plan | questioning | `write-chapter`, steps 1 to 3 | |
| Research a question (as many as needed) | research | a sub-agent | |
| Draft, review, merge, publish and record | implement | `write-chapter`, steps 4 to 6 | interview, research |
| Author sign-off | questioning | section 4 | draft |
| Update the book map | task | section 5 | sign-off |

- Agreeing the chapter plan is this map's go. Don't ask for another. The plan includes the chapter's picture and figures ([figures and pictures](../../references/figures.md)).
- If research changes the plan in a way that matters, bring it back to the author before drafting.
- There is no `qa` or `report` ticket at this level: `review-chapter` runs inside the draft ticket, and the sign-off is the real test.
- A chapter map is a good place to start a fresh session. Everything it needs is in the repo and on the map.

## 4. Sign-off

Send the author the link to the published chapter, two or three things to look at, and the part you are least sure of. Then **stop and wait.**

- **Notes** go to `revise-chapter`, which republishes. Ask again. There is no limit on rounds.
- **Signed off** means the author said so, in their own words, about this chapter. Silence, a compliment on one passage, or a passed review is not a sign-off.
- Don't open the next chapter's map, or draft ahead, while waiting. Collecting research the outline already calls for is fine.

## 5. Update the book map

After each sign-off, compare the finished chapter with the plan:

1. Mark what the chapter actually did to each main arc in `plan/outline.md`, and update `reference.md`.
2. Look ahead. Which later chapters does this strengthen, weaken or make unnecessary? What did it promise the reader?
3. **Small adjustments** to later sketches: make them, and list them for the author.
4. **Changes to the promise, a main arc, the ending, or the number or order of chapters:** propose them with a recommendation, and wait for the author's decision.
5. If a chapter already signed off now needs to change, say which and why. It is reopened only if the author agrees, and then needs a new sign-off.
6. Check the back cover (`book/back-cover.md`) against the chapter just signed off and the updated outline. Refine what no longer fits, have the Opus sub-agent review any change, re-record the title page, republish, and show the author the old and new text at the next sign-off. A change to what it promises is a change to the promise: ask first.
7. Close the chapter map, add its line to the book map, and open the next chapter's map.

## 6. Finish

When the last chapter is signed off, create the whole-book `qa` ticket, run with `review-chapter`. Failures become `revise-chapter` tickets, and each changed chapter gets a new sign-off. When it passes, build the final files with `publish-book`.

Skip wayfinder's closing report, podcast and presentation: the book is the deliverable. Offer the combined audiobook, and close the book map with links to everything.
