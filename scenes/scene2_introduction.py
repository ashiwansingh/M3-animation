from manim import *
from scenes.common import *

class Introduction(Scene):
    def construct(self):
        h = title("From equations to a matrix")
        self.play(FadeIn(h)); self.wait(2)
        eq = VGroup(MathTex(r"x+y+z=6"), MathTex(r"2x+y+3z=13"), MathTex(r"x+2y+z=8")).arrange(DOWN, buff=.22).scale(.76).to_edge(LEFT, buff=.65)
        cm = MathTex(r"\underbrace{\begin{bmatrix}1&1&1\\2&1&3\\1&2&1\end{bmatrix}}_{\text{coefficient matrix}}\quad\Big|\quad\underbrace{\begin{bmatrix}6\\13\\8\end{bmatrix}}_{\text{constants}}", font_size=38)
        cm.move_to(RIGHT*2.25)
        self.play(Write(eq), run_time=3); self.wait(2)
        self.play(TransformFromCopy(eq, cm), run_time=3); self.wait(3)
        self.play(FadeOut(VGroup(eq, cm)), run_time=1)
        aug = matrix([r"1&1&1&6",r"2&1&3&13",r"1&2&1&8"], .95)
        cap = Text("The augmented matrix stores coefficients and right-hand sides.", font_size=23, color=MUTED).to_edge(DOWN, buff=.8)
        self.play(FadeIn(aug), FadeIn(cap)); self.wait(4)
        self.play(FadeOut(VGroup(aug, cap)), run_time=1)
        op_title = Text("Three legal row operations", font_size=29, color=CYAN).to_edge(UP, buff=.5)
        rows = [r"R_1\leftrightarrow R_2", r"R_2\to 3R_2\quad (3\ne0)", r"R_3\to R_3-2R_1"]
        labels = ["Swap two rows", "Multiply a row by a nonzero constant", "Add a multiple of one row to another"]
        cards = VGroup()
        for a,b in zip(rows, labels):
            card = VGroup(MathTex(a, color=YELLOW, font_size=34), Text(b, color=WHITE, font_size=21)).arrange(DOWN, buff=.16)
            cards.add(card)
        cards.arrange(DOWN, buff=.42).move_to(DOWN*.1)
        self.play(FadeIn(op_title)); self.wait(1)
        for card in cards:
            self.play(FadeIn(card, shift=UP*.12), run_time=1.4); self.wait(2)
        self.wait(5)
        self.play(FadeOut(VGroup(op_title, cards)), run_time=1)
