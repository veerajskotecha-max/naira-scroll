# Cuts one ad, version 2. Native frame rate (no 24->30 duplicate-frame judder), optional crop per segment (a hard
# cut-in on a 2k source), optional reverse per segment (so the picture keeps moving under the price card instead of
# freezing), optional held last frame, the overlay frames (from overlay.cjs at the same fps) on top, silent.
# Usage: python3 -I compose2.py spec.json
#   spec = {"fps": 24, "segments": [{"file": .., "ss": .., "to": .., "crop": [x, y, w, h]?, "reverse": bool?, "vf": str?}],
#           "hold": secs?, "overlay": "dir", "out": "file.mp4"}
import json, os, shutil, subprocess, sys, tempfile

S = json.load(open(sys.argv[1]))
fps = S.get("fps", 24)
tmp = tempfile.mkdtemp()
parts = []
for i, g in enumerate(S["segments"]):
    vf = []
    if g.get("crop"):
        x, y, w, h = g["crop"]
        vf.append(f"crop={w}:{h}:{x}:{y}")
    if g.get("reverse"):
        vf.append("reverse")
    vf += ["scale=1080:1920:flags=lanczos", "setsar=1", f"fps={fps}"]
    if g.get("vf"):
        vf.append(g["vf"])  # e.g. a mild unsharp on a punch-in
    p = f"{tmp}/p{i}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(g["ss"]), "-to", str(g["to"]), "-i", g["file"], "-vf", ",".join(vf),
                    "-an", "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p", p], check=True)
    parts.append(p)
lst = f"{tmp}/list.txt"
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
body = f"{tmp}/body.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", body], check=True)
hold = S.get("hold", 0)
pad = f"tpad=stop_mode=clone:stop_duration={hold}," if hold else ""
fc = f"[0:v]{pad}null[v];[v][1:v]overlay=0:0:shortest=1,format=yuv420p[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", body, "-framerate", str(fps), "-i", os.path.join(S["overlay"], "%04d.png"),
                "-filter_complex", fc, "-map", "[o]", "-r", str(fps), "-c:v", "libx264", "-crf", "16", "-preset", "slow",
                "-pix_fmt", "yuv420p", "-movflags", "+faststart", S["out"]], check=True)
print(S["out"])
shutil.rmtree(tmp, ignore_errors=True)
