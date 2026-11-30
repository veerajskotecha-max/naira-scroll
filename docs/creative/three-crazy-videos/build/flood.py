# "Rang chadh gaya": the shot starts in grey with only the product's stone in colour, then the stone's colour floods
# the whole set outward from the stone. Pure edit effect: a desaturated copy is blended back to the original through a
# growing soft circle around each centre.
# Usage: python3 -I flood.py in.mp4 out.mp4 <start_s> <dur_s> <hold_s> <flood_s> x,y,r [x,y,r ...]
#   start/dur: the part of the clip to use; hold_s: time in grey before the flood; flood_s: how long the flood takes;
#   x,y,r: centre and resting radius (px, at 1080x1920) of each coloured spot before the flood. Inside a spot only the
#   stone keeps its colour while the shot is grey: a pixel counts as stone when its red channel is above STONE_R
#   (the pale stone is lighter than the set behind it).
import subprocess, sys
import numpy as np

src, out, ss, dur, hold, fl = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
spots = [tuple(float(v) for v in a.split(",")) for a in sys.argv[7:]]
W, H, FPS = 1080, 1920, 24
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", src, "-vf",
                      f"fps={FPS},scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
dist = np.min(np.stack([np.hypot(xx - x, yy - y) - r for x, y, r in spots]), axis=0)   # px outside the nearest spot
cdist = np.min(np.stack([np.hypot(xx - x, yy - y) for x, y, r in spots]), axis=0)      # px from the nearest centre
far = float(cdist.max())
inside = np.clip(-dist / 10, 0, 1)                                                     # soft edge of the resting spot
STONE_R = 104
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-an", "-c:v", "libx264", "-crf", "10", "-preset", "medium", "-pix_fmt", "yuv420p", out],
                       stdin=subprocess.PIPE)
for i, f in enumerate(fr):
    t = i / FPS
    k = np.clip((t - hold) / fl, 0, 1)
    k = 1 - (1 - k) ** 3                                   # ease-out: fast at first
    edge = k * (far + 80)                                  # how far the colour has reached
    stone = np.clip((f[..., 0].astype(np.float32) - STONE_R) / 36, 0, 1) * inside   # the stone, inside its spot
    m = np.maximum(stone, np.clip((edge - cdist) / 46, 0, 1))[..., None]            # 1 = colour, soft 46 px flood edge
    g = (f.astype(np.float32) @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
    grey = np.repeat(g * 0.96 + 6, 3, axis=2)
    o = grey * (1 - m) + f.astype(np.float32) * m
    enc.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
print(out, len(fr), "frames")
