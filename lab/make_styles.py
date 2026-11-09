"""Write one JSON per variant and check contrast of every role against its background."""
import json, os

ROLES = "bg surface rule muted ink primary secondary accent target error".split()
PAL = {
    "aubergine": "#1E1424 #2A1D33 #3B2A44 #8C7C96 #EDE6F0 #F2A541 #6CB8F0 #C79BF2 #5CCB9A #F2795A",
    "ink":       "#16141C #211E29 #2E2A38 #8A8696 #ECEAF0 #E69F00 #56B4E9 #CC79A7 #5CCB9A #F2795A",
    "midplum":   "#33233B #3D2C46 #4A3654 #9A8CA3 #F5EEF7 #FFB454 #7CC4FF #FF8AC8 #5CCB9A #F2795A",
    # current style.py; accent = its blue box, surface/rule/error invented as light equivalents
    "keep":      "#FFFFFF #F4F4F6 #DDDDDD #9A9A9A #222222 #E0A030 #4678E6 #4678E6 #3A9A5B #C0392B",
}
BASE = dict(font="", stroke=[6, 3, 8], radius=0.12, margin=0.5, framing="full", page="#FFFFFF",
            card_inset_px=12, card_radius_px=24, sizes=dict(title=44, body=32, small=26, math=48))
# id -> overrides of BASE; "pal" picks the palette. Files land in styles/<round>/<id>.json.
SANS = r"\usepackage[sfdefault]{plex-sans}"
R2 = dict(pal="ink", font="IBM Plex Sans", tex_preamble="", border_color="#6E6878", border_px=2)  # 1B picked in round 1
R3 = dict(R2, tex_preamble=r"\usepackage[euler-digits]{eulervm}", sizes=dict(small=30, body=38, title=48, math=57),
          chart_x=-1.0, symbols="math", framing="mat", mat_color="#1B1922", card_inset_px=6, card_radius_px=14)
VARIANTS = {
    "round1/1A": dict(pal="aubergine"), "round1/1B": dict(pal="ink"), "round1/1C": dict(pal="midplum"),
    "round1/1D": dict(pal="keep"), "round1/2B": dict(pal="aubergine", framing="card"),  # 2A = 1A render, 2C = 1C render
    "round2/1A": dict(R2), "round2/1B": dict(R2, framing="border"), "round2/1C": dict(R2, framing="mat"),
    "round2/2A": dict(R2), "round2/2B": dict(R2, font="Inter"), "round2/2C": dict(R2, font="Atkinson Hyperlegible"),
    "round2/3A": dict(R2), "round2/3B": dict(R2, tex_preamble=SANS + r"\usepackage{newtxsf}"),
    "round2/3C": dict(R2, tex_preamble=SANS + r"\usepackage[italic]{mathastext}"),
    "round2/3D": dict(R2, tex_preamble=r"\usepackage[euler-digits]{eulervm}"),
    # research 7A / 7B / 7C. MathTex reads ~1.5x smaller than Text at equal font_size (round 1: body 32 ~ math 48), so math = 1.5 x body
    "round2/4A": dict(R2, sizes=dict(small=30, body=38, title=48, math=57)),
    "round2/4B": dict(R2, sizes=dict(small=32, body=32, title=44, math=48, hero=64)),
    "round2/4C": dict(R2, sizes=dict(small=28, body=36, title=48, math=54)),
    # Round 3 defaults: 1B palette, Euler maths, 4A scale with more legend room (chart moved left),
    # symbols set in maths, and the middle frame of Q1 below.
    **{f"round3/{k}": dict(R3, **v) for k, v in {
        "1A": dict(card_inset_px=4, card_radius_px=10), "1B": {}, "1C": dict(card_inset_px=8, card_radius_px=18),
        "2A": {}, "2B": dict(font="CMU Concrete"), "2C": dict(font="TeX Gyre Pagella"), "2D": dict(font="CMU Serif"),
        "3A": {}, "3B": dict(stroke=[8, 4, 10]), "3C": dict(stroke=[5, 2, 6], bars="tinted", tip="stealth"),
        "4A": dict(emphasis="box"), "4B": dict(emphasis="dim"), "4C": dict(emphasis="underline"), "4D": dict(emphasis="flash"),
        "5A": dict(motion=dict(ease="smooth", lead=0.3, grow=1.0, write=1.0, hold=1.5)),
        "5B": dict(motion=dict(ease="ease_out_cubic", lead=0.3, grow=0.5, write=0.5, hold=1.75)),
    }.items()},
}


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


assert abs(ratio("#FFFFFF", "#000000") - 21) < 1e-6
for name, hexes in PAL.items():
    c = dict(zip(ROLES, hexes.split()))
    r = {k: round(ratio(v, c["bg"]), 1) for k, v in c.items() if k not in ("bg", "surface", "rule")}
    bad = [k for k, v in r.items() if v < 4.5]
    print(f"{name:10s}", r, "FAIL<4.5:" if bad else "", *bad)
    if name != "keep":
        assert not bad, name  # every text role on the dark sets must pass 4.5:1
for vid, o in VARIANTS.items():
    o = dict(o); pal = o.pop("pal")
    os.makedirs(os.path.dirname(f"styles/{vid}"), exist_ok=True)
    json.dump({**BASE, **o, "colors": dict(zip(ROLES, PAL[pal].split()))}, open(f"styles/{vid}.json", "w"), indent=1)
print("on white page:", {p: round(ratio(PAL[p].split()[0], "#FFFFFF"), 1) for p in PAL})
