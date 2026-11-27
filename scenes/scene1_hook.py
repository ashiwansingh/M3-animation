from manim import *
from scenes.common import *

class Hook(Scene):
    def construct(self):
        title_card = Text("GAUSSIAN ELIMINATION", font_size=47, weight=BOLD, color=CYAN)
        subtitle = Text("Solve a 3 × 3 system, step by step", font_size=29, color=WHITE)
        badge = Text("M3  |  LINEAR ALGEBRA & CALCULUS", font_size=17, color=MUTED)
        VGroup(title_card, subtitle, badge).arrange(DOWN, buff=0.28)
        self.play(FadeIn(title_card, shift=UP*0.2), run_time=2)
        self.play(Write(subtitle), FadeIn(badge), run_time=2)
        self.wait(3)
        self.play(FadeOut(VGroup(title_card, subtitle, badge)), run_time=1)
        q = Text("How can we solve three equations with three unknowns\nwithout guessing?", font_size=34, color=YELLOW, line_spacing=0.7)
        self.play(Write(q), run_time=2.5); self.wait(3)
        eqs = VGroup(*[MathTex(s, font_size=42, color=WHITE) for s in [r"x+y+z=6", r"2x+y+3z=13", r"x+2y+z=8"]]).arrange(DOWN, buff=0.35)
        eqs.move_to(ORIGIN)
        self.play(FadeOut(q), run_time=.5)
        for eq in eqs:
            self.play(Write(eq), run_time=1.8); self.wait(1.5)
        self.wait(3)
        m = matrix([r"1&1&1&6", r"2&1&3&13", r"1&2&1&8"])
        m.move_to(ORIGIN)
        arrow = MathTex(r"\Downarrow", color=CYAN, font_size=50).next_to(eqs, DOWN, buff=.25)
        self.play(FadeIn(arrow), Transform(eqs, m), run_time=3)
        self.wait(5)
        self.play(FadeOut(VGroup(eqs, arrow)), run_time=1)
