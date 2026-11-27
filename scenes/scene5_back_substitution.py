from manim import *
from scenes.common import *

class BackSubstitution(Scene):
    def construct(self):
        h=title("Back substitution: work from the bottom up")
        self.play(FadeIn(h)); self.wait(2)
        steps=VGroup(MathTex(r"z=3",color=CYAN),MathTex(r"-y+z=1\quad\Rightarrow\quad-y+3=1\quad\Rightarrow\quad y=2",color=WHITE),MathTex(r"x+y+z=6\quad\Rightarrow\quad x+2+3=6\quad\Rightarrow\quad x=1",color=WHITE)).arrange(DOWN,buff=.4).scale(.75)
        self.play(Write(steps[0]),run_time=2); self.wait(2)
        self.play(Write(steps[1]),run_time=3); self.wait(2)
        self.play(Write(steps[2]),run_time=3); self.wait(3)
        ans=MathTex(r"(x,y,z)=(1,2,3)",color=GREEN,font_size=48).next_to(steps,DOWN,buff=.5)
        self.play(TransformFromCopy(steps,ans),run_time=2); self.wait(4)
        self.play(FadeOut(VGroup(steps,ans)),run_time=1)
        verify=VGroup(MathTex(r"1+2+3=6\quad\checkmark",color=GREEN),MathTex(r"2(1)+2+3(3)=13\quad\checkmark",color=GREEN),MathTex(r"1+2(2)+3=8\quad\checkmark",color=GREEN)).arrange(DOWN,buff=.35).scale(.88)
        head=Text("Check in the original system",font_size=29,color=CYAN).next_to(verify,UP,buff=.35)
        self.play(FadeIn(head)); self.play(Write(verify),run_time=4); self.wait(6)
        self.play(FadeOut(VGroup(head,verify)),run_time=1)
