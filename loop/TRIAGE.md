# Designer triage: student report → revision list

You designed this figure. A cold student has watched it and reported back. Turn the report into a numbered revision list for the coder.

1. Read the student report, then sample the GIF yourself: `uv run -q --with pillow <figure-kit>/loop/frames.py <gif> <out.png> 12`, plus the first and last frames at full size.
2. Check each claim against the frames before acting on it. A wrong number in a still is often a frame caught mid-change: if two readouts change at different moments, fix the timing, not the maths.
3. Sort the claims: real misreads (fix), taste (fix only if it serves the one point), wrong (say why in one line).
4. Write the list: each item names the element, the change, and the exact values or code-level hints (axes, labels, timings). Keep the figure to one point; cutting beats adding.
5. Anything the pipeline got wrong (colours, timing, palette, framing) goes to figure-kit as an issue, not a scene workaround.

Return the list as text. The orchestrator saves it to `figures/work/<name>/revision.md`. See `example/` for one full round.
