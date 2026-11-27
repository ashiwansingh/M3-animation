"""Retime the six silent scene sections to the supplied recording and mux audio.

Requires ffmpeg/ffprobe. Expects output/final_video_silent.mp4 and output/Maths.m4a.
"""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
SILENT = OUT / "final_video_silent.mp4"
AUDIO = OUT / "Maths.m4a"
DEST = OUT / "final_video.mp4"
SOURCE_CUTS = [0.0, 30.0, 70.0, 120.0, 230.0, 270.0]
VOICE_CUTS = [0.0, 50.0, 103.0, 159.0, 257.0, 301.0]

def duration(path):
    value = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path)
    ], text=True).strip()
    return float(value)

def main():
    for path in (SILENT, AUDIO):
        if not path.exists():
            raise SystemExit(f"Missing required file: {path}")
    video_len, audio_len = duration(SILENT), duration(AUDIO)
    src = SOURCE_CUTS + [video_len]
    dst = VOICE_CUTS + [audio_len]
    graph, streams = [], []
    for i in range(6):
        factor = (dst[i+1] - dst[i]) / (src[i+1] - src[i])
        graph.append(
            f"[0:v]trim=start={src[i]:.6f}:end={src[i+1]:.6f},"
            f"setpts=(PTS-STARTPTS)*{factor:.10f},fps=30,setsar=1[v{i}]"
        )
        streams.append(f"[v{i}]")
    graph.append("".join(streams) + "concat=n=6:v=1:a=0[vout]")
    filter_path = OUT / "voiceover_retime_filter.txt"
    filter_path.write_text(";\n".join(graph))
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-i", str(SILENT), "-i", str(AUDIO),
        "-filter_complex_script", str(filter_path),
        "-map", "[vout]", "-map", "1:a:0", "-t", f"{audio_len:.6f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
        "-ar", "48000", "-ac", "1", "-movflags", "+faststart", str(DEST)
    ], check=True)
    print(f"Created {DEST} ({audio_len:.2f} sec, scene-aligned, with voice-over)")

if __name__ == "__main__":
    main()
