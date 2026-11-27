from manim import *
from scenes.common import *

class VisualIntuition(Scene):
    def construct(self):
        h=title("The idea: create zeros below each pivot")
        self.play(FadeIn(h)); self.wait(2)
        a=matrix([r"1&1&1&6",r"2&1&3&13",r"1&2&1&8"], 1.0).move_to(UP*.15)
        self.play(FadeIn(a)); self.wait(2)
        p1=SurroundingRectangle(a[0][0], color=CYAN, buff=.06) if False else Circle(radius=.22,color=CYAN,stroke_width=4).move_to(a.get_center()+LEFT*1.02+UP*.65)
        note=Text("pivot",font_size=20,color=CYAN).next_to(p1,UP,buff=.05)
        self.play(Create(p1),FadeIn(note)); self.wait(2)
        op=MathTex(r"R_2\to R_2-2R_1",color=YELLOW,font_size=34).next_to(a,DOWN,buff=.4)
        self.play(Write(op)); self.wait(2)
        zeroes=VGroup(MathTex("0",color=GREEN),MathTex("0",color=GREEN)).arrange(DOWN,buff=.25).move_to(LEFT*1.03+DOWN*.05)
        self.play(FadeOut(p1),FadeOut(note),FadeIn(zeroes),run_time=1.5); self.wait(2)
        final=matrix([r"1&1&1&6",r"0&-1&1&1",r"0&1&0&2"],1.0).move_to(a)
        self.play(Transform(a,final),run_time=2); self.wait(2)
        op2=MathTex(r"R_3\to R_3-R_1",color=YELLOW,font_size=34).next_to(a,DOWN,buff=.4)
        self.play(Transform(op,op2),run_time=1); self.wait(2)
        self.play(FadeOut(VGroup(a,op,zeroes)),run_time=1)
        e=matrix([r"1&1&1&6",r"0&-1&1&1",r"0&0&1&3"],1.05)
        label=Text("Row echelon form",font_size=29,color=GREEN).next_to(e,UP,buff=.35)
        self.play(FadeIn(e),FadeIn(label),run_time=2); self.wait(5)
        desc=Text("Each pivot leads the next row; entries beneath it are zero.",font_size=23,color=MUTED).next_to(e,DOWN,buff=.35)
        self.play(FadeIn(desc)); self.wait(6)
        self.play(FadeOut(VGroup(e,label,desc)),run_time=1)
