"""Sample a GIF into a contact sheet by playback time: uv run --with pillow frames.py in.gif out.png [n]
Held frames are merged into one long frame by frames_to_gif.py, so sample by each frame's duration, not its index."""
import sys
from PIL import Image, ImageDraw

src, out = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 12
im = Image.open(src)
starts, t = [], 0
for i in range(im.n_frames):
    im.seek(i); starts.append(t); t += im.info.get("duration", 100)
total_ms = t
# n evenly spaced times, last one inside the final (held) frame; each maps to the frame showing at that time.
times = [round(j * (total_ms - 1) / (n - 1)) for j in range(n)]
idx = [max(i for i, s in enumerate(starts) if s <= tm) for tm in times]
assert idx[0] == 0 and idx[-1] == im.n_frames - 1
frames = []
for i in idx:
    im.seek(i); frames.append(im.convert("RGB").copy())
w, h = frames[0].size
scale = 640 / w
tw, th = int(w * scale), int(h * scale)
cols = 3
rows = -(-len(frames) // cols)
sheet = Image.new("RGB", (cols * tw, rows * (th + 24)), "white")
d = ImageDraw.Draw(sheet)
for j, (i, tm) in enumerate(zip(idx, times)):
    x, y = (j % cols) * tw, (j // cols) * (th + 24)
    sheet.paste(frames[j].resize((tw, th)), (x, y + 24))
    d.text((x + 6, y + 4), f"frame {i}/{im.n_frames-1}  t={tm/1000:.1f}s", fill="black")
sheet.save(out)
print(f"{im.n_frames} stored frames, {total_ms/1000:.1f}s, sheet {out}")
