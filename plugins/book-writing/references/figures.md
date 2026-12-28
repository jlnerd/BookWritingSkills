# Figures and chapter pictures

Every book gets them by default, fitted to the kind of book. The author can turn either off: `figures: false` or `pictures: false` in `book/book.yml`, or by saying so.

| Book | Figures | Picture atop each chapter |
| --- | --- | --- |
| Nonfiction: history, science, argument, how-to | charts, maps, diagrams, timelines | yes |
| Fiction | maps or plans the reader needs to follow the story. No charts | yes |
| Memoir | a map or family tree where it helps | yes |

"Chapter" includes an introduction or conclusion that has its own chapter file.

The chapter plan lists the picture and every figure, so the author steers them before drafting. The finished art is seen at sign-off.

## Figures

**A figure earns its place** by showing what prose does badly: how amounts compare, where things are, what came when, how parts connect. A nonfiction chapter usually has 2 to 5. None is better than a decorative one. For each, the plan says what it shows, the point the reader takes from it, and where its data comes from.

- **Real data only.** Every number, date, place and border comes from a source that was opened and read, and is in `reference.md`. A shape that isn't to scale or surveyed says so in its caption ("schematic"). Inference is marked as inference.
- **One SVG file each**, in `docs/chapters/figures/NN-slug/name.svg`, so it works on the site, in the EPUB and in print. A short script may draw it, from data typed out in that script; keep the script in `book/figures/`.
- **Give the SVG its own light background**, so it reads on dark pages too. Set `width`, `height` and `viewBox`. Style with attributes such as `fill` and `font-size`, not a stylesheet, which the PDF only partly reads. Text must be readable on a phone: draw about 400 wide, with text at least 14.
- **Don't rely on color alone**: label the lines and regions, or vary their pattern.
- Follow the `dataviz` skill for charts, if it is there.

In the chapter, each figure is introduced by the prose, then placed with a description for those who can't see it and a numbered caption with its source:

```markdown
![Bar chart: most of the captives went home, and few stayed.](figures/03-captives/outcomes.svg)

*Figure 1. What became of the captives. Counts from [Author 1980](https://example.org), read in full.*
```

Figures are numbered from 1 in each chapter. The recording needs a two or three sentence spoken explanation of each, in `book/audio/notes/NN-slug.yml`; `audiobook`'s `draft` command lists what is missing.

**Look at every figure** as rendered, at phone width: no clipped or overlapping labels.

## Chapter pictures

An AI-made scene at the top of the chapter, 1344 by 640, painted with FLUX.2 klein 4B (Apache 2.0, free, runs locally).

1. Add the chapter to `book/pictures.yml`:

   ```yaml
   style: Epic cinematic widescreen still, dramatic volumetric light, photorealistic, muted colour, fine detail.
   pictures:
     01-the-echo:
       seed: 31
       prompt: Name the place, the year, each person's appearance and clothing, and what they are doing.
   ```

   Keep one `style` for the whole book. Check the prompt against the research or `reference.md` first.
2. Paint it, from the repository's root. Try a few seeds, keep the best, and record its seed:

   ```bash
   uv run <this plugin>/skills/write-chapter/scripts/paint.py 01-the-echo --seed 5
   ```

3. **Look hard at it**: wrong people, dress, buildings or objects, modern things, extra limbs, lettering. Repaint until it is right.
4. Name it in the chapter's front matter:

   ```yaml
   cover:
     src: /chapters/01-the-echo.jpg
     alt: A woman at a ship's window, watching a ring of rock
   ```

The site, EPUB and PDF label it "An AI-made illustration." To say more, set `picture_label` in `book/book.yml`, such as `An AI-made illustration, not a historical record.` for a history. Never pass a picture off as a photograph or a record, and don't paint a real person's likeness.

A first run downloads about 16 GB from `huggingface.co`, so a cloud session must be allowed to reach it. Without a GPU it needs about 16 GB of memory and takes a few minutes a picture. An image generator the author supplies works too, if its terms allow books; keep the label.

If the picture can't be made in this session, say so and leave the chapter's pull request as a draft. Don't quietly publish without it.

## A site set up before pictures existed

`book.py init` never overwrites files. If the site doesn't show a chapter's picture, copy the `cover` parts of `publish-book`'s `assets/site` theme and config into the book's.
