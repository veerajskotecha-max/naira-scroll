# Per-take motion check: mean absolute difference from the first frame, in the background (top third) and on the piece
# (a box), sampled every 0.25 s. Usage: python3 -I motion.py take.mp4 x y w h
import subprocess, sys, numpy as np
f, x, y, w, h = sys.argv[1], *map(int, sys.argv[2:6])
W, H = 1080, 1912
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps=4,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
for i in range(0, len(fr), 2):
    bg = np.abs(fr[i, :600] - fr[0, :600]).mean(); pc = np.abs(fr[i, y:y+h, x:x+w] - fr[0, y:y+h, x:x+w]).mean()
    print(f"t={i/4:4.1f}s  background {bg:5.1f}  piece {pc:5.1f}")
