#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6", "torch", "diffusers>=0.37", "transformers>=5", "accelerate", "pillow"]
# ///
"""Paint the picture at the top of a chapter with FLUX.2 klein 4B (Apache 2.0).

    uv run paint.py 01-slug [02-slug ...] [--seed N] [--out DIR]

Run it from the book repository's root. Prompts are in book/pictures.yml; see
references/figures.md. A first run downloads about 16 GB.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

MODEL = "black-forest-labs/FLUX.2-klein-4B"
SOURCE = Path("book/pictures.yml")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("names", nargs="+", help="chapter file names without .md")
    parser.add_argument("--seed", type=int, help="override the recorded seed")
    parser.add_argument("--out", type=Path, default=Path("docs/public/chapters"))
    args = parser.parse_args(argv)
    if not SOURCE.is_file():
        print(f"error: {SOURCE} is missing", file=sys.stderr)
        return 1
    book = yaml.safe_load(SOURCE.read_text("utf-8")) or {}
    pictures = book.get("pictures") or {}
    bad = [n for n in args.names if not (pictures.get(n) or {}).get("prompt")]
    if bad:
        print(f"error: no prompt in {SOURCE} for: {', '.join(bad)}", file=sys.stderr)
        return 1

    import torch
    from diffusers import Flux2KleinPipeline

    pipe = Flux2KleinPipeline.from_pretrained(MODEL, torch_dtype=torch.bfloat16)
    if torch.cuda.is_available():
        pipe.enable_model_cpu_offload()
    args.out.mkdir(parents=True, exist_ok=True)
    for name in args.names:
        entry = pictures[name]
        seed = args.seed if args.seed is not None else entry.get("seed", 31)
        prompt = f"{entry['prompt']} {book.get('style', '')}".strip()
        image = pipe(prompt=prompt, width=1344, height=640, num_inference_steps=4,
                     guidance_scale=1.0, generator=torch.Generator().manual_seed(seed)).images[0]
        target = args.out / f"{name}.jpg"
        image.save(target, quality=90)
        print(f"{target} (seed {seed})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
