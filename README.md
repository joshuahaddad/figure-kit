# figure-kit

One look for every article's Manim figures: the style, the GIF pipeline and the review-loop briefs, in a pinned Docker image.

## Use it from an article

```bash
# make_animations.sh
set -euo pipefail; cd "$(dirname "$0")"
TAG=v0.1.0
KIT=${FIGURE_KIT:-https://github.com/joshuahaddad/figure-kit.git#$TAG}  # or FIGURE_KIT=~/writing-repos/figure-kit
IMAGE=figure-kit:$TAG
docker image inspect $IMAGE >/dev/null 2>&1 || docker build --network host -t $IMAGE "$KIT"
docker run --rm -u "$(id -u):$(id -g)" -v "$PWD":/work $IMAGE render "$@"
```

Scenes live in `animations/<name>.py`, one Scene each, and start with `import style`. Output goes to `figures/<name>.gif` (or `.png` for a still). The repo root is on `PYTHONPATH`, so scenes can import the article's reference code.

## The style

A near-black plate in a 6 px mat with rounded corners, so it reads as a card on white and dark pages. Ink text, Okabe-Ito orange and sky for meaning, plum only for emphasis boxes. CMU Serif text, Euler maths. Calm motion: run_time 1, smooth, 1.5 s holds. Full spec: `STYLE.md`.

## Review loop

`loop/` holds the briefs the figure-loop skill hands to subagents: `BRIEF.template.md` (designer and coder), `STUDENT.md` (cold reviewer), `TRIAGE.md` (designer), `frames.py` (contact sheet by playback time) and one worked round in `example/`.

## Why it's built this way

- PNG frames, then our own GIF: Manim's GIF output dithers every frame, shifting colours and bloating files.
- `style.py` patches `Scene.wait`: in PNG mode Manim writes a still wait as one frame, deleting every hold.
- GIF times are 10 ms steps: the running clock is rounded, not each frame, or 15 fps plays 10% fast.
- Held frames are merged into one long frame, so `frames.py` samples by duration, not index.
- The palette pins every style colour first, so rare colours aren't dropped by quantising.
- No white fills or opacity on the dark plate: they show as grey slabs and brown orange.
- `docker build --network host`: the default build network can't reach the TeX mirror. TeX Live 2024 is frozen, so `tlmgr` uses the historic repo.

## Versioning

Bump the tag on any visual change. Articles pin a tag, so old posts re-render byte for byte. `./test.sh` builds the image and checks a smoke render.

## New style round

`lab/` is frozen: the specimen, the variant JSONs from rounds 1 to 3, `render.sh`, and `Dockerfile.lab` with the candidate fonts. Use it only to pick a new style (see the ab-round skill), then fold the picks into `figkit/style.py` and `STYLE.md`.
