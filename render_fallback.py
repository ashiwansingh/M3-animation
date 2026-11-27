"""Render a silent 1080p storyboard-based MP4 when Manim cannot be installed.

This companion renderer keeps the Manim source as the editable primary project.
It makes 30 readable math cards (10 seconds each) and encodes them with subtle
camera motion and fades. Requires Pillow and ffmpeg.
"""
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
FRAMES = OUT / "fallback_frames"
W, H = 1920, 1080
BG0 = (7, 15, 28)
BG1 = (12, 28, 47)
WHITE = (243, 247, 252)
MUTED = (164, 181, 202)
CYAN = (72, 217, 232)
YELLOW = (255, 209, 102)
GREEN = (104, 224, 163)
PANEL = (15, 31, 51)

FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)

def t(draw, xy, text, size, color=WHITE, bold=False, anchor="la"):
    draw.text(xy, text, font=font(size, bold), fill=color, anchor=anchor)

def wrap(text, f, max_width):
    d = ImageDraw.Draw(Image.new("RGB", (2, 2)))
    words = text.split()
    lines, line = [], ""
    for word in words:
        trial = (line + " " + word).strip()
        if d.textbbox((0, 0), trial, font=f)[2] <= max_width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines

def make_card(card, idx, total):
    im = Image.new("RGB", (W, H))
    bg_draw = ImageDraw.Draw(im)
    for y in range(H):
        q = y / (H - 1)
        col = tuple(round(BG0[k] * (1-q) + BG1[k] * q) for k in range(3))
        bg_draw.line((0, y, W, y), fill=col)
    d = ImageDraw.Draw(im)
    # restrained corner glows and frame
    d.ellipse((1430, -460, 2240, 360), fill=(14, 49, 68))
    d.rectangle((0, 0, W, 10), fill=CYAN)
    d.rounded_rectangle((80, 60, 535, 116), radius=22, fill=(19, 48, 68))
    t(d, (307, 88), card["scene"], 23, CYAN, True, "mm")
    t(d, (W-90, 88), f"{idx+1:02d} / {total:02d}", 22, MUTED, False, "rm")

    t(d, (W//2, 184), card["title"], 53, WHITE, True, "mm")
    d.rounded_rectangle((130, 250, W-130, 868), radius=32, fill=PANEL, outline=(35, 65, 91), width=2)

    if card.get("operation"):
        d.rounded_rectangle((185, 278, W-185, 344), radius=19, fill=(68, 56, 25))
        t(d, (W//2, 311), card["operation"], 31, YELLOW, True, "mm")

    # Matrix panels use aligned cells and a clear augmented divider.
    if card.get("matrix"):
        rows = card["matrix"]
        cell_w, row_h = 142, 88
        total_w = cell_w * 4
        x0 = (W-total_w)//2
        y0 = 424 if card.get("operation") else 375
        for ri, row in enumerate(rows):
            yy = y0 + ri*row_h
            if ri > 0:
                d.line((x0-38, yy-row_h//2, x0+total_w+38, yy-row_h//2), fill=(37, 61, 83), width=2)
            for ci, val in enumerate(row):
                xx = x0+ci*cell_w+cell_w//2
                color = WHITE
                if (ri,ci) in card.get("pivots", []): color = CYAN
                if (ri,ci) in card.get("zeros", []): color = GREEN
                if (ri,ci) in card.get("hot", []): color = YELLOW
                t(d, (xx, yy), str(val), 53, color, True, "mm")
        d.line((x0+cell_w*3, y0-row_h//2, x0+cell_w*3, y0+row_h*2.5), fill=(102, 123, 147), width=3)
    else:
        lines = card.get("lines", [])
        all_lines = []
        for line in lines:
            f = font(42, True)
            all_lines.extend(wrap(line, f, 1500))
        n = len(all_lines)
        start_y = 440 - (n-1)*34
        for j, line in enumerate(all_lines):
            color = card.get("line_colors", {}).get(line, WHITE)
            t(d, (W//2, start_y+j*83), line, 43, color, True, "mm")

    if card.get("note"):
        f = font(28)
        note_lines = wrap(card["note"], f, 1450)
        start = 748 - (len(note_lines)-1)*20
        for j, line in enumerate(note_lines[:2]):
            t(d, (W//2, start+j*40), line, 27, MUTED, False, "mm")

    # Progress strip and discreet narration cue.
    d.rounded_rectangle((130, 936, W-130, 947), radius=5, fill=(32, 51, 71))
    d.rounded_rectangle((130, 936, 130+(W-260)*(idx+1)/total, 947), radius=5, fill=CYAN)
    t(d, (130, 982), "M3  •  LINEAR ALGEBRA & CALCULUS", 18, MUTED, True, "lm")
    t(d, (W-130, 982), "VOICE-OVER INCLUDED  |  M3 GAUSSIAN ELIMINATION", 18, MUTED, False, "rm")
    return im

def M(rows): return [list(map(str, row)) for row in rows]

def card(scene, title, lines=None, matrix=None, pivots=(), zeros=(), hot=(), operation="", note="", line_colors=None):
    return dict(scene=scene, title=title, lines=lines or [], matrix=matrix, pivots=list(pivots), zeros=list(zeros), hot=list(hot), operation=operation, note=note, line_colors=line_colors or {})

S1="SCENE 1  •  HOOK"
S2="SCENE 2  •  CONCEPTS"
S3="SCENE 3  •  VISUAL INTUITION"
S4="SCENE 4  •  WORKED EXAMPLE"
S5="SCENE 5  •  BACK SUBSTITUTION"
S6="SCENE 6  •  SUMMARY"
initial=M([[1,1,1,6],[2,1,3,13],[1,2,1,8]])
after1=M([[1,1,1,6],[0,-1,1,1],[1,2,1,8]])
after2=M([[1,1,1,6],[0,-1,1,1],[0,1,0,2]])
echelon=M([[1,1,1,6],[0,-1,1,1],[0,0,1,3]])

CARDS = [
 card(S1,"Gaussian Elimination",["Solve a 3 × 3 system step by step","A visual guide for M3 Linear Algebra & Calculus"],note="How can we solve three equations with three unknowns without guessing?"),
 card(S1,"Meet the system",["x + y + z = 6","2x + y + 3z = 13","x + 2y + z = 8"],note="All three equations must hold for the same x, y, and z."),
 card(S1,"Record coefficients and constants",matrix=initial,note="The vertical divider separates coefficients from constants."),

 card(S2,"A system shares one solution",["Each row describes one linear equation.","The variables stay in the same order: x, y, z."],note="We can simplify the system while preserving its solution set."),
 card(S2,"Coefficient matrix + constants",["Coefficients:  [ 1  1  1 ]   [ 2  1  3 ]   [ 1  2  1 ]","Constants:       [ 6 ]         [ 13 ]          [ 8 ]"],note="Together, they form the augmented matrix."),
 card(S2,"Three legal row operations",["1. Swap two rows","2. Multiply a row by a nonzero constant","3. Add a multiple of one row to another"],note="Each operation produces an equivalent system."),
 card(S2,"Our tool: row replacement",["Ri → Ri + kRj","Choose k to cancel an entry below a pivot."],operation="Elementary row operation",note="The rest of the row changes by the same rule."),

 card(S3,"Start with the first pivot",matrix=initial,pivots=[(0,0)],note="A pivot is the leading nonzero entry in a row."),
 card(S3,"Eliminate below the first pivot",matrix=initial,pivots=[(0,0)],hot=[(1,0)],operation="R2 → R2 − 2R1",note="The entry 2 becomes 2 − 2(1) = 0."),
 card(S3,"Then clear the third-row entry",matrix=after1,pivots=[(0,0)],zeros=[(1,0)],hot=[(2,0)],operation="R3 → R3 − R1",note="The entry 1 below the pivot becomes zero."),
 card(S3,"Move to the next pivot",matrix=after2,pivots=[(0,0),(1,1)],zeros=[(1,0),(2,0)],operation="R3 → R3 + R2",note="The second-column entry below −1 becomes 1 + (−1) = 0."),
 card(S3,"The staircase is echelon form",matrix=echelon,pivots=[(0,0),(1,1),(2,2)],zeros=[(1,0),(2,0),(2,1)],note="Pivots step to the right; entries below each pivot are zero."),

 card(S4,"Worked example",matrix=initial,pivots=[(0,0)],note="We apply one row operation at a time."),
 card(S4,"Replace row 2",matrix=initial,pivots=[(0,0)],hot=[(1,0)],operation="R2 → R2 − 2R1",note="Do the same subtraction to every entry in row 2."),
 card(S4,"Calculate the new second row",["(2−2,  1−2,  3−2  |  13−12)","= (0, −1, 1 | 1)"],operation="R2 → R2 − 2R1",note="Every entry, including the constant, is updated."),
 card(S4,"Update the matrix",matrix=after1,pivots=[(0,0)],zeros=[(1,0)],note="The second row is now [0, −1, 1 | 1]."),
 card(S4,"Replace row 3",matrix=after1,pivots=[(0,0)],hot=[(2,0)],operation="R3 → R3 − R1",note="Subtract the first row from the third row."),
 card(S4,"Calculate the new third row",["(1−1,  2−1,  1−1  |  8−6)","= (0, 1, 0 | 2)"],operation="R3 → R3 − R1",note="The third row becomes [0, 1, 0 | 2]."),
 card(S4,"Update the matrix",matrix=after2,pivots=[(0,0),(1,1)],zeros=[(1,0),(2,0)],note="Both entries beneath the first pivot are zero."),
 card(S4,"Clear the entry under pivot 2",matrix=after2,pivots=[(0,0),(1,1)],hot=[(2,1)],operation="R3 → R3 + R2",note="Add row 2 to row 3."),
 card(S4,"Calculate the new third row",["(0+0,  1−1,  0+1  |  2+1)","= (0, 0, 1 | 3)"],operation="R3 → R3 + R2",note="This creates the final pivot in column 3."),
 card(S4,"Echelon form",matrix=echelon,pivots=[(0,0),(1,1),(2,2)],zeros=[(1,0),(2,0),(2,1)],note="The last row directly gives z = 3."),
 card(S4,"Check the sign carefully",["The correct row is  [ 0  0  1 | 3 ]","Negating it gives  [ 0  0 −1 | −3 ]"],note="Negating is optional; it does not produce [0 0 1 | −3]."),

 card(S5,"Start from the bottom row",["z = 3"],operation="Third row",note="Read echelon form from the bottom upward."),
 card(S5,"Solve for y",["−y + z = 1","−y + 3 = 1   =>   y = 2"],operation="Second row",note="Substitute the value of z."),
 card(S5,"Solve for x",["x + y + z = 6","x + 2 + 3 = 6   =>   x = 1"],operation="First row",note="Substitute y = 2 and z = 3."),
 card(S5,"Verify in the original system",["1 + 2 + 3 = 6     OK","2(1) + 2 + 3(3) = 13     OK","1 + 2(2) + 3 = 8     OK"],note="All three equations are satisfied."),

 card(S6,"Three steps to remember",["1. Convert to an augmented matrix","2. Eliminate to reach echelon form","3. Back substitute, then verify"],note="The solution is (x, y, z) = (1, 2, 3)."),
 card(S6,"Gaussian Elimination",["M3 Internal Assessment","Student Name: [ADD NAME]    •    Student ID: [ADD ID]","References: course notes; Lay, Linear Algebra and Its Applications","AI disclosure: AI-assisted draft; review and adapt before submission"],note="Thank you. Replace the name and ID placeholders before submission."),
 card(S6,"Solution verified",["x = 1       y = 2       z = 3","6 = 6          13 = 13          8 = 8"],note="Narration added and aligned to the scene timing."),
]

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    FRAMES.mkdir(parents=True, exist_ok=True)
    if len(CARDS) != 30:
        raise SystemExit(f"Expected 30 timed cards, found {len(CARDS)}")
    for i, c in enumerate(CARDS):
        make_card(c, i, len(CARDS)).save(FRAMES / f"slide_{i+1:02d}.png", optimize=True)
    # Each card has a gentle camera push and a brief fade at its edges.
    graph = []
    concat_inputs = []
    for i in range(len(CARDS)):
        graph.append(
            f"[{i}:v]zoompan=z='min(zoom+0.00005,1.015)':d=1:"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1920x1080:fps=30,"
            f"fade=t=in:st=0:d=0.3,fade=t=out:st=9.7:d=0.3,format=yuv420p[v{i}]"
        )
        concat_inputs.append(f"[v{i}]")
    graph.append("".join(concat_inputs) + f"concat=n={len(CARDS)}:v=1:a=0[outv]")
    graph_file = OUT / "fallback_filter.txt"
    graph_file.write_text(";\n".join(graph))
    target = OUT / "final_video_silent.mp4"
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "warning"]
    for i in range(len(CARDS)):
        cmd += ["-loop", "1", "-framerate", "30", "-t", "10", "-i", str(FRAMES / f"slide_{i+1:02d}.png")]
    cmd += ["-filter_complex_script", str(graph_file), "-map", "[outv]", "-an", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "21", "-movflags", "+faststart", str(target)]
    subprocess.run(cmd, check=True)
    print(f"Rendered silent 1920x1080 30 FPS video: {target}")

if __name__ == "__main__":
    main()
