# The seven colours of the slim baguette bracelet (supplier label: 17.5 cm, stones 2.5*5 mm), one listing per colour as the
# owner asked (3 Dec 2026): 26 units each at Rs 1,299, created as DRAFTS. Copy and tags follow the Carré colour bracelets
# (../aditya-bracelets): plain care line, no plating or tarnish claims, no compare-at price.
# Usage: python3 -I listing.py -> ../shopify/listing.json
import json, os
H = os.path.dirname(os.path.abspath(__file__))
STONES = 47          # baguettes from end loop to clasp, counted on the supplier photos
C = [  # key, title, handle, sku, metal, stone words, intro, styling tip, stone note, close-up words
 ("amethyst", "Amethyst Baguette Bracelet", "amethyst-baguette-bracelet", "ADT12-AM", "gold", "violet purple",
  "Violet, cut in steps.", "Stack it with a clear line bracelet so the purple sits beside a row of light.",
  "Purple cubic zirconia, not amethyst", "violet purple baguettes"),
 ("navy", "Navy Baguette Bracelet", "navy-baguette-bracelet", "ADT12-NV", "gold", "deep navy blue",
  "Ink blue, cut in steps.", "Wear it with white or denim, where the navy reads almost black until it catches the light.",
  None, "deep navy blue baguettes"),
 ("pink", "Pink Baguette Bracelet", "pink-baguette-bracelet", "ADT12-PK", "gold", "soft pink",
  "Soft pink, cut in steps.", "Pair it with ivory, blush or grey for a quiet line of colour.",
  None, "soft pink baguettes"),
 ("rouge", "Rouge Baguette Bracelet", "rouge-baguette-bracelet", "ADT12-RG", "gold", "deep red",
  "Red, cut in steps.", "Wear it alone against black or cream, as the one strong note of colour.",
  None, "deep red baguettes"),
 ("noir", "Noir Baguette Bracelet", "noir-baguette-bracelet", "ADT12-NR", "gold", "black",
  "Black, cut in steps.", "Stack it beside a clear line bracelet for black against light.",
  None, "black baguettes"),
 ("crystal", "Crystal Baguette Bracelet", "crystal-baguette-bracelet", "ADT12-CL", "gold", "clear",
  "Clear light, cut in steps.", "Wear it every day, alone or stacked with a colour beside it.",
  None, "clear baguettes"),
 ("crystal-silver", "Crystal Baguette Bracelet — Silver", "crystal-baguette-bracelet-silver", "ADT12-CL-SV", "silver", "clear",
  "Clear light, cut in steps, in silver tone.", "Wear it with a watch or silver tone rings, where the cool metal keeps the stones bright.",
  None, "clear baguettes"),
]
out = []
for key, title, handle, sku, metal, words, intro, tip, note, mac in C:
    m = f"{metal} tone"
    body = (f"{intro} A slim tennis bracelet of baguette cut {words} cubic zirconia, each stone about 5mm by 2.5mm and set crosswise like the "
            f"rungs of a ladder, so about {STONES} stones run edge to edge in one fine band about 5mm wide. Each sits in its own {m} "
            f"setting with a claw at every corner, and the line closes with a fold over clasp."
            + (" The stones are purple cubic zirconia rather than amethyst." if key == "amethyst" else ""))
    details = ["Length: Approximately 17.5cm",
               f"Stone: Baguette cut {words} cubic zirconia, approximately 5mm x 2.5mm each, set crosswise",
               f"Band: Approximately 5mm wide, about {STONES} stones",
               f"Setting: {m.capitalize()} box settings with a claw at each corner, linked edge to edge",
               "Closure: Fold over clasp"] + ([f"Stone note: {note}"] if note else []) + [f"Finish: Polished {m}"]
    out.append({"key": key, "title": title, "handle": handle, "sku": sku, "metal": metal, "price": 1299, "units": 26,
                "intro_body": body, "tip": tip, "details": details,
                "seo": f"A slim tennis bracelet of baguette cut {words} cubic zirconia, about 5mm by 2.5mm each, set crosswise in {m}. {title} by Naira Petite.",
                "images": [("01", "on a cream plaster block, the full piece"), ("02", "worn on the model"), ("03", "worn on the wrist, close"),
                           ("04", f"macro detail: crosswise {mac} in fine {m} claws")]})
json.dump(out, open(os.path.join(H, "../shopify/listing.json"), "w"), indent=1, ensure_ascii=False)
print(len(out), [o["title"] for o in out])
