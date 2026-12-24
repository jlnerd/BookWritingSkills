#!/usr/bin/env python3
"""Count repetitive prose habits in a chapter. Warnings only: it flags, it can't judge.

    prose_lint.py CHAPTER.md [--voice voice.md] [--reference reference.md] [--names Ann,Bo]

With --voice, the chapter is compared with the guide's approved passages. English only.
"""
import argparse
import re
import sys

PRONOUNS = {"i", "he", "she", "they", "he'd", "she'd", "they'd", "i'd"}

# Feeling told through the body: a body part doing what feelings do, or a held or released breath.
BODY = re.compile(
    r"\b(?:throat|chest|stomach|gut|jaw|heart|pulse|breath|ribs|spine|shoulders|lungs)\b[^.!?]{0,25}?"
    r"\b(?:tighten(?:ed|s)?|clench(?:ed|es)?|dropp?(?:ed|s)?|sank|sinks?|caught|catch(?:es)?|"
    r"pound(?:ed|s)?|hammer(?:ed|s)?|lurch(?:ed|es)?|knot(?:ted|s)?|twist(?:ed|s)?|rac(?:ed|es)|"
    r"flutter(?:ed|s)?|ach(?:ed|es))\b"
    r"|\b(?:held|released|let out) (?:a|her|his|their|my) breath\b", re.I)
# A sentence that ends on a comma and an "-ing" clause: ", leaving the room silent."
TRAILING_ING = re.compile(r",\s+(?:\w+ly\s+)?([a-z]{2,}ing)\b[^,;:]*[.!?]?$")
NOT_PARTICIPLES = {"anything", "during", "evening", "everything", "including", "morning", "nothing",
                   "something", "spring", "string", "thing"}


def paragraphs(text):
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    out = []
    for block in re.split(r"\n\s*\n", text):
        block = block.strip()
        if not block or block.startswith("#") or block == "·" or re.fullmatch(r"\*[^*]+\*", block):
            continue
        out.append(" ".join(block.split()))
    return out


def approved(voice):
    part = voice.split("## Approved passages", 1)
    if len(part) < 2:
        return ""
    lines = part[1].split("\n## ", 1)[0].splitlines()
    return "\n".join(line[1:].strip() for line in lines if line.startswith(">"))


def narration(paragraph):
    """Sentences outside quoted speech, without bare 'he said' tags."""
    out = []
    for sentence in re.split(r"(?<=[.!?])\s+", re.sub(r'["“][^"”]*["”]', "\0", paragraph)):
        tag = "\0" in sentence
        sentence = sentence.replace("\0", "").strip(" ,.")
        words = re.findall(r"[A-Za-z][A-Za-z'’-]*", sentence)
        if words and not (tag and len(words) <= 8 and "said" in words):
            out.append((sentence, [w.lower().replace("’", "'") for w in words]))
    return out


def measure(text, names):
    who = PRONOUNS | names
    paras = paragraphs(text)
    sents = [s for p in paras for s in narration(p)]
    if not sents:
        return None
    person = [words[0] in who for _, words in sents]
    window = max(range(max(1, len(sents) - 9)), key=lambda i: sum(person[i:i + 10]))
    opening = [narration(p) for p in paras if not p.startswith(('"', "“"))]
    opening = [s[0] for s in opening if s]
    ands = [s for s, words in sents if words.count("and") >= 2]
    body = [s for s, _ in sents if BODY.search(s)]
    ing = [s for s, _ in sents if (m := TRAILING_ING.search(s)) and m[1] not in NOT_PARTICIPLES]
    return {
        "sentences": len(sents),
        "person": sum(person) / len(sents),
        "window": sum(person[window:window + 10]),
        "window_text": [s for s, _ in sents[window:window + 10]],
        "paragraphs": sum(w[0] in who for _, w in opening) / max(1, len(opening)),
        "ands": len(ands) / len(sents),
        "and_text": ands,
        "body": len(body) / len(sents),
        "body_text": body,
        "ing": len(ing) / len(sents),
        "ing_text": ing,
    }


def warnings(chapter, samples):
    out = []
    base = samples["person"] if samples else None
    if chapter["person"] > 0.5 or (base is not None and chapter["person"] > base + 0.10):
        out.append(("sentences opening with a person", f"{chapter['person']:.0%}", []))
    if chapter["window"] >= 8:
        out.append(("such openers within 10 sentences", str(chapter["window"]), chapter["window_text"]))
    if chapter["paragraphs"] > 0.6:
        out.append(("narration paragraphs opening with a person", f"{chapter['paragraphs']:.0%}", []))
    if chapter["ands"] > max(0.08, 2 * (samples["ands"] if samples else 0)):
        out.append(("sentences with two or more 'and'", f"{chapter['ands']:.0%}", chapter["and_text"]))
    for key, floor, label in (("body", 0.03, "feeling told through the body"),
                              ("ing", 0.08, "sentences ending on an '-ing' clause")):
        # At least three, so one in a short sample never warns.
        if len(chapter[f"{key}_text"]) >= 3 and chapter[key] > max(floor, 2 * (samples[key] if samples else 0)):
            out.append((label, f"{chapter[key]:.0%}", chapter[f"{key}_text"]))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("chapter")
    ap.add_argument("--voice")
    ap.add_argument("--reference", help="names are read from '- **Name:**' lines")
    ap.add_argument("--names", default="")
    a = ap.parse_args(argv)
    read = lambda p: open(p, encoding="utf-8").read()
    names = {n.strip().lower() for n in a.names.split(",") if n.strip()}
    if a.reference:
        names |= {n.lower() for n in re.findall(r"^- \*\*([A-Z][\w'-]*):\*\*", read(a.reference), re.M)}
    chapter = measure(read(a.chapter), names)
    if not chapter:
        sys.exit("no narration found")
    samples = measure(approved(read(a.voice)), names) if a.voice else None
    print(f"{'':22}{'chapter':>9}{'samples':>9}")
    for label, key, fmt in (("narration sentences", "sentences", "d"), ("person openers", "person", ".0%"),
                            ("most in 10", "window", "d"), ("paragraph openers", "paragraphs", ".0%"),
                            ("two or more 'and'", "ands", ".0%"),
                            ("body-told feeling", "body", ".0%"), ("trailing '-ing'", "ing", ".0%")):
        base = format(samples[key], fmt) if samples else "-"
        print(f"{label:22}{format(chapter[key], fmt):>9}{base:>9}")
    found = warnings(chapter, samples)
    for what, value, passages in found:
        print(f"WARNING: {what}: {value}")
        for p in passages:
            print(f"    {p[:100]}")
    if not found:
        print("no warnings")


if __name__ == "__main__":
    main()
