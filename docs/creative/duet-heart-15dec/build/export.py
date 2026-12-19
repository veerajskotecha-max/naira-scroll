# Listing exports, 15 Dec 2026: 1288x1600 JPEG, quality 92, 4:4:4, progressive (house size, as tennis-dots and albyluxe-7nov).
# Crops only, no retouching. Packshots and macros come from Nano Banana Pro (1856x2304, the same 0.805 shape): straight resize.
# Worn photos come from gpt_image_2_6 (1792x2240): resize to 1288 wide, then drop the bottom rows to 1600, so the frame still starts at
# the upper lip (all worn frames begin at the lip, no nose; checked one by one).
# Heart chain 03 was cropped by hand in the session (from y 200 of 2240, the upper lip, 1642 wide centred); see jobs_log.md.
# Usage: export.py SRC_DIR   (SRC_DIR holds the downloaded generations, named as in FILES)
import os, sys
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(H), "exports")
ORDER = ["emerald", "sapphire", "citrine", "olive"]          # listing order, as the Shopify media were made on 31 Oct
SHOTS = ["H", "W1", "W2", "M"]                               # packshot, worn 1, worn 2, macro
FILES = {  # colour_shot -> (downloaded file, job id)
  "emerald_H": ("em_H1.png", "e0552a9e"), "emerald_W1": ("em_W1a.png", "f6e53474"), "emerald_W2": ("em_W2.png", "a1f681e0"),
  "emerald_M": ("em_M1.png", "984d06cc"),
  "sapphire_H": ("sa_Hc.png", "aebd1955"), "sapphire_W1": ("sa_W1r.png", "cf9e841b"), "sapphire_W2": ("sa_W2.png", "9011c1c6"),
  "sapphire_M": ("sa_Mc.png", "e90c5496"),
  "citrine_H": ("ci_H1.png", "af5f3dd2"),
  # 16 Dec: the first citrine worn frames (8f9ab5d5, 8f3a9d00) and macro (c2b762a9) set the pears the wrong way (see jobs_log.md, Batch 7).
  # Worn 2 is now ac3af70d (head to tail, the real ring's handedness), the macro 9758a767; worn 1 has no frame that passes, so
  # oval-duet-ring-10 is dropped and Shopify media 10 removed.
  "citrine_W2": ("ci_W2f.png", "ac3af70d"), "citrine_M": ("ci_Ms4.png", "9758a767"),
  "olive_H": ("ol_H3.png", "606b9240"), "olive_W1": ("ol_W1.png", "f4d1bb8d"), "olive_W2": ("ol_W2.png", "f24f4827"),
  "olive_M": ("ol_Mt.png", "a1879021"),
  "TTHS_M": ("tths_Mg.png", "7b495937"),
}

def export(src, dst):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if (w, h) == (1792, 2240):                               # gpt worn frame: keep the top (the lip line), trim the bottom
        im = im.resize((1288, round(h * 1288 / w)), Image.LANCZOS).crop((0, 0, 1288, 1600))
    else:                                                    # nano 1856x2304 (0.8056) to 1288x1600 (0.805): straight resize
        im = im.resize((1288, 1600), Image.LANCZOS)
    im.save(dst, quality=92, optimize=True, progressive=True, subsampling=0)
    return dst

if __name__ == "__main__":
    src_dir = sys.argv[1]; only = sys.argv[2].split(",") if len(sys.argv) > 2 else None
    n = 0
    for c in ORDER:
        for s in SHOTS:
            n += 1; k = f"{c}_{s}"
            if only and k not in only: continue
            if k not in FILES: continue
            f, j = FILES[k]; p = os.path.join(src_dir, f)
            if not os.path.exists(p): print("missing", k, f); continue
            print(export(p, os.path.join(OUT, f"oval-duet-ring-{n:02d}.jpg")), k, j)
    if not only or "TTHS_M" in only:
        p = os.path.join(src_dir, FILES["TTHS_M"][0])
        if os.path.exists(p): print(export(p, os.path.join(OUT, "two-tone-heart-snake-chain-04.jpg")), "TTHS_M", FILES["TTHS_M"][1])
