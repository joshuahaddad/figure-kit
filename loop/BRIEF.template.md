# Shared brief: figures for <post title>

Fill this in once per article and save it as `figures/BRIEF.md`. Every designer and coder agent gets it.

**The post:** <title>. The text is at `<draft path>`.

**The reader:** <who; default: a software or ML engineer who knows the original transformer in outline>. They read on a phone or laptop, in a white or dark column about 680 px wide. Many only glance at the figures, so each GIF has to make one point that lands without reading the paragraph.

**The author's brand:** how theory connects to engineering. Plain and concrete, no hype.

**Medium:** an animated GIF made with Manim CE v0.19.0 through figure-kit. `./make_animations.sh <name>` turns `animations/<name>.py` into `figures/<name>.gif`. One Scene class per file. `-qm` (720p) at 15 fps.

**Style:** follow figure-kit's `STYLE.md` (dark plate, ink + plum, CMU Serif + Euler). `import style` and use its constants; never `WHITE`, never opacity to dim.
- Colour meaning for this post: <PRIMARY = …; SECONDARY = …; TARGET = …>.
- Progressive highlighting: one piece at a time (`style.box`, `style.dim`, Transform).
- First frame not blank (Substack and email show it as the poster). End on a 2 to 3 s held still.
- 8 to 20 s, under 1 MB if possible, hard cap 5 MB.
- Labels at `style.SMALL` or larger. Notation as in the article: <symbols>.
- Numbers: only those in the article, from <source, e.g. `reference.py`>. Compute them with NumPy in the scene and assert them.

**Simplicity:** each scene is one short, readable file with no shared framework beyond `style`. The repo root is on `PYTHONPATH` in the image, so `from <reference module> import …` works.
