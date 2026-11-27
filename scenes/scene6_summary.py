from manim import *
from scenes.common import *

class Summary(Scene):
    def construct(self):
        h=title("Three steps. One exact solution.")
        self.play(FadeIn(h)); self.wait(2)
        lines=VGroup(Text("1  Convert equations into an augmented matrix",font_size=27,color=WHITE),Text("2  Use elementary row operations to reach echelon form",font_size=27,color=WHITE),Text("3  Back substitute, then verify",font_size=27,color=WHITE)).arrange(DOWN,aligned_edge=LEFT,buff=.38)
        self.play(FadeIn(lines,shift=UP*.15),run_time=2); self.wait(5)
        ans=MathTex(r"(x,y,z)=(1,2,3)",font_size=48,color=GREEN).next_to(lines,DOWN,buff=.45)
        self.play(Write(ans),run_time=2); self.wait(4)
        self.play(FadeOut(VGroup(h,lines,ans)),run_time=1)
        credits=VGroup(Text("GAUSSIAN ELIMINATION",font_size=34,color=CYAN,weight=BOLD),Text("M3 Internal Assessment",font_size=23,color=WHITE),Text("Student Name: [ADD NAME]",font_size=19,color=MUTED),Text("Student ID: [ADD ID]",font_size=19,color=MUTED),Text("References: Lay, Linear Algebra and Its Applications; course notes.",font_size=16,color=MUTED),Text("AI disclosure: AI tools assisted with drafting and animation code; verify and adapt before submission.",font_size=15,color=MUTED)).arrange(DOWN,buff=.19)
        self.play(FadeIn(credits),run_time=2); self.wait(12)
        self.play(FadeOut(credits),run_time=1)
