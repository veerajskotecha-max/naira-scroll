# Brings the generated aqua stone (and the set built in its colour) to the colour of the real stone on the listing
# photos: the stills came out turquoise (hue 189, saturation about 0.6) where the real heart is pale sky blue
# (hue 209, saturation about 0.25). Shifts hue and lowers saturation for the cyan-blue range only; metal and clear
# stones (near neutral) are left as they are.
# Usage: python3 -I grade.py in.(png|mp4) out.(png|mp4) [hue_shift=20] [sat_mul=0.62]
import subprocess, sys
import cv2, numpy as np

src, out = sys.argv[1], sys.argv[2]
dh = float(sys.argv[3]) if len(sys.argv) > 3 else 18.0
sm = float(sys.argv[4]) if len(sys.argv) > 4 else 0.62


def sstep(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def grade(bgr):
    hsv = cv2.cvtColor(bgr.astype(np.float32) / 255, cv2.COLOR_BGR2HSV)          # H 0..360, S 0..1, V 0..1
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    w = np.clip((h - 150) / 20, 0, 1) * np.clip((250 - h) / 20, 0, 1)             # 1 inside 170..230 deg, soft edges
    col = sstep(s, 0.10, 0.22)                                                    # clear stones and metal are not rotated
    hsv[..., 0] = h + dh * w * col
    s2 = s * (1 - (1 - sm) * w) * (1 - 0.45 * w * (1 - col))                      # the faint cast in clear stones is eased
    # the set (more saturated than the pale stone) is taken down a step and deepened, so the stone is the bluest
    # thing in the frame; SET_KEY is where the stone ends and the set begins, measured after the first step
    m = sstep(s2, SET_KEY[0], SET_KEY[1]) * w
    hsv[..., 1] = s2 * (1 - m * (1 - SET_SAT))
    hsv[..., 2] = v * (1 - m * (1 - SET_VAL))
    return np.clip(cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR) * 255 + 0.5, 0, 255).astype(np.uint8)


SET_KEY, SET_SAT, SET_VAL = (0.30, 0.37), 0.72, 0.86

if src.lower().endswith(".png"):
    cv2.imwrite(out, grade(cv2.imread(src)))
else:
    info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                           "-of", "csv=p=0", src], capture_output=True, text=True, check=True).stdout.strip().split(",")
    W, H, fps = int(info[0]), int(info[1]), info[2]
    raw = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", fps, "-i", "-",
                            "-an", "-c:v", "libx264", "-crf", "8", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    n = 0
    while True:
        b = raw.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        enc.stdin.write(grade(np.frombuffer(b, np.uint8).reshape(H, W, 3)).tobytes()); n += 1
    enc.stdin.close(); enc.wait()
    print(out, n, "frames")
