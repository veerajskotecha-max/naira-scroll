# Cuts one fast multi-shot product film. Native 24 fps, hard cuts, per-segment effects, the overlay frames (from
# overlay.cjs at the same fps) on top, optional sound bed. Temp files are removed at the end.
# Usage: python3 -I compose3.py spec.json
#   spec = {"fps": 24, "overlay": "dir", "out": "file.mp4", "audio": "bed.wav"?,
#           "segments": [{"file": .., "ss": .., "to": ..,
#                         "crop": [x, y, w, h]?,        # punch-in on the source (source pixels)
#                         "speed": 1.5?,                # speed-up only (>1); slow-downs would duplicate frames
#                         "reverse": bool?,
#                         "punch": [amount, frames]?,   # scale punch at the head of the shot, e.g. [0.08, 6]
#                         "mirror": "h"|"v"?,           # flip
#                         "vf": "extra ffmpeg filters"? # e.g. huesaturation=hue=120:colors=c+b for a set-colour swap
#                        }]}
import json, os, shutil, subprocess, sys, tempfile

S = json.load(open(sys.argv[1]))
fps = S.get("fps", 24)
tmp = tempfile.mkdtemp()
parts = []
try:
    for i, g in enumerate(S["segments"]):
        vf = []
        if g.get("crop"):
            x, y, w, h = g["crop"]
            vf.append(f"crop={w}:{h}:{x}:{y}")
        if g.get("reverse"):
            vf.append("reverse")
        if g.get("speed"):
            vf.append(f"setpts=PTS/{g['speed']}")
        vf += [f"fps={fps}", "scale=1080:1920:flags=lanczos", "setsar=1"]
        if g.get("mirror"):
            vf.append("hflip" if g["mirror"] == "h" else "vflip")
        if g.get("punch"):
            a, n = g["punch"]
            k = f"(1+{a}*max(0,1-n/{n}))"
            vf.append(f"scale=w='2*trunc(540*{k})':h='2*trunc(960*{k})':eval=frame:flags=bicubic,crop=1080:1920")
        if g.get("vf"):
            vf.append(g["vf"])
        p = f"{tmp}/p{i}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(g["ss"]), "-to", str(g["to"]), "-i", g["file"],
                        "-vf", ",".join(vf), "-an", "-c:v", "libx264", "-crf", "12", "-preset", "medium",
                        "-pix_fmt", "yuv420p", p], check=True)
        parts.append(p)
    lst = f"{tmp}/list.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    body = f"{tmp}/body.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", body], check=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", body, "-framerate", str(fps), "-i", os.path.join(S["overlay"], "%04d.png")]
    fc = "[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[o]"
    maps = ["-map", "[o]"]
    if S.get("audio"):
        cmd += ["-i", S["audio"]]
        maps += ["-map", "2:a", "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-filter_complex", fc] + maps + ["-r", str(fps), "-c:v", "libx264", "-crf", "16", "-preset", "slow",
                                             "-pix_fmt", "yuv420p", "-movflags", "+faststart", S["out"]]
    subprocess.run(cmd, check=True)
    print(S["out"])
finally:
    shutil.rmtree(tmp, ignore_errors=True)
