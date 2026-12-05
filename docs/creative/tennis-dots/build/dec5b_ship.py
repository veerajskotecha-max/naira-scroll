# 5 Dec, second pass, after the owner's notes: the crossing Ovale close-up out, the Confetti is the square Carre build
# (16 cm with a 3 cm extender), and the silver tone photos had gold left on the clasp and the far side.
# Writes ../shopify/parts/07_dec5b.json: productSet for the two Confetti listings (new title, handle, copy, photos and
# card) and for Navy Ovale (its close-up added back as photo 4), fileUpdate in place for the other new photos, and
# redirects from the two old Confetti handles. Sources pinned to the commit below.
import json, os
SHA = "e6eeb7cedc85066de0ab570caa7f5375ab40bb1e"
RAW = f"https://raw.githubusercontent.com/veerajskotecha-max/naira-scroll/{SHA}/docs/creative/tennis-dots/"
CDN = "https://cdn.shopify.com/s/files/1/0680/9606/5698/files/"
CARE = ("<p><strong>Care</strong></p><p>Keep it dry and away from perfume and harsh chemicals. Wipe with a soft dry cloth and store "
        "it flat in its pouch.</p><p>You will receive your piece in a Naira Petite box.</p>")
def desc(tone, tip, title, handle):
    intro = (f"A tennis bracelet of square princess cut cubic zirconia of about 4mm in mixed colours, green, pink, yellow, blue, "
             f"violet and red, each stone in its own square {tone} tone four claw setting and linked edge to edge, closed with a "
             f"fold over clasp and a 3cm extender.")
    html = (f"<p>{intro}</p><p><strong>STYLING TIP:</strong> {tip}</p><p><strong>Details</strong></p><ul>\n"
            f"<li>Length: Approximately 16cm, plus a 3cm extender (adjusts from 16 to 19cm)</li>\n"
            f"<li>Stone: Square princess cut cubic zirconia in mixed colours, approximately 4mm each</li>\n"
            f"<li>Setting: Individual square {tone} tone four claw settings linked edge to edge</li>\n"
            f"<li>Closure: Fold over clasp with a 3cm extender</li>\n<li>Finish: Polished {tone} tone</li>\n</ul>"
            f"<p><img src=\"{CDN}{handle}-size-guide.jpg\" alt=\"Size guide — {title}\" width=\"420\"></p>" + CARE)
    seo = (f"A tennis bracelet of square princess cut cubic zirconia of about 4mm in mixed colours, in square {tone} tone four "
           f"claw settings, 16cm with a 3cm extender. {title} by Naira Petite.")
    return html, seo
def confetti(tone, title, handle, variant, sku, tip, frames):
    html, seo = desc(tone, tip, title, handle)
    alts = {"cover": f"{title} — on a cream plaster block, the full piece", "W1": f"{title} — worn on the model",
            "W2": f"{title} — worn on the wrist, close",
            "M": f"{title} — macro detail: square stones in mixed colours in square {tone} tone claw settings"}
    files = [{"originalSource": RAW + f"exports/{handle}-0{n}.jpg", "alt": alts[f], "contentType": "IMAGE"} for n, f in enumerate(frames, 1)]
    files.append({"originalSource": RAW + f"shopify/{handle}-size-guide.jpg", "filename": f"{handle}-size-guide.jpg",
                  "alt": f"Size guide — {title}", "contentType": "IMAGE"})
    return {"title": title, "handle": handle, "descriptionHtml": html, "status": "DRAFT",
            "seo": {"title": f"{title} — Bracelet | Naira Petite", "description": seo},
            "files": files, "productOptions": [{"name": "Title", "values": [{"name": "Default Title"}]}],
            "variants": [{"id": variant, "optionValues": [{"optionName": "Title", "name": "Default Title"}],
                          "file": {"originalSource": files[0]["originalSource"], "contentType": "IMAGE"}, "sku": sku, "price": "1299.00"}]}
P = "gid://shopify/Product/"; M = "gid://shopify/MediaImage/"
gold = confetti("gold", "Confetti Carré Bracelet", "confetti-carre-bracelet", "gid://shopify/ProductVariant/51081934930082", "ADT50-MC",
                "Wear it with plain white or denim and let the colours do the work.", ("cover", "W1", "W2", "M"))
silver = confetti("silver", "Confetti Carré Bracelet — Silver", "confetti-carre-bracelet-silver", "gid://shopify/ProductVariant/51081934962850",
                  "ADT50-MC-SV", "Wear it with a silver tone watch or rings so the colours stay cool and bright.", ("cover", "M"))
navy = {"files": [{"id": M + "47235273949346"}, {"id": M + "47235273982114"}, {"id": M + "47235274014882"},
                  {"originalSource": RAW + "exports/navy-ovale-bracelet-04.jpg", "contentType": "IMAGE",
                   "alt": "Navy Ovale Bracelet — macro detail: oval navy stones set across the band in gold tone claw frames"},
                  {"id": M + "47226162151586"}]}
upd = [{"id": M + "47235272507554", "originalSource": RAW + "exports/rouge-ovale-bracelet-04.jpg",
        "alt": "Rouge Ovale Bracelet — macro detail: oval deep red stones set across the band in gold tone claw frames"},
       {"id": M + "47233507754146", "originalSource": RAW + "exports/verdant-ovale-bracelet-04.jpg",
        "alt": "Verdant Ovale Bracelet — macro detail: oval deep green stones set across the band in gold tone claw frames"}]
for h, a, b in (("noir-filament-bracelet-silver", "47226172997794", "47226173030562"), ("lilac-filament-bracelet-silver", "47226173391010", "47226173423778"),
                ("crystal-filament-bracelet-silver", "47226164412578", "47226164445346"), ("crystal-filament-bracelet-rose-tone", "47226164150434", "47226164183202")):
    upd += [{"id": M + a, "originalSource": RAW + f"exports/{h}-01.jpg"}, {"id": M + b, "originalSource": RAW + f"exports/{h}-02.jpg"}]
SEL = "{ product { id handle title status mediaCount { count } variants(first: 1) { nodes { id sku price inventoryQuantity } } } userErrors { field message code } }"
q = ("mutation Dec5b($g: ProductSetInput!, $s: ProductSetInput!, $n: ProductSetInput!, $u: [FileUpdateInput!]!) {\n"
     f"  g: productSet(identifier: {{id: \"{P}10441820045474\"}}, input: $g, synchronous: true) {SEL}\n"
     f"  s: productSet(identifier: {{id: \"{P}10441820078242\"}}, input: $s, synchronous: true) {SEL}\n"
     f"  n: productSet(identifier: {{id: \"{P}10441820569762\"}}, input: $n, synchronous: true) {SEL}\n"
     "  u: fileUpdate(files: $u) { files { id fileStatus } userErrors { field message code } }\n"
     "  r1: urlRedirectCreate(urlRedirect: {path: \"/products/confetti-riviere-bracelet\", target: \"/products/confetti-carre-bracelet\"}) { urlRedirect { id path target } userErrors { field message } }\n"
     "  r2: urlRedirectCreate(urlRedirect: {path: \"/products/confetti-riviere-bracelet-silver\", target: \"/products/confetti-carre-bracelet-silver\"}) { urlRedirect { id path target } userErrors { field message } }\n}")
out = {"query": q, "variables": {"g": gold, "s": silver, "n": navy, "u": upd}}
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shopify", "parts", "07_dec5b.json")
json.dump(out, open(dst, "w"), ensure_ascii=False, indent=1); print(dst)
