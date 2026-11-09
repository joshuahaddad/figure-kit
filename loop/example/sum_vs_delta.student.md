# Student report: sum_vs_delta.gif

Frames I looked at: contact sheet (12 frames), plus full-size frames 0 (poster), 50, 56, 120 and 137 (held last frame). The GIF is 138 frames and about 18 s per loop, with a 3 s hold at the end.

## 1. What I think happens
- Two panels. On the left, a line chart of "‖Sᵀk‖/‖v₂‖ vs writes", with a green dotted line at 1 labelled v₂ and a "v₁ + n v₂" label floating above it. On the right, four bars titled "after 0 writes", with a legend that says solid orange = Sᵀk and dashed green = v₂, and "‖v − Sᵀk‖ = 3.04" underneath.
- The plain-sum formula gets a box around it, and a blue line climbs for 3 writes while the delta side fades out.
- The plain sum fades, and the `(v − Sᵀk)` part of the delta formula gets a box. Some pale orange blocks slide around the bars (frame 50), and then the solid bars start moving toward the green dashed outlines. The counter goes to 1, then 3, and the error drops: 3.04 → 1.88 → 0.51 → 0.38.
- Both sides then run together. Blue climbs in a straight line to 10.7. An orange line hugs the green v₂ line and ends at "1.0". The bars fill their dashed outlines exactly, and the error reads 0.00.
- At the end a second line types on under the delta formula: "= S − β∇_S L, L = ½‖Sᵀk − v‖²". Then it holds.

## 2. One sentence for a colleague
"Write a new value to the same key again and again: the plain sum's readback keeps growing, while the delta rule's readback lands on the new value and stays there." Yes, I can say it in one sentence, but only once I've seen the last frame.

## 3. Where I got confused
- **Poster frame, right panel:** the pale tall bars aren't in the legend. Is that v₁, the old stored value? Bar 1 is pale up to about 9 while its green dashed outline only reaches about 3, so I couldn't tell what "pale" means. The legend only explains solid and dashed.
- **v₁ is never introduced** in this paragraph. The caption mentions it, but nothing says "the key already holds v₁, and now we write v₂." I had to infer the setup.
- **The orange line on the left is invisible as a story.** It starts at 1 and stays at 1, mostly hidden under the green dotted v₂ line. The y-axis is a norm ratio, so the delta rule's convergence from v₁ to v₂ can't show on the left at all, because v₁ apparently has the same norm as v₂. The "settling" only happens in the bars, and the left panel just says "flat".
- **Frame ~50:** the offset pale blocks sliding next to the bars look like a rendering glitch at phone size. I guess it's "here's the difference being added", but it goes by in a few frames and isn't labelled.
- **Pacing and the counter:** the plain sum draws 3 points and then freezes greyed out while the delta side does its writes. Later both jump ahead. The "after 3 writes" counter sits there while the error changes from 0.51 to 0.38 (frames 75 → 87), so the number and the counter don't line up.
- **The four bars:** nothing says these are the 4 components of a vector. I worked it out, but a casual reader might read them as four keys.
- **The gradient line types on during the last ~1 s** (frame 120 is half-written: "L −"), and it's small. On a phone I'd miss it unless I waited for the hold.
- Axis tick labels, the legend and "v₂" at the end of the dotted line are small at phone width.

## 4. Contradictions
- **The caption in the draft file contradicts the GIF.** The draft's caption says "Left: the delta rule's read closes in on the new value. Right: the plain sum's read keeps growing". In the GIF the plain sum is on the left (blue line) and the delta rule is on the right (bars). The caption I was given ("Writing a new value to the same key ten times…") doesn't have this problem. Make sure that's the one that ends up in the draft.
- **"Writes half the remaining error each time" (given caption):** the on-screen errors are 3.04 → 1.88 after 1 write, which isn't half (half would be 1.52). The later values (0.51, then 0.38 at "after 3") roughly match halving, but a reader who checks the first step will doubt it.
- The paragraph right above the GIF is about β as a write strength. The GIF fixes β = 0.5 but never shows "β" on screen except inside the formula, and never contrasts it with β = 1. That's fine, but the paragraph doesn't set this GIF up directly. The gradient line at the end belongs to the paragraph before that one.

## 5. What I'd cut, and what's missing
- Cut: the sliding pale blocks at frame ~50, and the greyed-out pause where the plain sum freezes partway. Either run both sides in lockstep or do one side fully, then the other.
- Cut or slow down: the gradient line typing on at the very end. Either give it time or leave it to the text.
- Missing: a legend entry for the pale bars (v₁ / the old value), and a one-word setup like "key holds v₁, now write v₂ ×10".
- Missing: something on the left that shows the delta read moving from v₁ to v₂. For example, plot the distance to v₂ instead of the norm ratio, so the orange line visibly drops. As it stands, the left panel only tells the plain-sum half of the story.

## 6. Score
**3 / 5.** The final frame works at a glance: blue runs away to 10.7, orange sits at 1.0, and the bars match their outlines. Getting there is noisy, though. The pale bars aren't explained, v₁ arrives unannounced, the motion around frame 50 looks glitchy, and the pacing is uneven.
