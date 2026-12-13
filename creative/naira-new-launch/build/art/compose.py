"""Calmer artwork: one motif (the Naira flower in cut paper), one colourway, used in few places.
usage: python3 compose2.py [--scale 1.5] [--out DIR] names..."""
import sys, os, random
sys.path.insert(0, '/tmp/claude-0/s/896510294742/scratchpad/launch/v2')
from nflower import *

OUT = '/home/user/naira-scroll/.deck-build/img/flora/'
SAGE_SHADE = ('#2C3B39', 1.0)
CREAM_SHADE = ('#4A3A32', 0.8)
P_CREAM = ('cream', 'blush100', 'blush100', 'cream')      # pale bloom
P_BLUSH = ('blush200', 'blush', 'blush', 'blush200')     # blush bloom
P_SOFT = ('blush100', 'blush200', 'blush200', 'blush100')


def sage(scale):
    return Canvas(1920, 1080, 'sage', scale, shade=SAGE_SHADE[0], light=SAGE_SHADE[1])


def cream(scale):
    return Canvas(1920, 1080, 'cream', scale, shade=CREAM_SHADE[0], light=CREAM_SHADE[1])


def posy(cv, spec, cx=None):
    """spec: (bloom x, bloom y, L, lean, flip, stem, petals, lift). cx mirrors the group about x = cx."""
    for (x, y, L, lean, flip, stem, pet, lift) in spec:
        if cx is not None:
            x, lean, flip = 2 * cx - x, -lean, not flip
        flower_at(cv, x, y, L, lean, flip, stem=stem, petals=pet, lift=lift)


# the opener bouquet: a tall pale bloom, a blush bloom leaning out, a small one low
OPENER = [
    (1330, 330, 760, -14, False, 'sage700', P_CREAM, 1.0),
    (1690, 500, 620, 16, True, 'sage700', P_BLUSH, 1.12),
    (1120, 690, 430, -30, False, 'sage900', P_SOFT, 1.25),
]


def opener(seed, scale):
    cv = sage(scale)
    rnd = random.Random(seed)
    spec = [(x + rnd.uniform(-12, 12), y + rnd.uniform(-12, 12), L, lean + rnd.uniform(-3, 3), f, st, pe, li)
            for (x, y, L, lean, f, st, pe, li) in OPENER]
    posy(cv, spec)
    return cv


# the small posy between the two pieces on product pages (stems end above the text line)
DUO = [
    (935, 455, 220, -10, False, 'sage', P_BLUSH, 0.8),
    (1028, 500, 170, 18, True, 'sage700', P_SOFT, 0.9),
    (878, 555, 120, -26, False, 'sage700', P_CREAM, 1.0),
]


def bg_duo(var, scale):
    cv = cream(scale)
    posy(cv, DUO, cx=960 if var == 'b' else None)
    return cv


def shifted(spec, dx, dy):
    return [(x + dx, y + dy) + tuple(r) for (x, y, *r) in spec]


def bg_letter(scale):
    """The posy under the big 66, between the numeral and its caption."""
    cv = cream(scale)
    posy(cv, shifted(DUO, -620, 140))
    return cv


def bg_order(scale):
    """The posy under the To Order heading."""
    cv = cream(scale)
    posy(cv, shifted(DUO, -630, 200), cx=330)
    return cv


def bg_cover(scale):
    cv = sage(scale)
    posy(cv, [
        (1722, 262, 640, 10, True, 'sage700', P_CREAM, 1.0),
        (1730, 640, 520, 14, True, 'sage700', P_BLUSH, 1.12),
        (1010, 330, 420, -22, False, 'sage900', P_SOFT, 1.2),
    ])
    return cv


def bg_back(scale):
    cv = sage(scale)
    right = [
        (1560, 640, 520, -12, False, 'sage700', P_CREAM, 1.0),
        (1790, 720, 420, 14, True, 'sage700', P_BLUSH, 1.12),
        (1450, 860, 300, -28, False, 'sage900', P_SOFT, 1.25),
    ]
    posy(cv, right)
    posy(cv, right, cx=960)
    return cv


# On cream the bouquets take the posy's colourway: the pale bloom turns blush, blush turns soft,
# soft turns paper-white; the farthest stem is the lightest sage.
SWAP = {P_CREAM: P_BLUSH, P_BLUSH: P_SOFT, P_SOFT: P_CREAM}


def on_cream(spec):
    out = []
    for i, (x, y, L, lean, flip, stem, pet, lift) in enumerate(spec):
        stem = 'sage' if i == 0 else 'sage700'
        out.append((x, y, L, lean, flip, stem, SWAP[pet], lift))
    return out


COVER = [
    (1722, 262, 640, 10, True, 'sage700', P_CREAM, 1.0),
    (1730, 640, 520, 14, True, 'sage700', P_BLUSH, 1.12),
    (1010, 330, 420, -22, False, 'sage900', P_SOFT, 1.2),
]
BACK_R = [
    (1560, 640, 520, -12, False, 'sage700', P_CREAM, 1.0),
    (1790, 720, 420, 14, True, 'sage700', P_BLUSH, 1.12),
    (1450, 860, 300, -28, False, 'sage900', P_SOFT, 1.25),
]


def opener_cream(seed, scale):
    cv = cream(scale)
    rnd = random.Random(seed)
    spec = [(x + rnd.uniform(-12, 12), y + rnd.uniform(-12, 12), L, lean + rnd.uniform(-3, 3), f, st, pe, li)
            for (x, y, L, lean, f, st, pe, li) in OPENER]
    posy(cv, on_cream(spec))
    return cv


def cover_cream(scale):
    cv = cream(scale)
    posy(cv, on_cream(COVER))
    return cv


def back_cream(scale):
    cv = cream(scale)
    posy(cv, on_cream(BACK_R))
    posy(cv, on_cream(BACK_R), cx=960)
    return cv


TARGETS = {
    'op2-earrings': (lambda s: opener(1, s), 'jpg'), 'op2-rings': (lambda s: opener(2, s), 'jpg'),
    'op2-necklaces': (lambda s: opener(3, s), 'jpg'), 'op2-bracelets': (lambda s: opener(4, s), 'jpg'),
    'bg2-duo-a': (lambda s: bg_duo('a', s), 'jpg'), 'bg2-duo-b': (lambda s: bg_duo('b', s), 'jpg'),
    'bg2-cover': (bg_cover, 'jpg'), 'bg2-back': (bg_back, 'jpg'),
    'bg2-letter': (bg_letter, 'jpg'), 'bg2-order': (bg_order, 'jpg'),
    'op3-earrings': (lambda s: opener_cream(1, s), 'jpg'), 'op3-rings': (lambda s: opener_cream(2, s), 'jpg'),
    'op3-necklaces': (lambda s: opener_cream(3, s), 'jpg'), 'op3-bracelets': (lambda s: opener_cream(4, s), 'jpg'),
    'bg3-cover': (cover_cream, 'jpg'), 'bg3-back': (back_cream, 'jpg'),
}

if __name__ == '__main__':
    args = sys.argv[1:]
    scale, out, names, i = 1.5, OUT, [], 0
    while i < len(args):
        if args[i] == '--scale':
            scale = float(args[i + 1]); i += 2
        elif args[i] == '--out':
            out = args[i + 1]; i += 2
        else:
            names.append(args[i]); i += 1
    os.makedirs(out, exist_ok=True)
    for n in names or TARGETS:
        fn, ext = TARGETS[n]
        cv = fn(scale)
        cv.grain(0.004)
        cv.save(out + n + '.' + ext, 86)
        print('wrote', out + n + '.' + ext)
