# One productSet per draft (all stay DRAFT): the three Carré drafts get their new title, handle, SKU, copy and photos;
# the three Ovale drafts get their photos, keeping the size card they have. Variants are kept by id (stock unchanged).
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
SHA = sys.argv[1]; RAW = f"https://raw.githubusercontent.com/veerajskotecha-max/naira-scroll/{SHA}/docs/creative/tennis-dots"
CDN = "https://cdn.shopify.com/s/files/1/0680/9606/5698/files"
L = {p["key"]: p for p in json.load(open(os.path.join(H, "fix22.json")))}
IDS = {  # draft product, its variant, the Ovale size card media to keep
 "noircarre": ("gid://shopify/Product/10441820635298", "gid://shopify/ProductVariant/51081935847586", None),
 "bordeauxcarre": ("gid://shopify/Product/10441820995746", "gid://shopify/ProductVariant/51081936175266", None),
 "lilaccarre": ("gid://shopify/Product/10441821028514", "gid://shopify/ProductVariant/51081936208034", None),
 "verdantoval": ("gid://shopify/Product/10441820471458", "gid://shopify/ProductVariant/51081935716514", "gid://shopify/MediaImage/47226162086050"),
 "rougeoval": ("gid://shopify/Product/10441820536994", "gid://shopify/ProductVariant/51081935749282", "gid://shopify/MediaImage/47226162118818"),
 "navyoval": ("gid://shopify/Product/10441820569762", "gid://shopify/ProductVariant/51081935782050", "gid://shopify/MediaImage/47226162151586"),
}
OVAL_WORDS = {"verdantoval": "deep green", "rougeoval": "deep red", "navyoval": "deep navy blue"}
CARE = ("<p><strong>Care</strong></p><p>Keep it dry and away from perfume and harsh chemicals. Wipe with a soft dry cloth and "
        "store it flat in its pouch.</p><p>You will receive your piece in a Naira Petite box.</p>")
def carre_html(p):
    intro = (f"A tennis bracelet of square princess cut {p['words']} cubic zirconia of about 4mm, each stone in its own square "
             "gold tone four claw setting and linked edge to edge, so the line reads as one unbroken band of colour.")
    det = ["Length: Approximately 17.5cm", f"Stone: Square princess cut {p['words']} cubic zirconia, approximately 4mm each",
           "Setting: Individual square gold tone four claw settings linked edge to edge", "Closure: Fold over clasp",
           "Finish: Polished gold tone"]
    html = (f"<p>{intro}</p><p><strong>STYLING TIP:</strong> {p['tip']}</p><p><strong>Details</strong></p><ul>\n"
            + "".join(f"<li>{d}</li>\n" for d in det) + "</ul>"
            f"<p><img src=\"{CDN}/{p['handle']}-size-guide.jpg\" alt=\"Size guide — {p['title']}\" width=\"420\"></p>" + CARE)
    return intro, html
def files(p, key):
    t = p["title"]; h = p["handle"]
    macro = (f"square {p['words']} stones in square gold tone claw settings" if key.endswith("carre")
             else f"oval {OVAL_WORDS[key]} stones in gold tone claw frames")
    alts = [f"{t} — on a cream plaster block, the full piece", f"{t} — worn on the model", f"{t} — worn on the wrist, close",
            f"{t} — macro detail: {macro}"]
    fs = [{"originalSource": f"{RAW}/exports/{h}-0{i}.jpg", "alt": a, "contentType": "IMAGE"} for i, a in enumerate(alts, 1)]
    card = IDS[key][2]
    fs.append({"id": card} if card else {"originalSource": f"{RAW}/shopify/{h}-size-guide.jpg", "filename": f"{h}-size-guide.jpg",
                                          "alt": f"Size guide — {t}", "contentType": "IMAGE"})
    return fs
SEL = "{ product { id handle title status mediaCount { count } variants(first: 1) { nodes { id sku price inventoryQuantity } } } userErrors { field message code } }"
out = []
for key, p in L.items():
    pid, vid, _ = IDS[key]
    v = {"id": vid, "optionValues": [{"optionName": "Title", "name": "Default Title"}],
         "file": {"originalSource": f"{RAW}/exports/{p['handle']}-01.jpg", "contentType": "IMAGE"}}
    inp = {"files": files(p, key), "productOptions": [{"name": "Title", "values": [{"name": "Default Title"}]}], "variants": [v]}
    if key.endswith("carre"):
        intro, html = carre_html(p)
        inp.update({"title": p["title"], "handle": p["handle"], "descriptionHtml": html, "status": "DRAFT",
                    "seo": {"title": f"{p['title']} — Bracelet | Naira Petite", "description": f"{intro} {p['title']} by Naira Petite."},
                    "tags": ["18k Gold Tone Plated", "Aditya", "Bracelet", "Cubic Zirconia", "Demi Fine", "Naira Petite", "Tennis"]})
        v.update({"sku": p["sku"], "price": "1199.00"})
    out.append({"key": key, "id": pid, "input": inp})
q = "mutation Fix(" + ", ".join(f"$i{k}: ProductSetInput!" for k in range(len(out))) + ") {\n" + "".join(
    f"  p{k}: productSet(identifier: {{id: \"{o['id']}\"}}, input: $i{k}, synchronous: true) {SEL}\n" for k, o in enumerate(out)) + "}"
json.dump({"query": q, "variables": {f"i{k}": o["input"] for k, o in enumerate(out)}, "keys": [o["key"] for o in out]},
          open(os.path.join(H, "../shopify/parts/06_fix22.json"), "w"), indent=1, ensure_ascii=False)
print(q); print(json.dumps({f"i{k}": o["input"] for k, o in enumerate(out)}, ensure_ascii=False, separators=(",", ":")))
