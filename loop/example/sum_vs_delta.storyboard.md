STORYBOARD: `sum_vs_delta` (Manim CE 0.19, file `animations/sum_vs_delta.py`, one Scene `SumVsDelta`, `import style`)

**What the old figure shows.** `make_figures.py` `sum_vs_delta()` has two panels. On the left, the delta rule's read is drawn as orange bars, with v₂ as a black outline. On the right, a line chart shows ‖read‖/‖v₂‖ over writes for the plain sum (blue) and the delta rule (orange). It uses n = 10 and β = 0.5, with V1 = [3, 1, 2, 1.5] and V2 = [1, 3, 1.5, 2.5]. I kept the same two panels and numbers. What's new is the error term drawn as a shaded gap, a plain-sum-first story, and the gradient-descent line at the end.

---

### 1. The point
Write k → v₂ over and over: the plain sum reads back v₁ + n·v₂ and keeps growing, while the delta rule writes half the error each time and settles on v₂.

### 2. Numbers (compute in the scene with NumPy, nothing hard-coded)
```
V1 = [3.0, 1.0, 2.0, 1.5]; V2 = [1.0, 3.0, 1.5, 2.5]   # same as make_figures.py
k  = [1, 0, 0, 0]  (unit key, d = 4);  beta = 0.5;  n = 10
S_sum = S_delta = outer(k, V1)
repeat n times:
    S_sum   += outer(k, V2)
    S_delta += beta * outer(k, V2 - S_delta.T @ k)
    record read_sum = S_sum.T @ k, read_delta = S_delta.T @ k
size(r) = ||r|| / ||V2||        err = ||V2 - read_delta||
assert allclose(read_sum[i], V1 + i*V2); assert err[i+1] ≈ err[i]/2
```
Values to sanity-check against:
- plain size, n = 0…10: 0.94, 1.80, 2.76, 3.74, 4.73, 5.72, …, 10.71
- delta size: 0.94, 0.90, 0.94, 0.96, …, 1.00
- delta reads: n=1 (2, 2, 1.75, 2); n=2 (1.5, 2.5, 1.625, 2.25); n=3 (1.25, 2.75, 1.5625, 2.375)
- err: 3.04, 1.52, 0.76, 0.38, 0.19, 0.10, 0.05, 0.02, 0.01, 0.01, 0.00

### 3. Layout (frame 14.2 × 8, x ∈ [−7.1, 7.1], y ∈ [−4, 4])
**Top row (y = 3.3), the two update rules work as the legend:**
- Left, centred at x = −3.6, BLUE, font 34: `MathTex(r"\text{plain sum: }", r"S \leftarrow S + k\,v^\top")`
- Right, centred at x = +3.6, ORANGE, font 34: `MathTex(r"\text{delta rule: }S \leftarrow S + \beta\,k\,", r"(v - S^\top k)", r"^\top")`. Part [1] is the delta. If it is wider than 6.2, `scale_to_fit_width(6.2)`.

**Left panel, the size chart (both methods):**
- `Axes(x_range=[0,10,2], y_range=[0,12,4], x_length=5.6, y_length=4.4)`, centred at (−3.6, −0.3), INK axes, with tick numbers at font 24 or more.
- x label: `Text("writes", font_size=28)` below the x axis.
- y label: `MathTex(r"\|S^\top k\| \,/\, \|v_2\|", font_size=28)` above the top of the y axis, left-aligned.
- A GREEN dashed horizontal line at y = 1 across the axes, with `MathTex("v_2", color=GREEN, font_size=28)` just past its right end.
- Blue series: dots of radius 0.06 joined by lines (stroke 4). The orange series is drawn the same way and sits on top of the blue.
- Blue label `MathTex(r"v_1 + n\,v_2", color=BLUE, font_size=30)` at `axes.c2p(5.2, 8.5)`, which is above the line.
- End labels, which appear only in beat 3: `"10.7"` in BLUE next to the n=10 blue dot and `"1.0"` in ORANGE next to the n=10 orange dot, font 28. Both come from `f"{size:.1f}"`.

**Right panel, the delta rule's read as bars (centre x = 3.7):**
- Baseline: an INK line from x = 1.3 to 6.1 at y = −2.3.
- 4 bars of width 0.8 at x = 1.9, 3.1, 4.3, 5.5. Height = value × 1.1, so a value of 3 reaches y = 1.0. They are filled ORANGE at opacity 0.9.
- Target: a dashed GREEN outline rectangle per dim, height V2 × 1.1, with no fill.
- Gap (the error v − Sᵀk): for each dim, a rectangle between the bar top and the target top. It is ORANGE with fill_opacity 0.3 and no stroke. It works for both directions: dims 0 and 2 come down, dims 1 and 3 go up.
- Legend row at y = −2.85, font 28: a small orange square with `MathTex(r"S^\top k")`, then a small green dashed square with `MathTex("v_2")`.
- Error readout at (3.7, −3.5), ORANGE, font 32: `MathTex(r"\|v - S^\top k\| =")` followed by `DecimalNumber(err, num_decimal_places=2)`.
- Counter at (3.7, 1.75), INK, font 28: `Text("after")`, `Integer(n)`, `Text("writes")`.

**Gradient line (appears in beat 4)** at (3.6, 2.5), INK, font 30: `MathTex(r"= S - \beta\,\nabla_S L,\quad L = \tfrac12\|S^\top k - v\|^2")`.

### 4. First frame (t = 0; Substack's poster, so not blank)
Everything is drawn at n = 0, at full opacity:
- both equations;
- the left axes with one blue dot and one orange dot at (0, 0.94), plus the v₂ line and the `v_1 + n v_2` label;
- the right bars at V1, the green targets, and the shaded gaps at full size;
- the readout showing 3.04 and the counter showing "after 0 writes".

It reads as "a stored value, a target, and the gap between them". Hold it for 1.0 s.

### 5. Beats (about 17 s total)

| # | Time | What happens |
|---|---|---|
| 0 | 0–1.0 s | Hold the first frame. |
| 1 | 1.0–4.5 s | **Plain sum.** Dim the whole right panel, the delta equation and the orange series to opacity 0.25 (0.4 s). Put a BLUE `SurroundingRectangle` on the plain equation part [1] (0.3 s). Do 3 writes of 0.8 s each: each one adds the next blue dot and its segment (n = 1, 2, 3 → 1.80, 2.76, 3.74). On the 3rd write, `Indicate` the `v_1 + n v_2` label (colour BLUE). Fade out the blue box. |
| 2 | 4.5–9.5 s | **Delta rule.** Restore the right panel, the delta equation and the orange series to 1.0. Dim the plain equation and the blue series to 0.25 (0.4 s). Put an ORANGE `SurroundingRectangle` on delta equation part [1], `(v - S^\top k)`, and at the same time `Indicate` the four gap rects (0.8 s). This ties the term to the picture. **Write 1 (1.2 s):** the bars grow or shrink to read_delta[1], each gap shrinks to half, the readout ticks 3.04 → 1.52, the counter goes to 1, and an orange dot is added at n=1. **Writes 2 and 3 (0.7 s each, 0.2 s pause between):** the same moves, readout 0.76 then 0.38. Fade out the orange box. |
| 3 | 9.5–13.0 s | **Both together.** Restore everything to 1.0 (0.3 s). Do writes 4 to 10 at 0.45 s each. Each write moves both series on by one dot, the bars and gaps update, the readout ticks (0.19 … 0.00), and the counter increments. The blue line climbs to 10.7 while the orange one sits on the v₂ line. At the end, fade in the end labels "10.7" (blue) and "1.0" (orange) (0.4 s). |
| 4 | 13.0–14.5 s | **The gradient.** `Write` the gradient line under the delta equation (1.0 s). Then `Indicate` the β in the delta equation and the β in the gradient line, both ORANGE (0.5 s). |
| 5 | 14.5–17.0 s | **Hold the final frame** for 2.5 s. |

Rate functions: `smooth` for bar and gap moves, `linear` for the counter and DecimalNumber updates. Update the readout with `ChangeDecimalToValue`, run alongside the bar and gap Transforms. Do not dim the left-panel axes, the v₂ line or the tick labels in any beat; dim only the series.

### 6. Final held frame (works as a still)
- Both equations at full opacity, with no boxes, and the gradient line under the delta rule.
- Left panel: the blue line from 0.94 up to 10.7 with "10.7" at its end and `v_1 + n v_2` above it, and the orange line flat on the green v₂ line with "1.0".
- Right panel: orange bars filling the green outlines exactly (the gaps are effectively invisible), "after 10 writes", and `‖v − Sᵀk‖ = 0.00`.

### 7. Proposed caption
*Writing a new value to the same key ten times (β = 0.5): the plain sum reads back v₁ + n·v₂ and keeps growing, while the delta rule writes half the remaining error each time and settles on v₂.*

---
I didn't render any of this. Check that the delta equation fits at font 34, and that the "10.7" label at x ≈ −0.8 doesn't run into the right panel. Rounding makes the readout show 0.01 twice and then 0.00 at n = 10 (the true value is 0.003). That is honest, but switch to 3 decimals if it looks wrong.
