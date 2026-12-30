---
name: book-cover
description: Design a book's cover and title page. Draws original artwork, sets the title and author over it, has it reviewed, and lets the author choose. Use when the user wants a cover or title page, or once a book's promise is approved.
argument-hint: "[ideas, colors or a complaint about the current cover]"
---

# Book cover

**Default for every book:** always design a full-color book cover (skip only if the author explicitly asks not to, and use monochrome only if requested).

Read [the book repo rules](../../references/book-repo.md), `plan/promise.md` and the back cover first.

## The bar

A cover must look **photographed or filmed, and striking**. Flat shapes, evenly spaced lines, outlined polygons, gradient-on-black and clip art read as machine-made: never show the author one. A graphic, typographic style is fine only when the author asks for it.

You need all of: believable materials (rough rock, glass that refracts), one clear light source with shadows, depth of field, scale that reads (big soft foreground, small sharp distance), and one focal point you can name at thumbnail size.

## 1. Make three concepts

Each is a different idea, not one idea recolored: say in a line what it shows and why it fits. Use the best image source you have, and say which you used:

1. **An image generator** the author has given you access to. Check its terms allow book covers, and keep the prompt in `book/cover/`.
2. **Path tracing**, built in: write a Blender scene using `scripts/render_kit.py` and render it with `scripts/render.py`. Read the kit first, and `examples/the-relay/book/cover/scene.py` in the plugin's repository if you can.
3. **Art or photos the author supplies**, with the right to use them.

```bash
uv run scripts/render.py <scene.py> <concept.jpg>                       # quick look, seconds
uv run scripts/render.py <scene.py> <concept.jpg> --width 900 --samples 64
uv run scripts/cover.py --image <concept.jpg> --title "<title>" --author "<author>" --out <dir>/concept-1
```

Iterate on quick renders, looking at every one, until it clears the bar. Expect several rounds: the first render is usually too dark or too clean. Keep the top third and bottom sixth calm for lettering.

**Original work only:** no copying or imitating a particular book's cover, film art, characters or logos, and no real person's likeness.

## 2. Review before the author sees them

Give a **fresh sub-agent on Opus** (`model: "opus"`) only the finished covers and the kind of book, with this brief: judge as a demanding book designer; does each look like a real photograph or film still, or like something a script drew; what does it seem to be about; are title and author readable at thumbnail size; how to fix it. Fix what holds up and review again. **Don't show the author a cover the reviewer calls computer-drawn.**

## 3. Let the author choose

Show the three in an HTML page, large enough to judge, then ask with `AskUserQuestion`. Repeat until one feels right.

## 4. Save and use it

- Keep the chosen scene (or prompt) in `book/cover/`, so it can be redrawn when the title changes.
- Run `cover.py` with `--out docs/public/cover`, then save the PNG as `docs/public/cover.jpg` (quality about 88) and publish only the JPEG. The PNG is large, and the SVG needs the bundled font installed.
- **Title page:** put the cover at the top of `docs/index.md`, above the included back cover (which carries the title and "by <author>").
- The EPUB uses `docs/public/cover.jpg` as its cover.
