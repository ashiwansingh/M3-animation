from manim import *
from scenes.scene1_hook import Hook
from scenes.scene2_introduction import Introduction
from scenes.scene3_visual_intuition import VisualIntuition
from scenes.scene4_worked_example import WorkedExample
from scenes.scene5_back_substitution import BackSubstitution
from scenes.scene6_summary import Summary

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30
config.background_color = "#08111F"

SCENES = [Hook, Introduction, VisualIntuition, WorkedExample, BackSubstitution, Summary]

if __name__ == "__main__":
    # Render all scenes together: python -m manim -pqh main.py Hook Introduction ...
    print("Render with: manim -qh main.py Hook Introduction VisualIntuition WorkedExample BackSubstitution Summary")
