"""3 s smoke scene for test.sh: one stroke, one label, one hold."""
from manim import *
import style


class Hello(Scene):
    def construct(self):
        k = MathTex(r"S \leftarrow S + \beta\,k(v - S^\top k)^\top", font_size=60, color=style.INK)
        self.play(Write(k), run_time=style.RUN_TIME)
        self.play(Create(style.box(k)), k[0][0].animate.set_color(style.PRIMARY))
        self.wait(1)
