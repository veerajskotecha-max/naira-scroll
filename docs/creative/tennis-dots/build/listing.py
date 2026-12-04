# The owner's dotted bracelet packs (4 Dec 2026): 26 packs across five supplier photos, measured by two independent
# measurers (scratch results summarised in ../README.md). Packs marked 27 are Rs 1,299, 22 are Rs 1,199, 19 are Rs 1,099.
# 12 pieces each, except where the pack itself says fewer (318 "11PCS", 335 "7PCS", 336 "6PCS"). Colours already listed
# get +12 on the existing listing (RESTOCK); everything else is a new DRAFT, one listing per colour.
# Usage: python3 -I listing.py -> ../shopify/listing.json
import json, os
H = os.path.dirname(os.path.abspath(__file__))
RESTOCK = [
 {"pack": "A2", "product": "gid://shopify/Product/10353404969122", "title": "Emerald Carré Bracelet", "sku": "ADT03", "add": 12,
  "why": "square stones, 38 to 39 per bracelet, about 4 mm: the same line (Aditya's earlier photo of it counts 37)"},
 {"pack": "D6", "product": "gid://shopify/Product/10353413259426", "title": "Midnight Rivière Bracelet", "sku": "ADT05", "add": 12,
  "why": "round navy, about 4 mm (pitch 3.8 to 4.3 mm), touching, gold tone: the same line"},
 {"pack": "B1", "product": "gid://shopify/Product/10353405001890", "title": "Rivière Classique Bracelet", "sku": "ADT04", "add": 12, "price": 1299,
  "why": "clear stones in the marked 27 round line (about 3.5 mm, box clasp); the listing is an unpriced draft, so it also gets the 27 price"},
]
# family: R35 round about 3.5 mm, box clasp (the Rivière Classique line); R40 round about 4 mm (the Midnight line);
# F30 fine round about 3 mm (the Aquarelle size); OV spaced ovals; TW twisted; CH chain with small stones
FAM = {
 "R35": {"stone": "round brilliant cut", "mm": "3.5", "setting": "Individual {m} four claw cups linked directly to one another", "closure": "Box clasp",
         "intro": "A tennis bracelet of round brilliant cut {w} cubic zirconia of about 3.5mm, each stone in its own {m} four claw cup and linked straight into the next, closed with a slim box clasp."},
 "R40": {"stone": "round brilliant cut", "mm": "4", "setting": "Individual {m} four claw cups linked directly to one another", "closure": "Fold over clasp",
         "intro": "A tennis bracelet of round brilliant cut {w} cubic zirconia of about 4mm, each stone in its own {m} four claw cup and linked edge to edge."},
 "F30": {"stone": "round brilliant cut", "mm": "3", "setting": "Individual {m} claw cups linked directly to one another", "closure": "Fold over clasp",
         "intro": "A fine tennis bracelet of small round brilliant cut {w} cubic zirconia of about 3mm, each stone in its own {m} claw cup and linked straight into the next."},
 "OV": {"stone": "oval cut", "mm": "5 x 4", "setting": "Each oval set crosswise in a {m} frame, spaced along the line with short links between", "closure": "Box clasp",
        "intro": "A tennis bracelet of oval cut {w} cubic zirconia of about 5mm by 4mm, each stone set crosswise in its own {m} frame and spaced along the line with short links between, about 25 stones in all."},
 "TW": {"stone": "small", "mm": None, "setting": "A twisted {m} line set with small {w} stones", "closure": "Box clasp",
        "intro": "A {m} bracelet twisted like a rope and set along its length with small {w} cubic zirconia, so the line catches the light in a turning pattern."},
 "CH": {"stone": "small round", "mm": None, "setting": "Small clear stones set at intervals along a fine {m} chain", "closure": "Box clasp",
        "intro": "A fine {m} chain set at intervals with small round clear cubic zirconia, so the light falls along it in small points."},
}
D = [  # key, pack(s), family, title, handle, sku, metal, colour words, price, units, note, photo source, tip
 ("pink35", "A3, B4", "R35", "Pink Rivière Classique Bracelet", "pink-riviere-classique-bracelet", "ADT50-PK", "gold", "soft pink", 1299, 12, None, "rc", "Wear it with ivory, blush or grey for a quiet line of colour."),
 ("navy35", "B5", "R35", "Navy Rivière Classique Bracelet", "navy-riviere-classique-bracelet", "ADT50-NV", "gold", "deep navy blue", 1299, 12, None, "rc", "Wear it with white or denim, where the navy reads almost black until it catches the light."),
 ("rouge35", "B6", "R35", "Rouge Rivière Classique Bracelet", "rouge-riviere-classique-bracelet", "ADT50-RG", "gold", "deep red", 1299, 12, None, "rc", "Wear it alone against black or cream, as the one strong note of colour."),
 ("amethyst35", "B2", "R35", "Amethyst Rivière Classique Bracelet", "amethyst-riviere-classique-bracelet", "ADT50-AM", "gold", "violet purple", 1299, 12, "Purple cubic zirconia, not amethyst", "rc", "Stack it with a clear line bracelet so the purple sits beside a row of light."),
 ("confetti35", "B3 (318, 11PCS)", "R35", "Confetti Rivière Bracelet", "confetti-riviere-bracelet", "ADT50-MC", "gold", "multicolour", 1299, 11, None, "rc-multi", "Wear it with plain white or denim and let the colours do the work."),
 ("confetti35sv", "A1", "R35", "Confetti Rivière Bracelet — Silver", "confetti-riviere-bracelet-silver", "ADT50-MC-SV", "silver", "multicolour", 1299, 12, None, "rc-multi-silver", "Wear it with a silver tone watch or rings so the colours stay cool and bright."),
 ("crystal40", "D5", "R40", "Crystal Rivière Bracelet", "crystal-riviere-bracelet", "ADT05-CL", "gold", "clear", 1199, 12, None, "clear4", "Wear it every day, alone or stacked beside a watch."),
 ("verdantoval", "C1", "OV", "Verdant Ovale Bracelet", "verdant-ovale-bracelet", "ADT51-GN", "gold", "deep green", 1199, 12, None, "pending", "Wear it with ivory or black so the green ovals stand out one by one."),
 ("rougeoval", "C2", "OV", "Rouge Ovale Bracelet", "rouge-ovale-bracelet", "ADT51-RG", "gold", "deep red", 1199, 12, None, "pending", "Wear it alone, as the one strong note of colour."),
 ("navyoval", "C4", "OV", "Navy Ovale Bracelet", "navy-ovale-bracelet", "ADT51-NV", "gold", "deep navy blue", 1199, 12, None, "pending", "Wear it with white, where the navy ovals read almost black."),
 ("rosechain", "C3 (6735 / 6795)", "CH", "Rosé Scatter Bracelet", "rose-scatter-bracelet", "ADT52", "rose gold", "clear", 1199, 12, None, "pending", "Wear it alone, or stack it with a fine gold tone chain."),
 ("noirtw", "D1", "TW", "Noir Torsade Bracelet", "noir-torsade-bracelet", "ADT53-NR", "gold", "black", 1199, 12, None, "pending", "Stack it beside a clear line bracelet for black against light."),
 ("bordeauxtw", "D2 (335, 7PCS)", "TW", "Bordeaux Torsade Bracelet", "bordeaux-torsade-bracelet", "ADT53-BX", "gold", "dark red", 1199, 7, None, "pending", "Wear it with cream or black for a deep, warm line of colour."),
 ("lilactw", "D3", "TW", "Lilac Torsade Bracelet", "lilac-torsade-bracelet", "ADT53-LV", "gold", "lilac", 1199, 12, None, "pending", "Wear it with white linen or soft pastels."),
 ("verdanttw", "D4", "TW", "Verdant Torsade Bracelet", "verdant-torsade-bracelet", "ADT53-GN", "gold", "deep green", 1199, 12, None, "pending", "Wear it with ivory or gold tone pieces for one strong note of green."),
 ("crystalfil_rose", "E1 (336, 6PCS)", "F30", "Crystal Filament Bracelet — Rose Tone", "crystal-filament-bracelet-rose-tone", "ADT54-CL-RS", "rose gold", "clear", 1099, 6, None, "aq-white-rose", "Wear it alone for a soft line of light, or stack it with a rose tone ring."),
 ("crystalfil", "E2", "F30", "Crystal Filament Bracelet", "crystal-filament-bracelet", "ADT54-CL", "gold", "clear", 1099, 12, None, "aq-white", "Wear it every day, alone or stacked with a colour beside it."),
 ("crystalfil_sv", "E3", "F30", "Crystal Filament Bracelet — Silver", "crystal-filament-bracelet-silver", "ADT54-CL-SV", "silver", "clear", 1099, 12, None, "aq-white-silver", "Wear it with a watch or silver tone rings, where the cool metal keeps the stones bright."),
 ("rougefil", "E4", "F30", "Rouge Filament Bracelet", "rouge-filament-bracelet", "ADT54-RG", "gold", "deep red", 1099, 12, None, "aq-lav", "Stack two together, or wear it alone as a fine line of red."),
 ("verdantfil", "E5", "F30", "Verdant Filament Bracelet", "verdant-filament-bracelet", "ADT54-GN", "gold", "deep green", 1099, 12, None, "aq-lav", "Stack it with a clear line bracelet, or wear it alone as a fine line of green."),
 ("noirfil_sv", "E6", "F30", "Noir Filament Bracelet — Silver", "noir-filament-bracelet-silver", "ADT54-NR-SV", "silver", "black", 1099, 12, None, "aq-lav-silver", "Stack it beside a clear silver tone line for black against light."),
 ("lilacfil_sv", "E7", "F30", "Lilac Filament Bracelet — Silver", "lilac-filament-bracelet-silver", "ADT54-LV-SV", "silver", "lilac purple", 1099, 12, None, "aq-lav-silver", "Wear it with grey, white or denim for a cool line of colour."),
]
MT = {"gold": "gold tone", "silver": "silver tone", "rose gold": "rose gold tone"}
out = []
for key, pack, fam, title, handle, sku, metal, words, price, units, note, src, tip in D:
    F = FAM[fam]; m = MT[metal]
    intro = F["intro"].format(w=words, m=m)
    stone = (f"{F['stone'].capitalize()} {words} cubic zirconia, approximately {F['mm']}mm each" if F["mm"] else
             f"{F['stone'].capitalize()} {words} cubic zirconia")
    if fam == "OV": stone = f"Oval cut {words} cubic zirconia, approximately 5mm x 4mm each, set crosswise"
    details = ["Length: Approximately 17.5cm", f"Stone: {stone}", f"Setting: {F['setting'].format(m=m, w=words)}",
               f"Closure: {F['closure']}"] + ([f"Stone note: {note}"] if note else []) + [f"Finish: Polished {m}"]
    size_note = {"R35": "Round stones about 3.5 mm.", "R40": "Round stones about 4 mm.", "F30": "Round stones about 3 mm.",
                 "OV": "Oval stones about 5 × 4 mm, set crosswise.", "TW": "Twisted line set with small stones.",
                 "CH": "Fine chain with small stones."}[fam] + " Measurements are approximate, give or take 1 mm."
    out.append({"key": key, "pack": pack, "family": fam, "title": title, "handle": handle, "sku": sku, "metal": metal, "words": words,
                "price": price, "units": units, "photo_source": src, "intro_body": intro, "tip": tip, "details": details,
                "size_note": size_note,
                "seo": f"{intro} {title} by Naira Petite."[:320]})
json.dump({"restock": RESTOCK, "drafts": out}, open(os.path.join(H, "../shopify/listing.json"), "w"), indent=1, ensure_ascii=False)
print(len(RESTOCK), "restocks,", len(out), "drafts,", sum(o["units"] for o in out) + sum(r["add"] for r in RESTOCK), "pieces")
for o in out: print(f"{o['sku']:12s} {o['price']} {o['units']:3d} {o['photo_source']:16s} {o['title']}")
