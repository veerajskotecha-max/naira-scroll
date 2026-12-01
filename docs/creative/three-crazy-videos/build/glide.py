# Moves one still on pure black from one placement to another with an ease, then lets it drift: for a cut that would
# otherwise jump the same picture to a new size and position in a single frame.
# Usage: python3 -I glide.py still.png out.mp4 <frames> <ease frames> s0,tx0,ty0 s1,tx1,ty1 [drift=1.03] [about=x,y] [crop=w:h]
#   A placement maps source pixels to the 1080x1920 frame: out = s * src + (tx, ty).
#   drift: after the ease the picture keeps growing slowly to this factor about the point "about" (frame pixels).
#   crop: use only the top-left w x h of the still (to drop an empty lower part).
import subprocess, sys
import cv2
import numpy as np

src = cv2.imread(sys.argv[1])
out, n, ne = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
p0 = [float(v) for v in sys.argv[5].split(",")]
p1 = [float(v) for v in sys.argv[6].split(",")]
opt = dict(a.split("=", 1) for a in sys.argv[7:])
drift = float(opt.get("drift", 1.0))
ax, ay = (float(v) for v in opt.get("about", "540,960").split(","))
if "crop" in opt:
    w, h = (int(v) for v in opt["crop"].split(":"))
    src = src[:h, :w]
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "24",
                        "-i", "-", "-c:v", "libx264", "-crf", "8", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
for i in range(n):
    u = min(1.0, i / max(1, ne))
    e = u * u * (3 - 2 * u)                                    # soft start and stop
    s, tx, ty = (a + (b - a) * e for a, b in zip(p0, p1))
    if i > ne and drift != 1.0:                                # the slow push that follows
        z = 1 + (drift - 1) * (i - ne) / max(1, n - 1 - ne)
        s, tx, ty = s * z, ax + z * (tx - ax), ay + z * (ty - ay)
    M = np.float32([[s, 0, tx], [0, s, ty]])
    enc.stdin.write(cv2.warpAffine(src, M, (1080, 1920), flags=cv2.INTER_AREA, borderValue=0).tobytes())
enc.stdin.close()
enc.wait()
print(out, n, "frames")
