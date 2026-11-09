#!/bin/sh
# Render specimen stills for the given variant ids (e.g. round2/3B; default: every styles/*/*.json) to <round>/<id>.png,
# plus GIFs for round 3's emphasis (Q4) and motion (Q5) variants, and the page strips.
# Round 1 was rendered with the stock image; later rounds need figure-kit-lab (see Dockerfile.lab).
set -e
cd "$(dirname "$0")"
IMAGE=${IMAGE:-figure-kit-lab}
ids="$*"; [ -n "$ids" ] || ids=$(cd styles && ls */*.json | sed 's/\.json$//')
run() { docker run --rm --user "$(id -u):$(id -g)" -v "$PWD":/work -w /work "$@"; }
gif() {  # gif <id> <scene> <quality flag> [env...]: PNG frames, then gif.py (the repo's frames_to_gif approach)
  id=$1 scene=$2 q=$3; shift 3; name=$(echo "$id" | tr / _); md=media/clip_$name
  rm -rf "$md"
  run -e STYLE="styles/$id.json" "$@" "$IMAGE" sh -c \
    "manim $q --format png --media_dir $md specimen.py $scene && python gif.py $md/images/specimen styles/$id.json $id.gif"
}
for id in $ids; do
  name=$(echo "$id" | tr / _)
  case $id in
    round3/5*) gif "$id" Beat -qm; continue ;;                 # motion: a clip only, at the real size
    round3/4*) gif "$id" Specimen -ql -e ANIMATE=1 ;;          # emphasis: a small clip as well as the still
  esac
  run -e STYLE="styles/$id.json" "$IMAGE" manim -qm -s --format png -o "$name" specimen.py Specimen
  cp "media/images/specimen/$name.png" "$id.png"
done
strips() {  # strips <round> <ids...>: each still in a white and a Substack-dark page column
  r=$1; shift
  run "$IMAGE" sh -c "for o in $*; do python page_strip.py $r/\$o.png $r/\${o}_white.png '#FFFFFF' && python page_strip.py $r/\$o.png $r/\${o}_dark.png '#1A1A1A'; done"
}
# Round 1 Q2: each framing in a white page column (2A = 1A render, 2C = 1C render)
run "$IMAGE" sh -c 'python page_strip.py round1/1A.png round1/2A_page.png && python page_strip.py round1/2B.png round1/2B_page.png && python page_strip.py round1/1C.png round1/2C_page.png'
strips round2 1A 1B 1C
strips round3 1A 1B 1C
