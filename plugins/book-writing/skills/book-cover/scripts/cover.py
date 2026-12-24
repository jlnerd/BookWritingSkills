#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["resvg-py>=0.1.5"]
# ///
"""Set a title and author over cover artwork, and write an SVG and a PNG.

    cover.py --image picture.jpg --title T --author A [--subtitle S] --out docs/public/cover

The picture comes from render.py (or SVG art with --art), 1600x2400. Keep its top third and bottom sixth calm:
the lettering goes there. Text is set by this script, so it is never misspelled.
"""
import argparse
import base64
import re
from html import escape
from pathlib import Path

FONT = "Cormorant Garamond, EB Garamond, Georgia, DejaVu Serif, serif"
FONTS = Path(__file__).resolve().parent.parent / "fonts"  # Cormorant Garamond, SIL OFL


def lines(title: str) -> tuple[str, list[str]]:
    """Split off a leading article, set small, and stack the rest."""
    words = title.split()
    lead = words.pop(0) if len(words) > 1 and words[0] in {"THE", "A", "AN"} else ""
    out: list[str] = []
    for word in words:
        if out and len(out[-1]) + len(word) < 10:
            out[-1] += " " + word
        else:
            out.append(word)
    return lead, out


def compose(art: str, title: str, author: str, subtitle: str = "", ink: str = "#f4f1ea") -> str:
    art = re.sub(r"\A\s*(<\?xml[^>]*\?>)?\s*<svg[^>]*>|</svg>\s*\Z", "", art)
    lead, rows = lines(title.upper())
    size = min(420, int(1300 / (0.68 * max(len(r) for r in rows))))

    def text(value: str, y: int, px: int, spacing: float, opacity: float = 1) -> str:
        return (f'<text x="{800 + px * spacing / 2:.0f}" y="{y}" font-family="{FONT}" font-size="{px}" '
                f'text-anchor="middle" letter-spacing="{px * spacing:.0f}" fill="{ink}" '
                f'opacity="{opacity}">{escape(value)}</text>')

    words = []
    top = 230
    if lead:
        words.append(text(lead, top, 110, 0.6, 0.9))
        top += 40
    base = top + int(size * 0.72)
    words += [text(row, base + i * int(size * 0.95), size, 0.04) for i, row in enumerate(rows)]
    if subtitle:
        words.append(text(subtitle, base + (len(rows) - 1) * int(size * 0.95) + 110, 64, 0.04, 0.85))
    words.append(text(author.upper(), 2260, 84, 0.22))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="2400" viewBox="0 0 1600 2400">'
            f'<rect width="1600" height="2400" fill="#05070d"/>{art}{"".join(words)}</svg>')


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--image", help="a rendered picture, 2:3, to set the lettering over")
    ap.add_argument("--art", help="or SVG artwork, for a deliberately graphic cover")
    for name in ("title", "author", "out"):
        ap.add_argument(f"--{name}", required=True)
    ap.add_argument("--subtitle", default="")
    ap.add_argument("--ink", default="#f4f1ea", help="lettering colour")
    a = ap.parse_args(argv)
    if bool(a.image) == bool(a.art):
        ap.error("give --image or --art")
    if a.image:
        kind = "png" if a.image.lower().endswith(".png") else "jpeg"
        data = base64.b64encode(Path(a.image).read_bytes()).decode()
        art = f'<image width="1600" height="2400" href="data:image/{kind};base64,{data}"/>'
    else:
        art = Path(a.art).read_text(encoding="utf-8")
    svg = compose(art, a.title, a.author, a.subtitle, a.ink)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.with_suffix(".svg").write_text(svg, encoding="utf-8")
    import resvg_py

    out.with_suffix(".png").write_bytes(bytes(resvg_py.svg_to_bytes(svg_string=svg, font_files=[str(f) for f in FONTS.glob("*.ttf")])))
    print(f"{out}.svg and {out}.png written")


if __name__ == "__main__":
    main()
