"""Composite a still onto a Substack-like column (white by default, or the colour in argv[3]) (680 px wide, grey bars for prose) at 2x for sharpness."""
import sys
from PIL import Image, ImageDraw

src, out = sys.argv[1], sys.argv[2]
bg = sys.argv[3] if len(sys.argv) > 3 else "#FFFFFF"
bar = "#E3E3E6" if bg.upper() == "#FFFFFF" else "#3A3A3A"  # prose stand-in
K, COL, PAD = 2, 680, 40  # scale, Substack column width, side padding
im = Image.open(src).convert("RGB")
im = im.resize((COL * K, round(im.height * COL * K / im.width)), Image.LANCZOS)
W = (COL + 2 * PAD) * K
lines = lambda n: n * 26 * K
H = lines(3) + 24 * K + im.height + 24 * K + lines(3) + 20 * K
page = Image.new("RGB", (W, H), bg)
d = ImageDraw.Draw(page)
def prose(y, widths):
    for i, w in enumerate(widths):
        d.rounded_rectangle([PAD * K, y + i * 26 * K, (PAD + COL * w) * K, y + i * 26 * K + 10 * K], 5 * K, fill=bar)
prose(10 * K, [1, 0.97, 0.6])
y = lines(3) + 24 * K
page.paste(im, (PAD * K, y))
prose(y + im.height + 34 * K, [0.98, 1, 0.45])
page.save(out)
