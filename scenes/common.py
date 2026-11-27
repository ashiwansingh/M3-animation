from manim import *

BG = "#08111F"
WHITE = "#F4F7FB"
CYAN = "#48D9E8"
YELLOW = "#FFD166"
GREEN = "#68E0A3"
MUTED = "#9FB0C4"
RED = "#FF7474"

def title(text):
    t = Text(text, font_size=36, weight=SEMIBOLD, color=WHITE)
    t.to_edge(UP, buff=0.42)
    return t

def matrix(rows, scale=0.82):
    # rows: list of strings; use a clean aligned array and an augmented divider.
    body = r"\begin{array}{ccc|c}" + r"\\".join(rows) + r"\end{array}"
    return MathTex(r"\left[" + body + r"\right]", font_size=42, color=WHITE).scale(scale)

def footer(text="M3 • LINEAR ALGEBRA & CALCULUS"):
    f = Text(text, font_size=13, color=MUTED)
    f.to_edge(DOWN, buff=0.18)
    return f
