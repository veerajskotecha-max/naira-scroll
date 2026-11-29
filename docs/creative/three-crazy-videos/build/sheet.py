# Contact sheet for a take: python3 -I sheet.py take.mp4 out.jpg [fps=2] [width=216] [crop=x:y:w:h]
import subprocess, sys
src, out = sys.argv[1], sys.argv[2]
fps = sys.argv[3] if len(sys.argv) > 3 else "2"
w = sys.argv[4] if len(sys.argv) > 4 else "216"
crop = ("crop=" + sys.argv[5] + ",") if len(sys.argv) > 5 else ""
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
n = int(dur * float(fps)) + 1
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"{crop}fps={fps},scale={w}:-1,tile={n}x1", "-frames:v", "1", out], check=True)
print(out, n, "frames")
