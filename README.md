# Gaussian Elimination — M3 Internal Assessment

Six-scene Manim Community Edition source for a 16:9 educational video, plus a rendered fallback cut with the supplied voice-over. The Manim scenes themselves remain silent. The worked example was checked independently; its solution is \((x,y,z)=(1,2,3)\).

## Render

Use a Manim supported Python version with the system dependencies required by Manim CE (including Cairo, Pango, FFmpeg, and a LaTeX installation). From this folder:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
manim -qh --fps 30 --format mp4 --media_dir output main.py Hook Introduction VisualIntuition WorkedExample BackSubstitution Summary
```

Manim writes one MP4 per scene. Concatenate them in order to produce `output/final_video_silent.mp4`:

```sh
for scene in Hook Introduction VisualIntuition WorkedExample BackSubstitution Summary; do
  find "$PWD/output/videos" -type f -name "$scene.mp4" -print
done > output/concat.txt
ffmpeg -f concat -safe 0 -i output/concat.txt -c copy output/final_video_silent.mp4
```

The project is set for 1920×1080 at 30 FPS. For a quick preview, replace `-qh` with `-ql`; use `-qh` for the final render.

### Render the included video on this Mac

`output/final_video_silent.mp4` is the silent 5-minute fallback render made from the same six-scene mathematical storyboard, with slow camera movement and fades between calculation cards. It is not a Manim export. Recreate it on this Mac with Pillow and FFmpeg installed:

```sh
python -m pip install Pillow
python render_fallback.py
python merge_voiceover.py
```

The supplied `output/Maths.m4a` was transcribed to `output/voice_transcript.txt`. The merge script retimes the six fallback scene sections to the recording and writes the voice-over version to `output/final_video.mp4`; the silent render remains available separately. If you use a different Manim render, update the scene cut times in `merge_voiceover.py` to match that render before merging.

Use the Manim command above to render the full source animation when Manim CE and its Cairo, Pango, and LaTeX dependencies are available.

## Contents

- `main.py` and `scenes/`: animation source.
- `narration_script.txt`: prepared six-scene narration with pauses.
- `output/voice_transcript.txt`: corrected transcript of the supplied voice recording.
- `storyboard.pdf`: scene-by-scene visual plan.
- `mathematical_verification.md`: arithmetic and substitution audit.
- `assets/`: reserved for optional local assets.
- `output/`: rendered scene files and final assembly.

Before submission, replace the name and ID placeholders in Scene 6. The references and AI disclosure shown there are editable suggestions; align them with your course's required citation and disclosure format.
