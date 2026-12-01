# A colour change that grows out of the stone: plate A (a still) gives way to plate B (a still or a moving take of
# the same framing) through a soft-edged shape that opens from one point until it fills the frame. Both plates are
# real photographs of the same set-up, so nothing is painted: the shape only decides which photograph shows.
# Usage: python3 -I bloom.py a.png b.(png|mp4) out.mp4 <dur> <hold> <grow> x,y [shape=pear|circle] [feather=34]
#          [ss=0] [size=3600] [power=2.2]
#   dur: length of the clip (s); hold: time on plate A before the shape opens; grow: how long it takes to fill the frame
#   x,y: where it opens from, in output pixels (1080x1920); ss: where to start in a moving plate B
import subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

fa, fb, out = sys.argv[1:4]
dur, hold, grow = (float(v) for v in sys.argv[4:7])
cx, cy = (float(v) for v in sys.argv[7].split(","))
opt = dict(a.split("=", 1) for a in sys.argv[8:])
shape, feather = opt.get("shape", "pear"), float(opt.get("feather", 34))
size, power, ss = float(opt.get("size", 3600)), float(opt.get("power", 2.2)), float(opt.get("ss", 0))
W, H, FPS = 1080, 1920, 24
n = round(dur * FPS)

A = np.asarray(Image.open(fa).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32)
if fb.lower().endswith((".mp4", ".mov")):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", fb, "-frames:v", str(n), "-vf",
                          f"fps={FPS},scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    B = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    plate_b = lambda i: B[min(i, len(B) - 1)].astype(np.float32)
else:
    Bs = np.asarray(Image.open(fb).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32)
    plate_b = lambda i: Bs


def bez(p0, p1, p2, p3, k=24):
    t = np.linspace(0, 1, k)[:, None]
    return ((1 - t) ** 3) * p0 + 3 * ((1 - t) ** 2) * t * p1 + 3 * (1 - t) * (t ** 2) * p2 + (t ** 3) * p3


# a pear with its point up, in units of the scale k (same outline the overlay draws for the pear-shaped wipe)
PEAR = np.concatenate([
    bez(*np.array([[0, -1.25], [0.55, -0.45], [0.95, 0.05], [0.95, 0.45]])),
    bez(*np.array([[0.95, 0.45], [0.95, 1.0], [0.5, 1.3], [0, 1.3]])),
    bez(*np.array([[0, 1.3], [-0.5, 1.3], [-0.95, 1.0], [-0.95, 0.45]])),
    bez(*np.array([[-0.95, 0.45], [-0.95, 0.05], [-0.55, -0.45], [0, -1.25]]))])


def mask(k):
    if k < 1:
        return np.zeros((H, W, 1), np.float32)
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    if shape == "circle":
        d.ellipse((cx - k, cy - k, cx + k, cy + k), fill=255)
    else:
        d.polygon([(cx + x * k, cy + y * k) for x, y in PEAR], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(min(feather, 4 + k * 0.25)))   # a tight edge while small, soft once it travels
    return (np.asarray(m).astype(np.float32) / 255.0)[:, :, None]


enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-c:v", "libx264", "-crf", "10", "-preset", "medium", "-pix_fmt", "yuv420p", out],
                       stdin=subprocess.PIPE)
for i in range(n):
    t = i / FPS
    u = min(1.0, max(0.0, (t - hold) / grow))
    m = mask(size * u ** power) if u < 1 else 1.0
    enc.stdin.write(np.clip(A * (1 - m) + plate_b(i) * m, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close()
enc.wait()
print(out, n, "frames")
