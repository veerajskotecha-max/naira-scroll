# Cuts one ad: a list of clip segments (file, start, end, optional 2x punch-in box), held last frame for the end card, the type
# overlay frames (from overlay.cjs, 30 fps, transparent PNG) laid on top, audio from the clips (or silent), 1080x1920 30 fps H.264.
# Usage: python3 -I compose.py spec.json   where spec = {"segments": [{"file":..,"ss":..,"to":..,"crop":[x,y,w,h]?}], "hold": secs,
#        "overlay": "dir", "out": "file.mp4", "audio": true|false}
import json, shutil, subprocess, sys, os, tempfile
S = json.load(open(sys.argv[1])); tmp = tempfile.mkdtemp()
parts = []
for i, g in enumerate(S["segments"]):
    vf = f"crop={g['crop'][2]}:{g['crop'][3]}:{g['crop'][0]}:{g['crop'][1]}," if g.get("crop") else ""
    vf += (f"setpts={g['speed']}*PTS," if g.get("speed") else "") + "scale=1080:1920:flags=lanczos,setsar=1,fps=30"
    p = f"{tmp}/p{i}.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(g["ss"]), "-to", str(g["to"]), "-i", g["file"], "-vf", vf]
    has_a = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", g["file"]],
                           capture_output=True, text=True).stdout.strip() != ""
    if S.get("audio") and has_a: cmd += ["-af", "aresample=48000", "-c:a", "aac", "-b:a", "192k"]
    else: cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:a", "aac"] if S.get("audio") else ["-an"]
    cmd += ["-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", p]
    # anullsrc input must come before output options: rebuild when needed
    if S.get("audio") and not has_a:
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(g["ss"]), "-to", str(g["to"]), "-i", g["file"], "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
               "-vf", vf, "-shortest", "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", p]
    subprocess.run(cmd, check=True); parts.append(p)
lst = f"{tmp}/list.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
body = f"{tmp}/body.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", body], check=True)
hold = S.get("hold", 0)
ov = os.path.join(S["overlay"], "%04d.png")
fc = f"[0:v]tpad=stop_mode=clone:stop_duration={hold}[v];[v][1:v]overlay=0:0:shortest=1,format=yuv420p[o]"
cmd = ["ffmpeg", "-v", "error", "-y", "-i", body, "-framerate", "30", "-i", ov, "-filter_complex", fc, "-map", "[o]"]
if S.get("audio"):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", body], capture_output=True, text=True).stdout)
    tot = dur + hold
    cmd += ["-map", "0:a", "-af", f"apad=whole_dur={tot},afade=t=out:st={tot-1.2}:d=1.2,loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k"]
cmd += ["-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", S["out"]]
subprocess.run(cmd, check=True); print(S["out"])
shutil.rmtree(tmp, ignore_errors=True)
