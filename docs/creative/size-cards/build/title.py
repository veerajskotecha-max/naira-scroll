# The size cards' title line in Velista. 13 Dec: Velista has no em dash, en dash or middle dot, so titles such as
# "Noir Filament Bracelet — Silver" printed a missing-glyph box in their place (live and draft cards). Those three marks
# are now drawn by hand from the font's own hyphen: a dash is the hyphen's stroke stretched, at the hyphen's height,
# and the middle dot a round dot of the same weight. Every other character is the font's own glyph, as before.
from PIL import Image, ImageDraw, ImageFont
NOLIG = ["-liga", "-dlig", "-calt", "-swsh"]
MARKS = {"—": 0.62, "–": 0.42, "·": 0.30}   # width of each drawn mark, in ems

def draw(d, title, font_path, ink, xy=(800, 170), size=65, maxw=1320):
    t = title.upper(); runs, cur = [], ""
    for c in t:
        if c in MARKS:
            if cur: runs.append(("t", cur)); cur = ""
            runs.append(("m", c))
        else: cur += c
    if cur: runs.append(("t", cur))
    def width(tf): return sum(d.textlength(s, font=tf, features=NOLIG) if k == "t" else MARKS[s] * tf.size for k, s in runs)
    tf = ImageFont.truetype(font_path, size)
    while width(tf) > maxw: tf = ImageFont.truetype(font_path, tf.size - 2)
    x, y = xy[0] - width(tf) / 2, xy[1]
    m = Image.new("L", (tf.size * 2, tf.size * 3), 0); ImageDraw.Draw(m).text((tf.size // 2, tf.size * 1.5), "-", font=tf, fill=255, anchor="lm")
    b = m.getbbox(); hy0, hy1 = y + b[1] - tf.size * 1.5, y + b[3] - tf.size * 1.5   # the hyphen's own ink: its weight and height
    for k, s in runs:
        if k == "t":
            d.text((x, y), s, font=tf, fill=ink, anchor="lm", features=NOLIG); x += d.textlength(s, font=tf, features=NOLIG); continue
        w = MARKS[s] * tf.size
        if s == "·":
            r = (hy1 - hy0) * 0.8; cx, cy = x + w / 2, (hy0 + hy1) / 2
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ink)
        else:
            pad = tf.size * 0.10; d.rectangle((x + pad, hy0, x + w - pad, hy1 - 1), fill=ink)
        x += w
