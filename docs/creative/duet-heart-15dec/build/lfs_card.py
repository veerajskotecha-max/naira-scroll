# Lilac Flutter Studs size card, 16 Dec 2026: the house photo card (../../size-cards/build/cards.py, SGJ.photo), rebuilt on the new
# packshot (gpt edit 7b35d1f2 of the 7 Nov export, star flares removed), with the 15 mm bar under the left stud.
# Measured on the raw frame (1792x2240): left stud stones x 405-826, right 944-1373, both y 854-1269; the bar spans the left stud
# with its claws (402-830) and sits 43 px under it, as the 7 Nov card did. Figures from albyluxe-7nov/build/listings.json (L04).
# Usage: python3 -I -B lfs_card.py RAW_PACKSHOT.png
import importlib.util, os, sys
H = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("cards", os.path.join(H, "../../size-cards/build/cards.py"))
C = importlib.util.module_from_spec(s); s.loader.exec_module(C)
spec = {"path": sys.argv[1], "crop": [239, 560, 1300], "callouts": [["h", 402, 830, 1300, "15 mm", "below"]],
        "line": "About 15 mm across \u00b7 two 6 \u00d7 8.5 mm pears, two 4 \u00d7 8 mm marquise",
        "note": "Measurements are approximate, give or take 1 mm."}
dst = os.path.join(H, "../cards/lilac-flutter-studs-size-guide.jpg")
C.SGJ.photo("Lilac Flutter Studs", spec).convert("RGB").save(dst, quality=92); print(dst)
