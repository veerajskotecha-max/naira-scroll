# Adds wall to the left of a still without a smear: the new strip takes its tone from the still's own edge column
# (blurred along the edge, so there are no streaks) and its fine texture from the bare strip beside it, moved over,
# never mirrored. Use it where a picture has to sit further right to leave room for type.
# Usage: python3 -I padfill.py in.png out.png <pad px> <bare strip px>
import sys
import cv2
import numpy as np

src = cv2.imread(sys.argv[1]).astype(np.float32)
PAD, STRIP = int(sys.argv[3]), int(sys.argv[4])
edge = np.repeat(src[:, :1], PAD, 1)                                   # what a plain smear would give
low = cv2.GaussianBlur(edge, (0, 0), sigmaX=1, sigmaY=28)              # tone only: the blur along the edge removes the streaks
strip = src[:, :STRIP]
tex = strip - cv2.GaussianBlur(strip, (0, 0), sigmaX=12, sigmaY=12)    # the wall's and floor's fine texture only
reps = int(np.ceil(PAD / STRIP))
t = np.concatenate([tex] * reps, 1)[:, -PAD:]                          # moved-over copies, right-aligned to the join
out = np.concatenate([np.clip(low + t, 0, 255), src], 1)
cv2.imwrite(sys.argv[2], out.astype(np.uint8))
print(sys.argv[2], out.shape[1], "x", out.shape[0])
