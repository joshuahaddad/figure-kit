# Design-system brief: a dark plum style for the series' Manim GIFs

Scope: every dimension a reusable explanatory-animation style has to decide, with renderable A/B options for a dark, plum-led direction. **★ = worth an A/B render** (10 marked). The dimensions are ranked by their effect on comprehension and on how recognisable the series is. Contrast ratios are WCAG 2.x relative-luminance ratios I computed for these hex values. Colour-blind (CVD) checks use the Machado 2009 matrices at full severity and CIELAB ΔE. Below about 15 ΔE, two colours read as the same.

## What the current frames tell us (finals.png, style.py)

- **Colour grammar works and is worth keeping.** Orange means the stored key or the delta rule, and blue means the query, interference or the plain sum. That mapping is the series' strongest identity. Keep it across the move to dark.
- **Two fonts fight each other.** `Text` renders in the container's default serif, and `MathTex` renders in Computer Modern. "k₁" in prose and *k₁* in math look like different symbols. CM's hairlines also thin out when the 1280 px frame is shown at about 680 px (0.53×) or about 360 px on a phone (0.28×).
- **There are too many sizes.** The scenes use font_size 28, 30, 32, 34, 36, 42, 44, 48 and 52, so the scale has no audible steps.
- **The current orange fails as text.** `#E0A030` on white is 2.3:1, below the 4.5:1 that WCAG requires for text and the 3:1 for graphics. Every orange label in the finals is under the line, and grey `#9A9A9A` is 2.8:1. Going dark fixes this almost for free: the same orange is 7.8:1 on `#1E1424`. The current blue `#4678E6` drops to 4.3:1 there, so it needs lightening.
- **Titles, legends and number formats vary by scene.** Some scenes have a title and some do not. One chart has a legend while the others use direct labels. Numbers appear as ".11" in one place and "0.71" in another.

---

## Ranked dimensions

### 1. ★ Colour-meaning grammar (the semantic map)
- **Why it matters:** a reader who learns "orange = the thing written" in article 1 decodes article 5 for free. It is the biggest lever for both comprehension and recognisability.
- **Options:**
  - **A. Keep two roles:** warm = stored, key or the method being proposed; cool = query, interference or the baseline.
  - **B. Two roles plus a third "result or target" role in mint,** used sparingly.
  - **C. Two roles, with every other distinction carried by lightness:** ink against muted, never a third hue.
- **Constraints:** at most 2 meaning-hues in any one frame, plus at most 1 semantic hue. The legend lives in the article's first figure and is never repeated. Never let a hue mean two things within one article.

### 2. ★ Where the plum lives (palette architecture)
- **Why it matters:** plum next to blue is a colour-blind trap. Lilac `#C79BF2` and sky `#6CB8F0` are ΔE 41 for normal vision but **ΔE 2 under deuteranopia**. Pink `#E07BD8` against sky is ΔE 11. So plum must not be a *data* hue beside blue.
- **Options:**
  - **A. Plum is the ground.** Plum-black background and plum-grey neutrals, with data in amber and sky.
  - **B. Neutral near-black ground with plum as the structural accent:** highlight boxes, callout rules and the brand mark. Plum never encodes data.
  - **C. Mid-plum ground,** a softer jump from the white page, with plum-tinted greys.
- **Constraint:** plum may carry *emphasis* (a box shape) but never *category* (a hue a reader must decode) when blue is in the frame.

### 3. ★ Palette roles and tokens
- **Why it matters:** fixed roles stop each scene inventing colours. Datawrapper's style-guide advice: 3 to 10 colours, one accent kept separate from the categorical hues, and separate greys for context data and for non-data elements.
- **Options:** three complete sets. Each ratio is the contrast against that set's background.

| Role | A "Aubergine" (plum ground) | B "Ink + plum accent" | C "Mid plum" |
|---|---|---|---|
| background | `#1E1424` | `#16141C` | `#33233B` |
| surface (cards, table body) | `#2A1D33` | `#211E29` | `#3D2C46` |
| rule / grid (non-data) | `#3B2A44` (1.4:1, deliberately faint) | `#2E2A38` | `#4A3654` |
| muted (context, dimmed) | `#8C7C96` (4.6) | `#8A8696` (5.2) | `#9A8CA3` (4.6) |
| ink (text, outlines) | `#EDE6F0` (14.5) | `#ECEAF0` (15.3) | `#F5EEF7` (12.8) |
| primary, warm (stored/key) | `#F2A541` (8.7) | `#E69F00` Okabe-Ito orange (8.1) | `#FFB454` (8.2) |
| secondary, cool (query/baseline) | `#6CB8F0` (8.3) | `#56B4E9` Okabe-Ito sky (7.9) | `#7CC4FF` (7.8) |
| highlight / accent (emphasis only) | `#C79BF2` lilac (8.0) | `#CC79A7` Okabe-Ito reddish purple (6.0) | `#FF8AC8` pink (6.7) |
| semantic: target / correct | `#5CCB9A` mint (8.9) | `#5CCB9A` (9.1) | `#5CCB9A` (7.2) |
| semantic: error / wrong | `#F2795A` coral (6.5) | `#F2795A` (6.7) | `#F2795A` (5.3) |

- **How many hues:** 2 meaning hues, plus 1 accent that is never data, plus 2 semantic hues, plus a 3-step neutral ramp. More than that and a 680 px GIF reads as confetti.
- **Constraint:** amber against coral is only ΔE 21 under deuteranopia. Never put "error" and "stored" side by side without a glyph (✓/✗) or a different shape.

### 4. ★ Text font (one family for labels, titles and numbers)
- **Why it matters:** at 0.28× on a phone, x-height and open apertures decide whether "v₁" and "ν" or "1" and "l" survive.
- **Options** (each is available as a Google Font and as a Debian package, checked with `apt-cache`):
  - **A. IBM Plex Sans** (`fonts-ibm-plex`): engineering voice, distinct 1/l/I, and pairs with Plex Mono.
  - **B. Inter** (`fonts-inter`): neutral, large x-height, tabular figures via the `tnum` feature.
  - **C. Atkinson Hyperlegible** (`fonts-atkinson-hyperlegible`, plus `-next`): built for low-vision legibility, with very distinct glyphs, and the most character of the three.
- **Constraints:** the font needs tabular figures for counters and DecimalNumber. It must be installed in the Docker image. Use one weight for labels and one heavier weight for titles, never light weights on dark (they bloom thin).

### 5. ★ Math font (LaTeX), matched to the text font
- **Why it matters:** if math and prose come from different families, *k* in an equation looks like a different object from k in a label. CM hairlines also break up at 0.53× on dark.
- **Options:**
  - **A. Sans math to match a sans text font:** `\usepackage[sfdefault]{plex-sans}` with `\usepackage{newtxsf}` (STIX-based sans math italics), or `mathastext` to borrow the text font's letters (Manim ships templates built on it).
  - **B. Heavier serif math:** `newtxmath` (Times-like, sturdy), or Manim's `fourier_utopia` template (`fourier`), which is close to what the finals' serif looks like now.
  - **C. Euler math:** `eulervm`, the 3Blue1Brown-adjacent upright, hand-drawn feel, sturdy strokes, and very recognisable.
- **Constraints:** compile through Manim's `TexTemplate` with `latex` (`fontspec` templates need `xelatex`). Check that the package exists in the image's TeX Live. Before choosing, test ∇, ⊤, ‖·‖, β and subscripts at 0.28×.

### 6. ★ Emphasis and highlight technique
- **Why it matters:** this is the "look here now" signal. One consistent technique teaches the reader where to look. Mixing several makes every one of them weaker.
- **Options:**
  - **A. Dim the rest:** everything else drops to muted or to 30 % opacity, and the focus stays at full ink.
  - **B. Box the focus:** a rounded box in the accent colour, 3 px stroke and no fill, as in the "0.71 v₂" box in the finals.
  - **C. Underline sweep:** an accent bar that draws under the term, with no colour change to the term itself.
- **Constraints:**
  - Glow and halo effects are out, because they band in a 256-colour GIF (see 15).
  - A "colour flash" must stay at 3 or fewer luminance flips per second (WCAG 2.3.1) and must not flash saturated red.
  - Dimming through opacity creates new in-between colours each frame. Prefer a direct swap to the muted token.

### 7. ★ Type scale and hierarchy
- **Why it matters:** with 3 sizes, the eye reads title → label → annotation. With 9 sizes, as now, it reads noise.
- **Options** (Manim font_size at 720p):
  - **A. 3 steps, ratio 1.25:** 30 / 38 / 48.
  - **B. 2 steps plus a hero number:** 32 for everything, 44 for titles, and 64 for the one number the GIF exists to show (e.g. "about 1,500×").
  - **C. 3 steps, ratio 1.33:** 28 / 36 / 48. This is tighter on space but 28 is borderline on a phone.
- **Constraints:** nothing smaller than 30 after the 0.28× phone downscale test. Math gets about +10 % over text at the same step, because TeX glyphs sit smaller. Use colour or weight for hierarchy before size.

### 8. ★ Framing on a white Substack page
- **Why it matters:** a dark rectangle on a white page is a 15 to 19:1 jump. Framed well, it reads as "a figure". Framed badly, it reads as a hole in the page.
- **Options:**
  - **A. Full-bleed dark rectangle with square corners:** the simplest option, and it works on any page colour.
  - **B. Rounded card baked into the frame:** the frame edge is page-white `#FFFFFF`, with a 24 px-radius dark card inset 12 px. GIF transparency is 1-bit, so a soft corner cannot be transparent. Corners show white if a reader uses a dark reading theme.
  - **C. Mid-tone ground** (palette C, `#33233B`, 14.5:1 against white): it softens the jump without a frame.
- **Constraint:** the first frame shows before play starts (per the current brief), so it must already look framed and not empty.

### 9. ★ Motion: easing, pacing, holds, enter/exit
- **Why it matters:** a reader can't rewind a GIF. Pacing decides whether each step is seen before the next one starts. 3Blue1Brown's rule is that every motion has "an identifiable purpose".
- **Options:**
  - **A. Calm, 3Blue1Brown-like:** `smooth` (Manim's default) at 1.0 s, holding 1.5 s after each step.
  - **B. Snappy:** `ease_out_cubic` at 0.5 s to enter, `ease_in_cubic` at 0.3 s to exit, holding 1.0 s plus 0.25 s per word of new label.
  - **C. Data-true:** `linear` for anything that is time or iteration (counters, curves drawing), and `smooth` only for layout moves.
- **Enter/exit vocabulary:**
  - Use `Write` for equations, `Create` for strokes, `GrowFromEdge` for bars, and `FadeIn(shift=0.2·DOWN)` for labels.
  - To exit, *dim to muted* (context stays) before using FadeOut.
  - Transform when an object becomes another (k becomes Sᵀk), never cut.
- **Constraints:**
  - The total runs 8 to 20 s, and the final hold of 2 to 3 s must work as a still.
  - The loop seam cannot be paused (WCAG 2.2.2 asks for pause controls after 5 s, which a GIF lacks). The prose must carry the point, and the alt text must describe it.
  - Keep 15 fps; holds cost almost nothing in a GIF.

### 10. ★ Stroke weights
- **Why it matters:** thin lines vanish at 0.28×. A consistent weight hierarchy also separates data from scaffolding.
- **Background:** Manim CE strokes are about stroke_width × 0.01 scene units, roughly 0.9 px per unit at 720p. The default 4 is about 3.6 px, which shows as about 1.9 px in the column and about 1 px on a phone. That last figure comes from my reading of the Cairo renderer, not re-verified here.
- **Options** (data / structure / emphasis):
  - **A.** 6 / 3 / 8
  - **B.** 8 / 4 / 10 (bold, poster-like)
  - **C.** 5 / 2 / 6, with structure drawn in the rule colour rather than thinner
- **Constraints:** data lines must stay at least 3:1 against the background (WCAG 1.4.11; every data hue above passes). Use round caps and joins.

### 11. Shape language
- **Why it matters:** a consistent fill/outline grammar lets shape carry a second channel, which matters for colour-blind readers (Okabe-Ito: "don't rely on colour alone").
- **Options:**
  - **A. Solid fills for data** (bars, tiles) at opacity 1.0 with no stroke, and outline-only for containers: radius 0.12 units, stroke 3, muted.
  - **B. Tinted fills:** fill opacity 0.25 with a 3 px stroke in the same hue. This reads as "glassy" on dark.
  - **C. Outline-only for everything except the focus,** which fills.
- **Constraint:** fill opacity under 1.0 creates a new blended colour per overlap. Pick 2 opacities at most (1.0 and 0.3) so the GIF palette stays small. Dashed means "target" or "not yet", everywhere.

### 12. ★ Layout grid, margins, safe area, aspect ratio
- **Why it matters:** fixed regions (title top-left, readout top-right) mean the reader knows where to look before the motion starts.
- **Options:**
  - **A.** 16:9 (1280×720), 0.5-unit margin, and a 12-column grid.
  - **B.** 3:2 (1080×720). Text is 1.2× larger in the column for the same font_size.
  - **C.** 4:3 or 5:4. This is the best fit for phone reading but crowds side-by-side scenes.
- **Constraints:**
  - Keep a 0.5-unit safe margin, and 1.0 units if the card frame (8B) is used.
  - The title sits at a fixed position, or there is never a title (decide which).
  - Each GIF makes one point.

### 13. Arrows and annotation callouts
- **Why it matters:** callouts are how the frame "speaks". Inconsistent arrowheads and leader lines look like different authors.
- **Options:**
  - **A.** A straight leader 3 px in muted, a small filled head (tip 0.15 units), and the label in the hue of the thing it points at (the "← crosstalk" in the finals).
  - **B.** Labels placed directly beside the mark with no arrows (Tufte/Okabe-Ito direct labelling).
  - **C.** A curved leader (`CurvedArrow`, angle 0.4) in the accent colour, used for "watch this" asides only.
- **Constraint:** prefer direct labels to legends. Never use more than 2 arrows on screen at once.

### 14. Chart styling (axes, ticks, gridlines, number format)
- **Why it matters:** charts carry the article's numbers. Ink spent on scaffolding is ink taken from the data (Tufte's data-ink).
- **Options:**
  - **A. Minimal:** axes in muted at 2 px, no gridlines, 3 to 5 ticks, and end-of-line value labels (as now).
  - **B. Faint grid:** horizontal gridlines only, in the rule colour (1.4:1, deliberately below 3:1, which 1.4.11 allows because gridlines are not required for understanding).
  - **C. Reference line only:** one dotted line at the meaningful value (e.g. "1 = error as big as the value").
- **Constraints:**
  - Use the same decimals for the same quantity (".11" or "0.11", pick one), tabular figures, and log axes labelled "log scale".
  - For matrix and heatmap values, use a dark-midpoint diverging map that runs from cool through the background to warm, so zero blends into the ground. From memory rather than a page opened here: Crameri's *berlin* and *vanimo* are of this type.

### 15. GIF constraints (palette, banding, size)
- **Why it matters:** a banded gradient or crawling dither noise reads as a rendering bug and pulls the eye away from the point.
- **Facts:**
  - A GIF frame holds 256 colours. Each hue on dark needs its own anti-alias ramp of about 8 to 12 steps, so 6 to 8 flat tokens fit comfortably.
  - Glows, radial gradients and opacity fades each add dozens of shades and then band or dither.
  - ffmpeg: `stats_mode=diff` favours moving pixels. `dither=none` is the smallest file, and error diffusion compresses worst because the noise crawls between frames. `diff_mode=rectangle` limits it to the changed region.
  - gifski reaches thousands of colours per frame through temporal dithering, at the cost of size.
- **Options:**
  - **A.** Flat colour only, `paletteuse=dither=none`.
  - **B.** `bayer_scale=3` (ordered dithering, stable between frames).
  - **C.** gifski at quality 80.
- **Constraints:**
  - Keep each GIF under 2.5 MB. One Substack author reports uploads failing above about that. This is unverified, and stricter than the series brief's 5 MB.
  - Keep 15 fps.
  - No gradients or glows.
  - Dark flat grounds compress well, since current light GIFs are 0.5 to 0.9 MB.

### 16. Colour-blind safety and contrast (a gate, not a choice)
- **Why it matters:** about 1 in 12 men has red-green CVD, and low contrast is invisible at phone size.
- **Constraints:**
  - Text needs at least 4.5:1, and 3:1 for large text: 18 pt, or 14 pt bold, which is about 24 px or about 18.5 px bold (WCAG 1.4.3). Data marks need at least 3:1 (1.4.11). Every token in table 3 passes except the deliberately faint rule.
  - Every pair of data hues needs ΔE ≥ 20 under deutan and protan simulation. Amber/sky (ΔE ≥ 93) and amber/mint (≥ 40) pass. **Plum/lilac/pink against sky fails** (2 to 31).
  - Redundant encoding: dashes, glyphs, position.
  - Okabe-Ito: avoid red text on dark backgrounds, and alternate warm and cool colours.

### 17. Number, label and notation conventions (added)
- **Why it matters:** "v₁" set in Text, "v_1" set in MathTex and "v1" in code are three things to a skimmer.
- **Options:**
  - **A.** All symbols in MathTex, words in Text.
  - **B.** Everything through one TeX template (`mathastext`), so letters match exactly.
  - **C.** Code identifiers in a monospace (IBM Plex Mono or JetBrains Mono, `fonts-jetbrains-mono`) with a surface-coloured chip behind them.
- **Constraint:** match the article's notation exactly.

### 18. Series signature (added)
- **Why it matters:** recognisability when a GIF is shared out of context.
- **Options:**
  - **A.** No mark: the palette is the signature.
  - **B.** A small plum glyph or series name, muted at about 4.6:1, bottom-right inside the safe area.
  - **C.** A plum 4 px rule along the card's top edge.
- **Constraint:** it must never compete with the focus, so use muted or accent at 60 % or less of the frame's visual weight.

### 19. First and last frame (poster and loop seam) (added)
- **Why it matters:** Substack shows frame 1 before play. The last frame is what a skimmer remembers.
- **Options:**
  - **A.** Frame 1 shows the title and the empty axes.
  - **B.** Frame 1 equals the final summary (spoiler-first, then the build).
  - **C.** A 0.3 s cross-fade from the last frame back to the first.
- **Constraint:** both frames must make sense as stills.

---

## Top A/B renders, in order

1. Plum placement (2A vs 2B)
2. Full palette (3A vs 3B vs 3C)
3. Text font (4A vs 4B vs 4C)
4. Math font (5A vs 5C)
5. Emphasis (6A vs 6B)
6. Framing (8A vs 8B vs 8C)
7. Type scale (7A vs 7B)
8. Stroke set (10A vs 10B)
9. Motion (9A vs 9B)
10. Aspect ratio (12A vs 12B)

Treat grammar (1) as a decision for the author, not a render.

## Sources opened

- https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html
- https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html
- https://jfly.uni-koeln.de/color/ (Okabe and Ito, Color Universal Design)
- https://www.datawrapper.de/blog/colors-for-data-vis-style-guides/
- https://docs.manim.community/en/stable/reference/manim.utils.tex_templates.TexFontTemplates.html
- https://docs.manim.community/en/stable/reference/manim.utils.rate_functions.html
- https://github.com/3b1b/manim/blob/master/manimlib/default_config.yml (3Blue1Brown's colours: background `#333333`, blue `#58C4DD`, stroke 4)
- https://github.com/3b1b/manim/blob/master/manimlib/constants.py
- https://www.3blue1brown.com/faq
- https://ciechanow.ski/
- https://distill.pub/guide/
- https://blog.pkh.me/p/21-high-quality-gif-with-ffmpeg.html
- https://gif.ski/
- https://mattloves.substack.com/p/how-i-convert-video-files-into-substack (the 2.5 MB report)
- https://easings.net/
- https://www.fabiocrameri.ch/colourmaps/ (the page did not list *berlin* or *vanimo*; that claim is from memory)
- Opened but gave no content: personal.sron.nl/~pault (DNS failure), m2.material.io dark theme (empty), Substack help centre (403), fonts.google.com specimen (empty)
- Local checks: `apt-cache policy` for the font packages; the contrast and CVD numbers were computed in Python.
