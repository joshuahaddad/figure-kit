"""PNG frames -> GIF: the repo's frames_to_gif.py, with the pinned colours read from a style JSON instead of style.py.
Runs inside the Manim image: python gif.py <frames_dir> <style.json> out.gif"""
import json, sys
from pathlib import Path

from PIL import Image

FPS = 15
src, style, out = Path(sys.argv[1]), json.load(open(sys.argv[2])), sys.argv[3]
frames = [Image.open(p).convert("RGB") for p in sorted(src.glob("*.png"))]
assert frames, f"no frames in {src}"

# Palette: the style colours exactly, then anti-aliasing shades sampled from the clip.
pinned = sorted(set(style["colors"].values()) | {style.get("mat_color", style["colors"]["surface"])})
pinned = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in pinned]
sample = frames[:: max(1, len(frames) // 16)]
w, h = sample[0].size
strip = Image.new("RGB", (w, h * len(sample)))
for i, im in enumerate(sample):
    strip.paste(im, (0, i * h))
shades = strip.quantize(colors=256 - len(pinned), method=Image.Quantize.MEDIANCUT).getpalette()[: 3 * (256 - len(pinned))]
pal = Image.new("P", (1, 1))
pal.putpalette([v for c in pinned for v in c] + shades)

gif, durations = [], []
prev_end = 0
for i, im in enumerate(frames):
    # GIF stores times in 10 ms steps: round the running clock, not each frame, or 15 fps plays 10% fast.
    end = round((i + 1) * 100 / FPS) * 10
    ms, prev_end = end - prev_end, end
    q = im.quantize(palette=pal, dither=Image.Dither.NONE)
    if gif and q.tobytes() == gif[-1].tobytes():
        durations[-1] += ms  # held frame: stretch the previous one instead of storing it again
    else:
        gif.append(q)
        durations.append(ms)
gif[0].save(out, save_all=True, append_images=gif[1:], duration=durations, loop=0)
