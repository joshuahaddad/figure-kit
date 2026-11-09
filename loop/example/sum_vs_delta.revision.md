# sum_vs_delta: revision list

I checked the build: the contact sheet is designer_sum_vs_delta.png, and I also read the student's frames.

The student's "3.04 → 1.88" is a frame caught mid-change. The readout was still counting down while the counter already said "after 1 write". The value really is 1.52, and the scene computes it correctly. The trouble is that the two numbers change at different moments, so a still frame shows a wrong pair. The same thing explains 0.51 next to "after 3 writes". Fix 3 handles it.

## Changes

1. **Left panel: plot the error, on a log axis.** Right now the y axis shows the size of the read compared with the size of v₂. The student's main point is right: v₁ and v₂ are almost the same size (4.03 against 4.30), so the orange line just sits on 1 and shows nothing.
   - Plot `err = ‖v₂ − Sᵀk‖` for both methods instead. It is the same number as the readout under the bars.
   - Plain sum: `‖v₂ − (V1 + n·V2)‖`. Values for n = 0, 1, 2, 3, …, 10: 3.04, 4.03, 7.76, 11.88, …, 41.8.
   - Delta rule: 3.04, then half of the previous value each write, ending at 0.003 at n = 10.
   - Use `Axes(y_range=[-3, 2, 1], y_axis_config={"scaling": LogBase()})`, with tick labels 0.01, 0.1, 1, 10 and 100.
   - y label: `MathTex(r"\|v - S^\top k\|\ \text{(log scale)}", font_size=28)`.
   - Both lines start from the same dot at 3.04 and then split: blue goes up, orange falls in a straight line. On a log scale, halving each write looks like a straight line going down.
   - Remove the green dashed v₂ line and its label from this panel. The target here is an error of 0, which a log axis can't show.
   - Change the end labels to the computed values, `"41.8"` in blue and `"0.003"` in orange, both from NumPy.
   - Keep the blue `v_1 + n\,v_2` label, and move it so it sits above the blue curve.
   - Add asserts that the delta error halves each write and that `err_sum[n] == ‖V1 + (n−1)·V2‖`.

2. **Introduce v₁ in the first frame by reusing the counter.**
   - At n = 0, the counter reads `MathTex(r"k \text{ holds } v_1.\ \text{Write } k \to v_2")` instead of "after 0 writes".
   - From write 1 on, it reads "after n writes", as it does now.
   - No new element is needed.

3. **Change every number in one step, so any still frame is correct.** In each write, these all change together in a single `self.play(...)`:
   - the counter;
   - the bar heights;
   - the gaps;
   - the new dot or dots;
   - the readout. Set it straight to the computed value with `DecimalNumber.set_value` inside the same animation or an `UpdateFromFunc`. Do not count it down separately, and do not let it run on into the hold.

   Afterwards, check a few held frames: write 1 must show 1.52 and write 3 must show 0.38.

4. **Explain the pale blocks in the legend.**
   - Add a third legend entry: a pale orange square with `MathTex(r"v - S^\top k")`.
   - Keep the coder's current drawing (the white veil when a bar overshoots its target). The legend entry is enough to explain it.

5. **Stop the "sliding" at about frame 50.** The gap rectangles get `Indicate`, which scales them, and at phone size that looks like a glitch.
   - Replace it with a colour pulse that doesn't scale: set `fill_opacity` to 0.7 and back to 0.3 over 0.8 s, played alongside the box on `(v - S^\top k)`.

6. **Give the gradient line time to be read.**
   - Start it right after write 10: `Write` it over 0.8 s, at font 34.
   - Then hold the complete final frame for 3 s.
   - The line must be fully written before the hold starts. In the current build, frame 125 shows it half-typed.

7. **Make the small text readable at phone size.** Set the tick labels, the legend entries and the end labels to at least 28. They are about 20 now.

## Not changing

- **Running both methods side by side from the start: no.** The brief asks for one idea at a time. With fix 1, both lines leave the same dot, so the pause reads as "now watch the orange one".
- **Labelling the four bars as the entries of a vector: no.** It adds a label, and the legend already calls them `Sᵀk`.
- **Adding a contrast with β = 1: no.** That is the article's job, and one β keeps the GIF focused.

## For the author

- The caption currently in the draft has left and right the wrong way round: the plain sum is the left panel now. Replace it with: *k already holds v₁. Write v₂ to it ten times (β = 0.5): the plain sum's read drifts to v₁ + n·v₂, while the delta rule halves its error every write and lands on v₂.*
- The gradient line in the GIF ties back to the paragraph two above it. Consider moving the GIF to just after the gradient-descent paragraph, before the β paragraph.
