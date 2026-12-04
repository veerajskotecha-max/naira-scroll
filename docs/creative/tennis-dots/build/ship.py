# One Shopify request creating the 22 new bracelet drafts (../shopify/listing.json): copy, price, SKU, units at Forest
# Colony Parijat Nagar, category and feed metafields, the gallery (square cover first, then worn, worn close and close-up
# where made) and the size card last, which the description also shows. A draft whose design is still to be photographed
# has the size card alone, which is square, so every first photo is square. autoPublish is set on the six sales channels
# around the creates and back afterwards, so each piece is on every channel when the owner sets it Active.
# Usage: python3 -I ship.py COMMIT -> ../shopify/ship.json, ../shopify/ship.graphql (files pinned to COMMIT)
import html, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, "../shopify"); EXP = os.path.join(H, "../exports")
L = json.load(open(f"{S}/listing.json"))["drafts"]
RAW = f"https://raw.githubusercontent.com/veerajskotecha-max/naira-scroll/{sys.argv[1]}/docs/creative/tennis-dots/"
CDN = "https://cdn.shopify.com/s/files/1/0680/9606/5698/files/"
LOCATION = "gid://shopify/Location/76267389090"
PUBS = ["164676042914", "164676108450", "167637745826", "175106293922", "180607254690", "180607746210"]
CARE = "Keep it dry and away from perfume and harsh chemicals. Wipe with a soft dry cloth and store it flat in its pouch."
PLATING = {"gold": "18k Gold Tone Plated", "silver": "Rhodium Silver Tone Plated", "rose gold": "Rose Gold Tone"}
MT = {"gold": "gold tone", "silver": "silver tone", "rose gold": "rose gold tone"}
e = html.escape
def alts(p, n):
    m = MT[p["metal"]]; frames = ["on a cream plaster block, the full piece", "worn on the model", "worn on the wrist, close",
                                  f"macro detail: {p['words']} stones in {m} claws"]
    if p["photo_source"] == "clear4": return frames[:n]   # cover and worn only
    return frames if n == 4 else [frames[0], frames[1], frames[3]] if n == 3 else [frames[0], frames[3]] if n == 2 else []
def product(p):
    t = p["title"]; card = f"{p['handle']}-size-guide.jpg"
    photos = sorted(f for f in os.listdir(EXP) if f.startswith(p["handle"] + "-0") and f[len(p["handle"]) + 2:-4].isdigit())
    body = (f"<p>{e(p['intro_body'])}</p><p><strong>STYLING TIP:</strong> {e(p['tip'])}</p><p><strong>Details</strong></p><ul>\n"
            + "".join(f"<li>{e(x)}</li>\n" for x in p["details"]) + "</ul>"
            + f"<p><img src=\"{CDN}{card}\" alt=\"Size guide — {e(t)}\" width=\"420\"></p>"
            + f"<p><strong>Care</strong></p><p>{e(CARE)}</p><p>You will receive your piece in a Naira Petite box.</p>")
    files = [{"originalSource": f"{RAW}exports/{f}", "alt": f"{t} — {a}", "contentType": "IMAGE"} for f, a in zip(photos, alts(p, len(photos)))]
    files.append({"originalSource": f"{RAW}shopify/{card}", "filename": card, "alt": f"Size guide — {t}", "contentType": "IMAGE"})
    variant = {"optionValues": [{"optionName": "Title", "name": "Default Title"}], "sku": p["sku"], "price": f"{p['price']:.2f}",
               "inventoryPolicy": "DENY", "inventoryItem": {"tracked": True},
               "inventoryQuantities": [{"locationId": LOCATION, "name": "available", "quantity": p["units"]}],
               "file": {"originalSource": files[0]["originalSource"], "contentType": "IMAGE"}}
    tags = {PLATING[p["metal"]], "Aditya", "Bracelet", "Cubic Zirconia", "Demi Fine", "Naira Petite"} | ({"Tennis"} if p["family"] in ("R35", "R40", "F30", "OV") else set())
    return {"title": t, "handle": p["handle"], "status": "DRAFT", "vendor": "Naira Petite", "productType": "Bracelet",
            "category": "gid://shopify/TaxonomyCategory/aa-6-3", "descriptionHtml": body, "tags": sorted(tags),
            "seo": {"title": f"{t} — Bracelet | Naira Petite", "description": p["seo"][:320]},
            "productOptions": [{"name": "Title", "values": [{"name": "Default Title"}]}], "variants": [variant], "files": files,
            "metafields": [{"namespace": "mm-google-shopping", "key": "google_product_category", "type": "single_line_text_field", "value": "Apparel & Accessories > Jewelry > Bracelets"},
                           {"namespace": "mm-google-shopping", "key": "gender", "type": "single_line_text_field", "value": "Female"},
                           {"namespace": "mm-google-shopping", "key": "age_group", "type": "single_line_text_field", "value": "Adult"},
                           {"namespace": "mm-google-shopping", "key": "condition", "type": "single_line_text_field", "value": "New"},
                           {"namespace": "mc-facebook", "key": "google_product_category", "type": "single_line_text_field", "value": "191"}]}
if __name__ == "__main__":
    ids = [f"p{i}" for i in range(len(L))]
    var = {"on": {"autoPublish": True}, "off": {"autoPublish": False}}
    for i, p in zip(ids, L): var[i] = product(p)
    sel = "{ publication { id autoPublish } userErrors { field message } }"
    ps = "{ product { id handle status mediaCount { count } variants(first: 1) { nodes { sku price inventoryQuantity } } } userErrors { field message code } }"
    doc = ("mutation TennisDots($on: PublicationUpdateInput!, $off: PublicationUpdateInput!, " + ", ".join(f"${i}: ProductSetInput!" for i in ids) + ") {\n"
           + "".join(f"  on{n}: publicationUpdate(id: \"gid://shopify/Publication/{pub}\", input: $on) {sel}\n" for n, pub in enumerate(PUBS))
           + "".join(f"  {i}: productSet(input: ${i}, synchronous: true) {ps}\n" for i in ids)
           + "".join(f"  off{n}: publicationUpdate(id: \"gid://shopify/Publication/{pub}\", input: $off) {sel}\n" for n, pub in enumerate(PUBS)) + "}\n")
    json.dump(var, open(f"{S}/ship.json", "w"), ensure_ascii=False, separators=(",", ":")); open(f"{S}/ship.graphql", "w").write(doc)
    for i, p in zip(ids, L): print(i, p["sku"], p["price"], p["units"], len(var[i]["files"]), "files", p["title"])
    print("variables chars", len(json.dumps(var, ensure_ascii=False)))
