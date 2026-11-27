from manim import *
from scenes.common import *

class WorkedExample(Scene):
    def construct(self):
        h=title("Worked example: eliminate, one row at a time")
        self.play(FadeIn(h)); self.wait(2)
        a=matrix([r"1&1&1&6",r"2&1&3&13",r"1&2&1&8"],1.0).move_to(UP*.3)
        self.play(FadeIn(a)); self.wait(6)
        op1=MathTex(r"R_2\to R_2-2R_1",color=YELLOW,font_size=32).to_edge(LEFT,buff=.55).shift(DOWN*1.6)
        calc1=VGroup(MathTex(r"(2-2,\ 1-2,\ 3-2\mid13-12)",font_size=25),MathTex(r"=(0,-1,1\mid1)",font_size=25,color=CYAN)).arrange(DOWN,aligned_edge=LEFT,buff=.16).next_to(op1,RIGHT,buff=.35)
        self.play(Write(op1),Write(calc1),run_time=2); self.wait(3)
        b=matrix([r"1&1&1&6",r"0&-1&1&1",r"1&2&1&8"],1.0).move_to(a)
        self.play(Transform(a,b),run_time=2); self.wait(8)
        op2=MathTex(r"R_3\to R_3-R_1",color=YELLOW,font_size=32).move_to(op1)
        calc2=VGroup(MathTex(r"(1-1,\ 2-1,\ 1-1\mid8-6)",font_size=25),MathTex(r"=(0,1,0\mid2)",font_size=25,color=CYAN)).arrange(DOWN,aligned_edge=LEFT,buff=.16).move_to(calc1)
        self.play(Transform(op1,op2),Transform(calc1,calc2),run_time=1.5); self.wait(8)
        c=matrix([r"1&1&1&6",r"0&-1&1&1",r"0&1&0&2"],1.0).move_to(a)
        self.play(Transform(a,c),run_time=2); self.wait(10)
        self.play(FadeOut(VGroup(op1,calc1)),run_time=.8)
        op3=MathTex(r"R_3\to R_3+R_2",color=YELLOW,font_size=34).next_to(a,DOWN,buff=.4)
        calc3=VGroup(MathTex(r"(0+0,\ 1-1,\ 0+1\mid2+1)",font_size=27),MathTex(r"=(0,0,1\mid3)",font_size=27,color=CYAN)).arrange(DOWN,buff=.2).next_to(op3,DOWN,buff=.2)
        self.play(Write(op3),run_time=1); self.wait(1.5); self.play(Write(calc3),run_time=2); self.wait(10)
        d=matrix([r"1&1&1&6",r"0&-1&1&1",r"0&0&1&3"],1.0).move_to(a)
        self.play(Transform(a,d),run_time=2); self.wait(10)
        self.play(FadeOut(VGroup(op3,calc3)),run_time=1)
        correct=Text("No sign change is needed: the last row is  z = 3.",font_size=27,color=GREEN).next_to(a,DOWN,buff=.45)
        self.play(FadeIn(correct)); self.wait(33)
        self.play(FadeOut(VGroup(a,correct)),run_time=1)
