#!/usr/bin/env python3
# /// script
# requires-python = "==3.11.*"
# dependencies = ["bpy==4.2.0", "numpy", "pillow"]
# ///
"""Path trace a cover scene and finish it with the glow, glare and grain a lens would add.

    uv run render.py SCENE.py OUT.jpg [--width 400 --samples 32]     # a quick look
    uv run render.py SCENE.py OUT.jpg --width 900 --samples 64       # final, a few minutes
"""
import argparse
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter


def finish(raw: str, star: list[float] | None, out: str) -> None:
    a = np.asarray(Image.open(raw).convert('RGB').resize((1600, 2400), Image.LANCZOS), np.float32) / 255
    def blur(x, r):
        im = Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8))
        return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
    bright = np.clip((a - .72) / .28, 0, 1)
    glow = blur(bright, 8) * .5 + blur(bright, 35) * .55 + blur(bright, 120) * .8
    small = Image.fromarray((np.clip((a.max(2) - .9) / .1, 0, 1) * 255).astype(np.uint8)).resize((40, 2400)).filter(ImageFilter.GaussianBlur(2)).resize((1600, 2400))
    streak = np.asarray(small, np.float32)[..., None] / 255 * np.array([.3, .5, 1.0], np.float32)
    a = 1 - (1 - a) * (1 - np.clip(glow, 0, 1)) * (1 - np.clip(streak * .5, 0, 1))
    y, x = np.mgrid[0:2400, 0:1600].astype(np.float32)
    # the star's glare: halo and diffraction spikes, as a lens would make them
    if star:
        sx, sy = star[0] * 1600, star[1] * 2400
        dx, dy = x - sx, y - sy; r = np.hypot(dx, dy) + 1
        g = 1.2 * np.exp(-r / 34) + .4 * np.exp(-r / 130) + .10 * np.exp(-r / 420)
        for ang, length, wid in ((.26, 150, 2.0), (.26 + np.pi / 2, 95, 1.6), (.26 + np.pi / 4, 50, 1.3), (.26 - np.pi / 4, 65, 1.3)):
            u = dx * np.cos(ang) + dy * np.sin(ang); v = -dx * np.sin(ang) + dy * np.cos(ang)
            g += .75 * np.exp(-np.abs(u) / length) * np.exp(-(v / wid) ** 2)
        a = 1 - (1 - a) * (1 - np.clip(g[..., None] * np.array([.78, .87, 1.0], np.float32), 0, 1))
    a *= (1 - .45 * np.clip(((x - 800) / 1150) ** 2 + ((y - 1200) / 1600) ** 2, 0, 1))[..., None]
    a *= (1 - .5 * np.clip((700 - y) / 700, 0, 1) - .45 * np.clip((y - 2050) / 350, 0, 1))[..., None]
    a += np.random.default_rng(3).normal(0, .014, a.shape[:2]).astype(np.float32)[..., None]
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(out, quality=93)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("scene")
    ap.add_argument("out")
    ap.add_argument("--width", type=int, default=400)
    ap.add_argument("--samples", type=int, default=32)
    a = ap.parse_args()
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import bpy
    import render_kit
    from bpy_extras.object_utils import world_to_camera_view

    names = {k: v for k, v in vars(render_kit).items() if not k.startswith("__")}
    exec(compile(Path(a.scene).read_text(encoding="utf-8"), a.scene, "exec"), names)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    c = sc.cycles
    c.samples, c.use_denoising, c.adaptive_threshold = a.samples, True, 0.02
    c.max_bounces, c.transmission_bounces, c.volume_bounces, c.sample_clamp_indirect = 10, 10, 0, 8
    c.transparent_max_bounces = 64  # stacked translucent layers
    sc.render.resolution_x, sc.render.resolution_y = a.width, a.width * 3 // 2
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    with tempfile.TemporaryDirectory() as tmp:
        sc.render.filepath = f"{tmp}/raw.png"
        bpy.ops.render.render(write_still=True)
        bpy.context.view_layer.update()
        star = None
        if "star" in bpy.data.objects:
            at = world_to_camera_view(sc, sc.camera, bpy.data.objects["star"].location)
            star = [at.x, 1 - at.y]
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        finish(f"{tmp}/raw.png", star, a.out)
    print(f"{a.out} written")


if __name__ == "__main__":
    main()
