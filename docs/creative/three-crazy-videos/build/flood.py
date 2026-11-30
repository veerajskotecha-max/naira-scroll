# The colour flood: the shot starts in grey with only the product's stone in colour, then the stone's colour spreads
# outward over the whole set. Pure edit effect on a still or a clip: a desaturated copy is blended back to the
# original through a soft circle that grows from each stone.
# Usage: python3 -I flood.py in.(png|mp4) out.mp4 <dur_s> <hold_s> <flood_s> x,y,r [x,y,r ...] [crop=x:y:w:h] [ss=0]
#        [feather=620] [grey=0.8] [maskfrom=other.png]
#   dur: length of the result; hold: time in grey before the flood; flood: how long the colour takes to spread;
#   x,y,r: centre and radius (px, at 1080x1920) of a circle that contains one stone. Inside it the stone is found
#   by its lower saturation than the set behind it, and its whole outline (dark facets and claws included) is filled.
#   crop: source crop before scaling to 1080x1920.
import subprocess, sys
import cv2, numpy as np

a = sys.argv[1:]
opts = dict(x.split("=", 1) for x in a if "=" in x and "," not in x)
a = [x for x in a if not ("=" in x and "," not in x)]
src, out, dur, hold, fl = a[0], a[1], float(a[2]), float(a[3]), float(a[4])
spots = [tuple(float(v) for v in s.split(",")) for s in a[5:]]
W, H, FPS = 1080, 1920, 24
FEATHER = float(opts.get("feather", 620))
GAMMA = float(opts.get("grey", 0.8))


def sstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)

n = round(dur * FPS)
vf = (f"crop={opts['crop']}," if "crop" in opts else "") + f"fps={FPS},scale={W}:{H}:flags=lanczos"
inp = ["-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", src] if src.lower().endswith(".png") else \
      ["-ss", opts.get("ss", "0"), "-t", str(dur), "-i", src]
raw = subprocess.run(["ffmpeg", "-v", "error"] + inp + ["-vf", vf, "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
cdist = np.min(np.stack([np.hypot(xx - x, yy - y) for x, y, r in spots]), axis=0)      # px from the nearest centre
far = float(cdist.max())


def stone_mask(f):
    hsv = cv2.cvtColor(f.astype(np.float32) / 255, cv2.COLOR_RGB2HSV)
    m = np.zeros((H, W), np.uint8)
    for x, y, r in spots:
        ring = (np.hypot(xx - x, yy - y) > r * 0.92) & (np.hypot(xx - x, yy - y) < r)   # the set just around the stone
        s0 = float(np.median(hsv[..., 1][ring]))
        cand = ((hsv[..., 1] < s0 * 0.8) & (np.hypot(xx - x, yy - y) < r * 0.92)).astype(np.uint8)
        cand = cv2.morphologyEx(cand, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
        cs, _ = cv2.findContours(cand, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cs = [c for c in cs if cv2.contourArea(c) > 400]
        cv2.drawContours(m, cs, -1, 1, cv2.FILLED)
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.6)


enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-an", "-c:v", "libx264", "-crf", "8", "-preset", "medium", "-pix_fmt", "yuv420p", out],
                       stdin=subprocess.PIPE)
still = src.lower().endswith(".png")
if "maskfrom" in opts:   # find the stone on another version of the same picture (e.g. before a grade that brought the set close to it)
    mraw = subprocess.run(["ffmpeg", "-v", "error", "-i", opts["maskfrom"], "-vf", vf.replace(f"fps={FPS},", ""), "-frames:v", "1",
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    sm = stone_mask(np.frombuffer(mraw, np.uint8).reshape(H, W, 3))
else:
    sm = stone_mask(fr[0]) if still else None
for i, f in enumerate(fr):
    t = i / FPS
    k = np.clip((t - hold) / fl, 0, 1)
    k = k * k * (3 - 2 * k)                                # slow start, slow finish
    edge = k * (far + FEATHER)                             # how far the colour has reached
    m = np.maximum(sm if sm is not None else stone_mask(f), sstep((edge - cdist) / FEATHER))[..., None]   # a wide soft bloom, no edge
    g = (f.astype(np.float32) @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
    grey = np.repeat(255 * (g / 255) ** GAMMA, 3, axis=2)  # grey=0.8 a pale pearl, grey=1.9 a deep grey the stones glow against
    enc.stdin.write(np.clip(grey * (1 - m) + f.astype(np.float32) * m, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
print(out, len(fr), "frames")
