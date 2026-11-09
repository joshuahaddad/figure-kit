"""One still holding every element a style must handle. All choices come from the JSON named by $STYLE.
Specimen: the still (with ANIMATE=1, the emphasis is played instead of drawn). Beat: a 3 s motion clip."""
import json, os, re
from manim import *

S = json.load(open(os.environ["STYLE"]))
C = S["colors"]
W = S["stroke"]          # data / structure / emphasis
R = S["radius"]          # corner radius, scene units
F = S["font"]            # "" = the image's default font
FS = S["sizes"]          # title / body / small / math (/ hero)
ANIMATE = bool(os.environ.get("ANIMATE"))

config.frame_rate = 15
# card: page-white corners around a rounded plate; mat: mat-coloured band around a rounded plate;
# border: thin mid-tone line at the frame edge; full: plain bleed
config.background_color = {"card": S["page"], "mat": S.get("mat_color", C["surface"])}.get(S["framing"], C["bg"])
if "tex_preamble" in S:  # minimal preamble, so only the font packages differ between variants
    config.tex_template = TexTemplate(preamble="\\usepackage{amsmath}\n" + S["tex_preamble"])

# PNG output writes a still wait() as one frame, which deletes holds (same patch as the repo's style.py)
_wait = Scene.wait
Scene.wait = lambda self, duration=1.0, stop_condition=None, frozen_frame=None: _wait(self, duration, stop_condition, frozen_frame=False)

TIP = {"triangle": ArrowTriangleFilledTip, "stealth": StealthTip}[S.get("tip", "triangle")]
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def txt(s, size, color, **kw):
    return Text(s, font=F, font_size=size, color=color, **kw)


def label(s, size, color):
    """Words in the text font; $...$ in maths when S["symbols"] == "math", else Unicode in the text font."""
    if S.get("symbols") != "math":
        s = re.sub(r"\$([^$]*)\$", lambda m: re.sub(r"_(\d)", lambda d: d[1].translate(SUB), m[1]).replace(r"\cdot", "·"), s)
        return txt(s, size, color)
    parts = [p for p in re.split(r"(\$[^$]*\$)", s) if p.strip()]
    mobs = [MathTex(p.strip("$"), font_size=size * 1.35, color=color) if p.startswith("$") else txt(p.strip(), size, color)
            for p in parts]
    g = VGroup(*mobs).arrange(RIGHT, buff=0.3 * size / 48)  # about one word space
    base = next((m[0].get_bottom()[1] for m in mobs if isinstance(m, Text)), None)
    for m in mobs:  # sit maths on the text baseline: first glyph of each part (k, R, r, b have no descender)
        if base is not None and isinstance(m, MathTex):
            m.shift(UP * (base - m[0][0].get_bottom()[1]))
    return g


def arrow(a, b, color, w, tip_len):
    return Arrow(a, b, buff=0, color=color, stroke_width=w, tip_length=tip_len, tip_shape=TIP,
                 max_tip_length_to_length_ratio=0.3)


def frame(scene):
    px = config.frame_width / config.pixel_width
    fw, fh = config.frame_width, config.frame_height
    if S["framing"] in ("card", "mat"):
        inset = S["card_inset_px"] * px
        scene.add(RoundedRectangle(width=fw - 2 * inset, height=fh - 2 * inset,
                                   corner_radius=S["card_radius_px"] * px, fill_color=C["bg"], fill_opacity=1, stroke_width=0))
    if S["framing"] == "border":
        b = S["border_px"] * px  # Cairo stroke width is 0.01 units per stroke_width unit
        scene.add(Rectangle(width=fw - b, height=fh - b, stroke_color=S["border_color"], stroke_width=b * 100))


def bar(w, h, color):
    if S.get("bars") == "tinted":  # research 11B: 0.3 fill + same-hue outline
        return Rectangle(width=w, height=h, fill_color=color, fill_opacity=0.3, stroke_color=color, stroke_width=W[1])
    return Rectangle(width=w, height=h, fill_color=color, fill_opacity=1, stroke_width=0)


class Specimen(Scene):
    def construct(self):
        frame(self)
        m = S["margin"]
        if "hero" in FS:  # the one number a GIF exists to show
            self.add(txt("0.71", FS["hero"], C["secondary"]).to_corner(UR, buff=m))

        # title + small muted label
        title = label("Reading $k_1$ back", FS["title"], C["ink"]).to_corner(UL, buff=m)
        small = txt("d = 128 · after 2 writes", FS["small"], C["muted"]).next_to(title, DOWN, buff=0.15, aligned_edge=LEFT)

        # display equation on a surface card
        eq = MathTex(r"S^\top", "k_1", "=", "v_1", "+", r"0.71\,v_2", font_size=FS["math"], color=C["ink"])
        eq[1].set_color(C["primary"]); eq[3].set_color(C["primary"]); eq[5].set_color(C["secondary"])
        eq.move_to([-1.2, 1.55, 0])
        card = RoundedRectangle(width=eq.width + 1.0, height=eq.height + 0.7, corner_radius=R,
                                fill_color=C["surface"], fill_opacity=1, stroke_color=C["rule"], stroke_width=W[1]).move_to(eq)
        focus = eq[5]
        box = SurroundingRectangle(focus, buff=0.1, corner_radius=R, color=C["accent"], stroke_width=W[2])

        # callout label with leader
        call = txt("crosstalk", FS["body"], C["secondary"]).move_to([4.3, 2.0, 0])
        lead = arrow(call.get_left() + LEFT * 0.1, box.get_right() + RIGHT * 0.1, C["muted"], W[1], 0.18)

        # two key arrows
        o = np.array([-5.6, -2.6, 0])
        k1 = arrow(o, o + RIGHT * 2.6, C["primary"], W[0], 0.25)
        k2 = arrow(o, o + 2.6 * np.array([0.71, 0.70, 0]), C["secondary"], W[0], 0.25)
        drop = DashedLine(k2.get_end(), [k2.get_end()[0], o[1], 0], color=C["muted"], stroke_width=W[1], dash_length=0.08)
        l1 = MathTex("k_1", font_size=FS["math"], color=C["primary"]).next_to(k1, RIGHT, buff=0.15)
        l2 = MathTex("k_2", font_size=FS["math"], color=C["secondary"]).next_to(k2.get_end(), UR, buff=0.08)
        dot = label(r"$k_1 \cdot k_2 = 0.71$", FS["body"], C["ink"]).next_to(k1, DOWN, buff=0.3).align_to(k1, LEFT)

        # stacked bars with axis, one target outline
        base, x0, bw, gap = -2.6, S.get("chart_x", -0.6), 0.6, 0.35
        parts = [(1.7, 0.4), (0.6, 1.2), (1.1, 0.5), (0.7, 0.9)]
        bars = VGroup()
        for i, (a, b) in enumerate(parts):
            lo = bar(bw, a, C["primary"]).move_to([x0 + i * (bw + gap), base + a / 2, 0])
            bars.add(lo, bar(bw, b, C["secondary"]).next_to(lo, UP, buff=0))
        axis = Line([x0 - 0.5, base, 0], [x0 + 3 * (bw + gap) + 0.5, base, 0], color=C["muted"], stroke_width=W[1])
        grid = DashedLine([x0 - 0.5, base + 1.0, 0], [x0 + 3 * (bw + gap) + 0.5, base + 1.0, 0], color=C["rule"], stroke_width=W[1])
        target = DashedVMobject(Rectangle(width=bw, height=1.7, stroke_color=C["target"], stroke_width=W[1] + 1).move_to([x0 + bw + gap, base + 0.85, 0]), num_dashes=24)
        tlab = txt("target", FS["small"], C["target"]).next_to(bars[3], UP, buff=0.15)  # bars[3] = top of bar 1
        cap = label("read with $k_1$", FS["body"], C["ink"]).next_to(axis, DOWN, buff=0.3)
        v1 = label("$v_1$", FS["body"], C["primary"]).next_to(bars[0], LEFT, buff=0.2).shift(DOWN * 0.3)

        # right column: muted context + error token for completeness
        note = VGroup(txt("orange = stored key", FS["small"], C["primary"]),
                      txt("blue = query", FS["small"], C["secondary"]),
                      txt("muted = context", FS["small"], C["muted"]),
                      txt("✗ wrong read", FS["small"], C["error"])).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        note.to_edge(RIGHT, buff=m).set_y(-1.6)

        rest = [title, small, k1, k2, l1, l2, drop, dot, grid, axis, bars, target, tlab, cap, v1, note,
                eq[0], eq[1], eq[2], eq[3], eq[4]]
        self.add(card, eq, lead, call, *rest)
        self.emphasis(S.get("emphasis", "box"), focus, box, rest)

    def emphasis(self, kind, focus, box, rest):
        """Research section 6: box / dim the rest / underline sweep / colour flash. Stills show the emphasised state."""
        if kind == "box":
            show = [Create(box, run_time=0.6)]
            end = lambda: self.add(box)
        elif kind == "dim":  # direct swap to the muted token, not opacity (keeps the GIF palette small)
            show = [AnimationGroup(*[r.animate.set_color(C["muted"]) for r in rest], run_time=0.6)]
            end = lambda: [r.set_color(C["muted"]) for r in rest]
        elif kind == "underline":
            line = Line(focus.get_corner(DL), focus.get_corner(DR), color=C["accent"], stroke_width=W[2]).shift(DOWN * 0.15)
            show = [Create(line, run_time=0.5)]
            end = lambda: self.add(line)
        else:  # flash: 2 hue flips to the accent and back, 2.5 flips/s (WCAG 2.3.1 allows 3)
            c0 = focus.get_color()
            show = [focus.animate(run_time=0.4).set_color(C["accent"]), focus.animate(run_time=0.4).set_color(c0)] * 2
            end = lambda: focus.set_color(C["accent"])  # the still shows the peak of the flash
        if not ANIMATE:
            return end()
        self.wait(0.8)
        for a in show:
            self.play(a)
        self.wait(1.4)


class Beat(Scene):
    """One 3 s beat: a bar grows, then its value label writes on. Timing and easing from S["motion"]."""
    def construct(self):
        frame(self)
        M = S["motion"]
        ease = getattr(rate_functions, M["ease"])
        base = -2.2
        axis = Line([-3.5, base, 0], [3.5, base, 0], color=C["muted"], stroke_width=W[1])
        title = label("Reading $k_1$ back", FS["title"], C["ink"]).to_corner(UL, buff=S["margin"])
        old = bar(1.2, 1.4, C["muted"]).move_to([-1.0, base + 0.7, 0])
        new = bar(1.2, 3.2, C["primary"]).move_to([1.0, base + 1.6, 0])
        val = label("$v_1$ read back", FS["body"], C["primary"]).next_to(new, UP, buff=0.2)
        self.add(title, axis, old)
        self.wait(M["lead"])
        self.play(GrowFromEdge(new, DOWN), run_time=M["grow"], rate_func=ease)
        self.play(Write(val), run_time=M["write"], rate_func=ease)
        self.wait(M["hold"])
