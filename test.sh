#!/usr/bin/env bash
# Build the image, render examples/hello.py the way an article would, and check the GIF.
set -euo pipefail
cd "$(dirname "$0")"
IMAGE=figure-kit:test
docker build --network host -t $IMAGE .
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
mkdir "$work/animations" && cp examples/hello.py "$work/animations/"
docker run --rm -u "$(id -u):$(id -g)" -v "$work":/work $IMAGE render hello
docker run -i --rm -u "$(id -u):$(id -g)" -v "$work":/work -v "$PWD/figkit":/k:ro -w /k $IMAGE python - <<'PY'
from PIL import Image
import style
im = Image.open("/work/figures/hello.gif")
ms = 0
for i in range(im.n_frames):
    im.seek(i); ms += im.info["duration"]
assert 2900 <= ms <= 3100, f"duration {ms} ms, expected 3000 (2 plays + 1 s hold)"
im.seek(0); pal = im.getpalette()[:36]
for c in (style.BG, style.INK, style.PRIMARY, style.ACCENT):
    rgb = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    assert any(pal[j:j + 3] == rgb for j in range(0, 36, 3)), f"{c} not pinned in the palette"
print(f"ok: {im.n_frames} frames, {ms} ms, pinned colours present")
PY
