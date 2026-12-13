"""The Naira flower as layered paper: the stem-and-leaves piece, then four petals on top.
Every piece shares the whole glyph's anchor (stem end) and axis, so they land where the glyph has them."""
import sys
sys.path.insert(0, '/tmp/claude-0/s/896510294742/scratchpad/launch/flora')
from flora import *
from flora import _crop, _gcrop, _gx, _gy

_h, _w = _gcrop.shape
PART = {}
for cid in (4, 1, 2, 3, 5):
    m = COMPS[cid][_gy:_gy + _h, _gx:_gx + _w]
    PART[cid] = Motif(m, GLYPH.anchor, GLYPH.axis, GLYPH.length)


def flower(cv, x, y, L, ang, stem='sage700', petals=('blush200', 'blush', 'blush', 'blush100'), flip=False, lift=1.0, order=(1, 2, 3, 5)):
    """Stem end at (x, y); calyx L px away along ang (deg, -90 = straight up)."""
    cv.place(PART[4], x, y, L, angle=ang, color=stem, flip=flip, lift=lift * 0.8)
    for i, cid in enumerate(order):
        cv.place(PART[cid], x, y, L, angle=ang, color=petals[i % len(petals)], flip=flip, lift=lift * (1.0 + 0.15 * i))


# bloom centroid in the axis frame, in stem lengths (measured from the glyph)
BLOOM_A, BLOOM_P = 1.001, 0.300


def flower_at(cv, bx, by, L, lean=0.0, flip=False, **kw):
    """Place a flower by where its bloom should sit. lean: degrees from vertical, + leans right."""
    th = math.radians(-90 + lean)
    u = np.array([math.cos(th), math.sin(th)])
    v = np.array([-math.sin(th), math.cos(th)])
    s = -1 if flip else 1
    base = np.array([bx, by]) - L * (BLOOM_A * u + s * BLOOM_P * v)
    flower(cv, base[0], base[1], L, -90 + lean, flip=flip, **kw)
    return base
