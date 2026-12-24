# How AI-assisted prose fails

Read before drafting and when reviewing. Each habit is a question to ask, never a score or a ban: human writers do all of these, and forcing the opposite of each would be a new formula. Report one only where the passage suffers.

These are defaults, not rules. The book's voice guide and the author's choices come first: mention a departure once, then leave it. Almost all craft advice is experienced people's opinion; points marked *(study)* rest on data, mostly from short lessons or short stories rather than books. *(part)* means only part of the source was read, *(summary)* only a summary of it. *(inference)* means no source says this directly.

## Habits of the story

The tells are in the story, not only the sentences. Over 61,608 stories of about 5,000 words, narrative features alone told AI from human writing with 93% macro-F1, and still did after style edits. Line editing does not reach them. Share of stories showing each habit, AI against human ([StoryScope](https://arxiv.org/pdf/2604.03136) *(part, study)*):

| Habit | AI | Human | Ask |
| --- | --- | --- | --- |
| Narrator explains the theme | 77% | 52% | Delete each sentence that states the meaning. Is anything lost? |
| Emotion shown through the body | 81% | 38% | Would action, thought or a plain word do better than a throat or a breath? |
| Emotion simply named | 8% | 29% | May someone just be angry? |
| No subplots | 79% | 57% | What else is going on in these lives? |
| Protagonist's own action resolves it | 69% | 46% | Could chance or someone else decide it? |
| Resolved by inner acceptance | 47% | 27% | Does anything change outside someone's head? |
| Dialogue as a debate of ideas | 59% | 34% | Do they want something from each other? |
| Smell imagery | 82% | 57% | Is this smell needed? |
| Vague allusion | 72% | 50% | Can it name the real song, shop or book? |
| Morally mixed protagonist | 38% | 59% | What do they do that we can't excuse? |
| Direct address to the reader | 7% | 28% | Would this narrator ever turn and speak? |

In that study Claude had the flattest escalation and most uniform voice, and leaned to convention, epilogues and quiet endings. Later models may differ.

- Tension runs low, mood positive, turns early, set-backs weak. [Tian et al.](https://arxiv.org/pdf/2407.13248) *(part, study)* Mark each turn and ask what gets worse.
- Plot devices repeat, and asking for "something different" helps little. [Same Stories](https://arxiv.org/pdf/2606.17350) *(part, study)*, [Echoes](https://arxiv.org/pdf/2501.00273) *(part, study)* Use the author's particulars. Write down the most predictable turn and ending, then choose on purpose. *(inference)*

## Habits of the sentence

- What professional editors fixed: cliché, redundant explanation, purple prose, poor sentence structure, missing specifics, awkward wording, tense slips. [Can AI writing be salvaged?](https://arxiv.org/pdf/2409.14509) *(part, study)*
- Trailing "-ing" clauses at two to five times the human rate, and nouns made from verbs at 1.5 to 2 times. [Reinhart et al.](https://arxiv.org/pdf/2410.16107) *(part, study)*
- Inflated significance, avoiding plain "is", "not X but Y", groups of three, renaming for variety, "despite challenges" endings. Restore the specific fact each replaced. [Wikipedia, Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) *(part)*
- Vague, upbeat conclusions. [Russell et al.](https://arxiv.org/pdf/2501.15654) *(part, study)*

## Long text

- Contradictions are mostly of fact and time and cluster 40 to 60% of the way through a story. [ConStory-Bench](https://arxiv.org/pdf/2603.05890) *(part, study)* Keep a dated fact sheet. Applying this to a whole book is an extension *(inference)*.

## AI as judge

AI reviewers are weak judges of AI prose: their ratings did not match experts', and models tend to favour their own output. [Art or Artifice](https://arxiv.org/pdf/2309.14556) *(part, study)*, [Evaluating short stories](https://arxiv.org/pdf/2411.02316) *(part, study)*, [Self-preference](https://arxiv.org/pdf/2404.13076) *(part, study)* Ask them for quoted, located evidence, never "is it good?". A clean review means no problems were found, not that the writing is good.
