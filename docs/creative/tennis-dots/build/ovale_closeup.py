# Ovale close-up, second version (5 Dec). The owner rejected the first close-up (masters2/ovale_M2.png: a strand that
# crosses itself and hangs down in a Y). masters2/ovale_M3.png is Higgsfield job 0289436f (gpt_image_2_6, 2 credits):
# the Emerald Carre close-up (aditya-bracelets/exports/emerald-carre-bracelet-04.jpg) with only the stones changed to
# the navy ovals of masters2/ovale_H2.png, one straight diagonal run. Measured on the sharp stones, each oval is about
# 1.35 times longer across the band than along it once the camera's squash (1.10 on the Carre squares) is taken out, so
# the ovals sit across the band as on the packs. Red and green are recoloured from it at no cost, with the blur fix.
import os, sys, shutil
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path.insert(0, H)
import recolour as RR, ovale_defocus as OD, build as B
NAVY = {"lo": 262, "hi": 318, "cmin": 6, "dark": True}
T = {"red": dict(L=33, C=54, hue=18, k_lo=1.4, k_hi=1.3), "green": dict(L=34, C=40, hue=145, k_lo=1.3, k_hi=1.2)}
shutil.copy("masters2/ovale_M3.png", "ovale/navy_M.png")
for c, tg in T.items():
    RR.recolour("masters2/ovale_M3.png", NAVY, tg, frame="M").save(f"ovale/{c}_M.png")
    OD.fix(f"ovale/{c}_M.png", "ovale/navy_M.png", f"ovale/{c}_M.png")
EXP = os.path.join(H, "..", "exports")
for c, handle in (("navy", "navy-ovale-bracelet"), ("red", "rouge-ovale-bracelet"), ("green", "verdant-ovale-bracelet")):
    from PIL import Image
    B.tall(Image.open(f"ovale/{c}_M.png").convert("RGB")).save(f"{EXP}/{handle}-04.jpg", quality=93, subsampling=0)
    print(handle, Image.open(f"{EXP}/{handle}-04.jpg").size)
