"""Paper-cut floral engine for the Naira deck.

Every motif is a mask cut from the Naira flower glyph, or drawn in its spirit
(lanceolate leaves, round five-petal blossoms). Pieces are laid like cut paper:
each casts a soft ambient shadow and a tight contact shadow, and carries a lit
top-left edge, so stacked pieces read as real layers.
"""
import math
import random
import cv2
import numpy as np

HERE = '/tmp/claude-0/s/896510294742/scratchpad/launch/flora/'

# ---------------------------------------------------------------- palette
HEX = {
    'cream': '#FFF8F5', 'pearl': '#FAF3EE', 'bone': '#F1E9E2', 'mist': '#C9C0B9',
    'stone': '#6B5F58', 'charcoal': '#3A322E', 'ink': '#1A1614', 'white': '#FFFFFF',
    'sage': '#99B4AF', 'sage50': '#EEF3F2', 'sage100': '#D6E1DE', 'sage200': '#B8CBC6',
    'sage700': '#6B8884', 'sage900': '#3F524F',
    'blush': '#FFBDA8', 'blush50': '#FFF1EC', 'blush100': '#FFE0D5', 'blush200': '#FFCFC0',
    'blush700': '#D88E78', 'blush900': '#8C5343',
}


def rgb(c):
    if isinstance(c, (tuple, list, np.ndarray)):
        return np.array(c, np.float32)
    h = HEX.get(c, c).lstrip('#')
    return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)], np.float32)


def mix(c1, c2, t):
    return rgb(c1) * (1 - t) + rgb(c2) * t


# ---------------------------------------------------------------- motifs
class Motif:
    """A float mask with an anchor (pivot) and an axis angle (deg, the direction
    from anchor toward the motif's 'tip'). Placing at angle A rotates the motif
    so its axis points along A (0 = right, 90 = down)."""

    def __init__(self, mask, anchor, axis, length):
        self.m = mask.astype(np.float32)
        self.anchor = np.array(anchor, np.float32)
        self.axis = axis
        self.length = length  # reference length in mask px (anchor to tip)


def _crop(mask, pad=8):
    ys, xs = np.where(mask > 0.02)
    x0, x1, y0, y1 = xs.min() - pad, xs.max() + pad, ys.min() - pad, ys.max() + pad
    x0, y0 = max(0, x0), max(0, y0)
    return mask[y0:y1 + 1, x0:x1 + 1], (x0, y0)


def _load_glyph():
    g = cv2.imread(HERE + 'glyph_mask.png', 0).astype(np.float32) / 255.0
    n, lab, stats, cent = cv2.connectedComponentsWithStats((g > 0.5).astype(np.uint8), 8)
    comps = {}
    for i in range(1, n):
        m = np.where(lab == i, g, 0)
        # keep anti-aliased fringe: dilate label and take glyph alpha within
        k = cv2.dilate((lab == i).astype(np.uint8), np.ones((5, 5), np.uint8))
        comps[i] = g * k
    return g, comps, stats


G, COMPS, STATS = _load_glyph()
# component ids from inspection: 1 tall petal, 2 left petal, 3 right petal, 5 low petal, 4 stem+leaves
STEM = COMPS[4]
ys, xs = np.where(STEM > 0.5)
top = ys < ys.min() + 120
CALYX = np.array([xs[top].mean(), ys[top].mean()])
bot = ys > ys.max() - 30
STEM_END = np.array([xs[bot].mean(), ys[bot].mean()])


def _petal_motif(cid):
    m = COMPS[cid]
    ys, xs = np.where(m > 0.5)
    pts = np.stack([xs, ys], 1).astype(np.float32)
    d = np.linalg.norm(pts - CALYX, axis=1)
    base = pts[d.argmin()]
    tipd = np.linalg.norm(pts - base, axis=1)
    tip = pts[tipd.argmax()]
    crop, (x0, y0) = _crop(m, 12)
    base = base - [x0, y0]
    tip = tip - [x0, y0]
    ang = math.degrees(math.atan2(tip[1] - base[1], tip[0] - base[0]))
    return Motif(crop, base, ang, float(np.linalg.norm(tip - base)))


PETALS = {k: _petal_motif(k) for k in (1, 2, 3, 5)}

# whole glyph, anchored at the stem end, axis toward the calyx
_gcrop, (_gx, _gy) = _crop(G, 12)
GLYPH = Motif(_gcrop, STEM_END - [_gx, _gy],
              math.degrees(math.atan2(CALYX[1] - STEM_END[1], CALYX[0] - STEM_END[0])),
              float(np.linalg.norm(CALYX - STEM_END)))
# bloom only (four petals), anchored at the calyx, axis up the tall petal
_bl = COMPS[1] + COMPS[2] + COMPS[3] + COMPS[5]
_bcrop, (_bx, _by) = _crop(np.clip(_bl, 0, 1), 12)
_bys, _bxs = np.where(_bl > 0.5)
_bc = np.array([_bxs.mean(), _bys.mean()])
BLOOM = Motif(_bcrop, CALYX - [_bx, _by],
              math.degrees(math.atan2(_bc[1] - CALYX[1], _bc[0] - CALYX[0])),
              float(np.linalg.norm(_bc - CALYX)) * 2)


def _poly_mask(pts, w, h, ss=4):
    """Anti-aliased polygon mask via supersampling."""
    big = np.zeros((h * ss, w * ss), np.uint8)
    p = (np.array(pts) * ss).astype(np.int32)
    cv2.fillPoly(big, [p], 255, lineType=cv2.LINE_AA)
    return cv2.resize(big, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0


def _bez(p0, p1, p2, p3, n=60):
    t = np.linspace(0, 1, n)[:, None]
    return ((1 - t) ** 3) * p0 + 3 * ((1 - t) ** 2) * t * p1 + 3 * (1 - t) * t * t * p2 + t ** 3 * p3


def leaf(L=400, W=0.22, bend=0.12, tipcurl=0.0):
    """Lanceolate leaf like the glyph's: base at left, tip at right."""
    w = W * L
    b = bend * L
    p0 = np.array([0, 0.0])
    p3 = np.array([L, -b + tipcurl * L])
    up = _bez(p0, np.array([L * .25, -w * 1.25 - b * .2]), np.array([L * .7, -w * .9 - b]), p3)
    lo = _bez(p3, np.array([L * .72, w * .55 - b * .9]), np.array([L * .28, w * 1.1 - b * .1]), p0)
    pts = np.concatenate([up, lo])
    pad = 10
    mn = pts.min(0) - pad
    pts2 = pts - mn
    wh = (pts2.max(0) + pad).astype(int)
    m = _poly_mask(pts2, wh[0], wh[1])
    return Motif(m, -mn, math.degrees(math.atan2(p3[1], p3[0])), float(np.linalg.norm(p3)))


def blossom(R=200, petals=5, petal_r=0.42, hole=0.0, wobble=0.0, seed=0):
    """Round-petalled blossom: overlapping discs on a ring; optional centre hole."""
    rnd = random.Random(seed)
    S = int(R * 2.4)
    c = S / 2
    ss = 3
    big = np.zeros((S * ss, S * ss), np.uint8)
    for i in range(petals):
        a = 2 * math.pi * i / petals - math.pi / 2
        rr = R * (0.58 + rnd.uniform(-wobble, wobble))
        px, py = c + math.cos(a) * rr, c + math.sin(a) * rr
        ax = R * petal_r * (1 + rnd.uniform(-wobble, wobble))
        cv2.ellipse(big, (int(px * ss), int(py * ss)), (int(ax * ss * 1.08), int(ax * ss)), math.degrees(a), 0, 360, 255, -1, cv2.LINE_AA)
    cv2.circle(big, (int(c * ss), int(c * ss)), int(R * .45 * ss), 255, -1, cv2.LINE_AA)
    if hole > 0:
        cv2.circle(big, (int(c * ss), int(c * ss)), int(R * hole * ss), 0, -1, cv2.LINE_AA)
    m = cv2.resize(big, (S, S), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
    return Motif(m, (c, c), -90, R)


def disc(R=40):
    S = int(R * 2 + 12)
    ss = 4
    big = np.zeros((S * ss, S * ss), np.uint8)
    cv2.circle(big, (S * ss // 2, S * ss // 2), R * ss, 255, -1, cv2.LINE_AA)
    m = cv2.resize(big, (S, S), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
    return Motif(m, (S / 2, S / 2), -90, R)


def stem_curve(pts, width=6):
    """A drawn stem (thick polyline) as a motif anchored at its first point."""
    pts = np.array(pts, np.float32)
    pad = width + 10
    mn = pts.min(0) - pad
    p2 = pts - mn
    wh = (p2.max(0) + pad).astype(int)
    ss = 3
    big = np.zeros((wh[1] * ss, wh[0] * ss), np.uint8)
    cv2.polylines(big, [(p2 * ss).astype(np.int32)], False, 255, int(width * ss), cv2.LINE_AA)
    m = cv2.resize(big, (wh[0], wh[1]), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
    return Motif(m, -mn, 0, 1.0)


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg=None, scale=1.5, shade='#000000', light=1.0):
        self.s = scale
        self.w, self.h = w, h
        self.W, self.H = int(round(w * scale)), int(round(h * scale))
        self.P = np.zeros((self.H, self.W, 3), np.float32)
        self.A = np.zeros((self.H, self.W), np.float32)
        if bg is not None:
            self.P[:] = rgb(bg)
            self.A[:] = 1
        self.shade = rgb(shade)
        self.light = light

    # low-level: composite a straight colour with alpha patch at (x0,y0)
    def _over(self, color, a, x0, y0):
        H, W = a.shape
        X0, Y0 = max(0, x0), max(0, y0)
        X1, Y1 = min(self.W, x0 + W), min(self.H, y0 + H)
        if X1 <= X0 or Y1 <= Y0:
            return
        aa = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
        P = self.P[Y0:Y1, X0:X1]
        A = self.A[Y0:Y1, X0:X1]
        if color.ndim == 1:
            P *= (1 - aa)[..., None]
            P += color[None, None, :] * aa[..., None]
        else:
            cc = color[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
            P *= (1 - aa)[..., None]
            P += cc * aa[..., None]
        A *= (1 - aa)
        A += aa

    def place(self, mo, x, y, size, angle=None, color='cream', flip=False, lift=1.0,
              shadow=True, edge=True, opacity=1.0, rot=0.0):
        """Place motif `mo` with its anchor at (x,y) (1x px). `size` = anchor-to-tip
        length in 1x px. `angle` = direction the axis points (deg). `rot` adds a
        free rotation when angle is None. `lift` scales the shadow (height above
        the paper below)."""
        s = self.s
        k = size * s / mo.length
        ang = (angle if angle is not None else mo.axis + rot)
        m = mo.m
        anc = mo.anchor.copy()
        if flip:
            m = m[:, ::-1]
            anc = np.array([m.shape[1] - 1 - anc[0], anc[1]], np.float32)
            axis = 180 - mo.axis
        else:
            axis = mo.axis
        theta = math.radians(ang - axis)
        c, si = math.cos(theta) * k, math.sin(theta) * k
        # forward map: p' = R*k*(p - anc) + (X,Y)
        X, Y = x * s, y * s
        h, w = m.shape
        corners = np.array([[0, 0], [w, 0], [0, h], [w, h]], np.float32) - anc
        tc = np.stack([c * corners[:, 0] - si * corners[:, 1], si * corners[:, 0] + c * corners[:, 1]], 1)
        pad = int((14 * lift + 6) * s * 2) + 4
        x0 = int(math.floor(tc[:, 0].min() + X)) - pad
        y0 = int(math.floor(tc[:, 1].min() + Y)) - pad
        x1 = int(math.ceil(tc[:, 0].max() + X)) + pad
        y1 = int(math.ceil(tc[:, 1].max() + Y)) + pad
        if x1 < 0 or y1 < 0 or x0 > self.W or y0 > self.H:
            return
        M = np.array([[c, -si, X - x0 - (c * anc[0] - si * anc[1])],
                      [si, c, Y - y0 - (si * anc[0] + c * anc[1])]], np.float32)
        a = cv2.warpAffine(m, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderValue=0)
        a = np.clip(a, 0, 1) * opacity
        if shadow:
            # ambient shadow
            sig = 7.5 * lift * s
            dx, dy = 2.5 * lift * s, 7 * lift * s
            sh = cv2.GaussianBlur(a, (0, 0), sig)
            sh = np.roll(np.roll(sh, int(round(dy)), 0), int(round(dx)), 1) * 0.30 * self.light
            self._over(self.shade, sh, x0, y0)
            # contact shadow
            sh2 = cv2.GaussianBlur(a, (0, 0), 1.6 * s)
            sh2 = np.roll(np.roll(sh2, int(round(1.6 * s)), 0), int(round(0.6 * s)), 1) * 0.32 * self.light
            self._over(self.shade, sh2, x0, y0)
        col = rgb(color)
        self._over(col, a, x0, y0)
        if edge:
            e = max(1, int(round(1.3 * s)))
            tl = np.clip(a - np.roll(np.roll(a, e, 0), e, 1), 0, 1)   # inside, neighbour up-left outside
            br = np.clip(a - np.roll(np.roll(a, -e, 0), -e, 1), 0, 1)  # inside, neighbour down-right outside
            self._over(mix(col, 'white', 1.0), tl * 0.38, x0, y0)
            self._over(mix(col, self.shade, 1.0), br * 0.16, x0, y0)

    def rect(self, x, y, w, h, color, lift=0.0):
        """A flat paper rectangle (1x px)."""
        s = self.s
        m = np.ones((int(h * s), int(w * s)), np.float32)
        mo = Motif(m, (0, 0), 0, float(w * s))
        self.place(mo, x, y, w, angle=0, color=color, lift=lift, shadow=lift > 0, edge=lift > 0)

    def grain(self, amount=0.012, blur=1.2, seed=7):
        rng = np.random.default_rng(seed)
        n = rng.standard_normal((self.H, self.W)).astype(np.float32)
        n = cv2.GaussianBlur(n, (0, 0), blur)
        n /= n.std() + 1e-6
        self.P += (n * amount)[..., None] * self.A[..., None]

    def save(self, path, quality=88, out_scale=None):
        A = np.clip(self.A, 0, 1)
        C = np.where(A[..., None] > 1e-4, self.P / np.maximum(A[..., None], 1e-4), 0)
        C = np.clip(C, 0, 1)
        img = (C[..., ::-1] * 255 + 0.5).astype(np.uint8)
        if path.endswith('.jpg'):
            if out_scale:
                img = cv2.resize(img, (int(self.w * out_scale), int(self.h * out_scale)), interpolation=cv2.INTER_AREA)
            cv2.imwrite(path, img, [cv2.IMWRITE_JPEG_QUALITY, quality, cv2.IMWRITE_JPEG_PROGRESSIVE, 1])
        else:
            a8 = (A * 255 + 0.5).astype(np.uint8)
            rgba = np.dstack([img, a8])
            if out_scale:
                rgba = cv2.resize(rgba, (int(self.w * out_scale), int(self.h * out_scale)), interpolation=cv2.INTER_AREA)
            if path.endswith('.webp'):
                cv2.imwrite(path, rgba, [cv2.IMWRITE_WEBP_QUALITY, quality])
            else:
                cv2.imwrite(path, rgba, [cv2.IMWRITE_PNG_COMPRESSION, 9])


# ---------------------------------------------------------------- compound pieces
LEAVES = [leaf(400, 0.20, 0.10), leaf(400, 0.26, 0.16), leaf(400, 0.17, 0.05), leaf(400, 0.23, -0.08)]
BLOSSOMS = [blossom(200, 5, 0.42, 0, 0.06, s) for s in range(4)]
BLOSSOM6 = [blossom(200, 6, 0.38, 0, 0.05, 10 + s) for s in range(3)]
DOT = disc(60)


def rosette(cv, x, y, r, c_out, c_in, c_mid, rot=0.0, lift=1.0, petals=6, petal_ids=(2, 3, 5)):
    """A full flower built from the glyph's own petals, set radially in two rings."""
    rnd = random.Random(int(x * 7 + y * 13))
    for i in range(petals):
        a = rot + 360 * i / petals + rnd.uniform(-6, 6)
        p = PETALS[petal_ids[i % len(petal_ids)]]
        cv.place(p, x, y, r * rnd.uniform(0.92, 1.06), angle=a, color=c_out, lift=lift, flip=i % 2 == 1)
    for i in range(petals - 1):
        a = rot + 180 / petals + 360 * i / (petals - 1) + rnd.uniform(-8, 8)
        p = PETALS[petal_ids[(i + 1) % len(petal_ids)]]
        cv.place(p, x, y, r * 0.62 * rnd.uniform(0.92, 1.06), angle=a, color=c_in, lift=lift * 0.8, flip=i % 2 == 0)
    cv.place(DOT, x, y, r * 0.20, angle=-90, color=c_mid, lift=lift * 0.6)


def five(cv, x, y, r, c, c_mid, rot=0.0, lift=0.8, kind=0):
    """A small round five-petal blossom with a centre."""
    mo = BLOSSOMS[kind % len(BLOSSOMS)] if kind < 10 else BLOSSOM6[kind % len(BLOSSOM6)]
    cv.place(mo, x, y, r, rot=rot, color=c, lift=lift)
    cv.place(DOT, x, y, r * 0.30, angle=-90, color=c_mid, lift=lift * 0.5)
