# Take-apart move built in the edit from two stills of one piece on pure black: the whole piece, and the same piece
# with its loose parts (stones, a butterfly back) hovering beside a frame that sits on the same pixels. Each loose part
# is lifted off the black as it is and travels in a straight line, rigid, from its seat to where it hovers; nothing is
# redrawn, so a stone cannot stretch, melt, fuse or change size on the way. A short dissolve hands over from the whole
# still (where claws overlap the stones) to the layered picture. Played backwards it is the reassembly.
#
# Usage: python3 -I explode.py spec.json
#   spec = {"whole": "a.png", "apart": "b.png", "out": "take.mp4", "still_out": "apart_fixed.png"?,
#           "fps": 24, "hold": 2, "dissolve": 3, "move": 12, "stagger": 1.5, "tail": 6,
#           "parts": [{"box": [x, y, w, h],        # a region of the apart still that holds exactly one loose part
#                      "seat": [cx, cy],           # where the part's centre sits when the piece is whole (source px)
#                      "under": false,             # true: drawn under the frame (a stone leaving from behind the band)
#                      "scale": 1.0,               # size correction for a part drawn too small beside its own setting
#                      "order": 0,                 # place in the ripple: part k starts k * stagger frames later
#                      "hover": [cx, cy]?,         # where it comes to rest, if not where the apart still shows it
#                      "copy_of": 3?},             # reuse another part's picture (a stone the apart still left out)
#                     ...]}
#   All coordinates are in source pixels of the stills. The clip is written at 1080x1912, the size the image-to-video
#   takes have, so the same placement works for either. "still_out" saves the last frame at full size for the hold.
import json, subprocess, sys
import cv2
import numpy as np

S = json.load(open(sys.argv[1]))
A = cv2.imread(S["whole"]).astype(np.float32)
B = cv2.imread(S["apart"]).astype(np.float32)
H, W = B.shape[:2]
fps, hold, dis, move = S.get("fps", 24), S.get("hold", 2), S.get("dissolve", 3), S.get("move", 12)
stag, tail = S.get("stagger", 1.5), S.get("tail", 6)


def lift(box):
    """One loose part off the black: its pixels and a soft mask."""
    x, y, w, h = box
    px = B[y:y + h, x:x + w].copy()
    m = (px.max(2) > 10).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 2:                                                  # keep the one large part in the box
        keep = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        m = (lab == keep).astype(np.uint8)
    hard = m.copy()
    a = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.0)
    ys, xs = np.nonzero(hard)
    return px, a, hard, (x + xs.mean(), y + ys.mean())


parts, plate = [], B.copy()
for p in S["parts"]:
    if "copy_of" in p:
        continue
    px, a, hard, c = lift(p["box"])
    x, y, w, h = p["box"]
    gone = cv2.dilate(hard, np.ones((7, 7), np.uint8))[..., None].astype(np.float32)
    plate[y:y + h, x:x + w] *= (1 - gone)                      # the frame-only plate: the loose part painted out
    p["_px"], p["_a"], p["_c"] = px, a, c
for p in S["parts"]:
    if "copy_of" in p:
        q = S["parts"][p["copy_of"]]
        p["_px"], p["_a"], p["_c"], p["box"] = q["_px"], q["_a"], q["_c"], q["box"]
    p["_hover"] = tuple(p.get("hover", p["_c"]))
    parts.append(p)
plate_a = cv2.GaussianBlur((plate.max(2) > 8).astype(np.float32), (0, 0), 1.0)[..., None]


def draw(canvas, p, cx, cy):
    """Lay one part on the canvas with its centre at (cx, cy)."""
    x, y, w, h = p["box"]
    s = p.get("scale", 1.0)
    ox, oy = p["_c"][0] - x, p["_c"][1] - y                    # the part's centre inside its box
    M = np.float32([[s, 0, cx - s * ox], [0, s, cy - s * oy]])
    col = cv2.warpAffine(p["_px"], M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0)
    al = cv2.warpAffine(p["_a"], M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)[..., None]
    return canvas * (1 - al) + col * al


def frame(k):
    """The layered picture with every part k frames into the move (k may be fractional or beyond the end)."""
    c = np.zeros_like(B)
    pos = []
    for p in parts:
        t = min(1.0, max(0.0, (k - p.get("order", 0) * stag) / move))
        e = 1 - (1 - t) ** 3                                   # leaves quickly, settles slowly
        sx, sy = p["seat"]
        hx, hy = p["_hover"]
        pos.append((p, sx + (hx - sx) * e, sy + (hy - sy) * e))
    for p, x, y in pos:
        if p.get("under"):
            c = draw(c, p, x, y)
    c = c * (1 - plate_a) + plate * plate_a
    for p, x, y in pos:
        if not p.get("under"):
            c = draw(c, p, x, y)
    return c


last = max(p.get("order", 0) for p in parts) * stag + move
n = int(round(hold + dis + last + tail))
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1912", "-r", str(fps),
                        "-i", "-", "-c:v", "libx264", "-crf", "8", "-preset", "medium", "-pix_fmt", "yuv420p", S["out"]],
                       stdin=subprocess.PIPE)
for i in range(n):
    if i < hold:
        img = A
    else:
        k = i - hold
        img = frame(k)
        if k < dis:                                            # hand over from the whole still
            a = (k + 1) / (dis + 1)
            img = A * (1 - a) + img * a
    small = cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (1080, 1910), interpolation=cv2.INTER_AREA)
    enc.stdin.write(cv2.copyMakeBorder(small, 1, 1, 0, 0, cv2.BORDER_CONSTANT, value=0).tobytes())
enc.stdin.close()
enc.wait()
if S.get("still_out"):
    cv2.imwrite(S["still_out"], np.clip(frame(1e9), 0, 255).astype(np.uint8))
print(S["out"], n, "frames;", len(parts), "parts; move ends at frame", round(hold + last, 1))
