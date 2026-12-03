# One Shopify request creating the seven slim baguette bracelets as DRAFTS (../shopify/listing.json): copy, Rs 1,299, SKU,
# 26 units each at Forest Colony Parijat Nagar, category and feed metafields, the gallery (square packshot cover, worn,
# worn close, close-up) and the size card last, which the description also shows. autoPublish is set on the six sales
# channels around the creates and set back afterwards (as ../../aditya-26nov/build/ship_26nov.py), so each piece is on every
# channel when the owner sets it Active. Shopify pulls the photos from this public repository's raw file addresses, so the
# exports and cards must be pushed first. Usage: python3 -I ship.py -> ../shopify/ship.json (variables), ../shopify/ship.graphql
import html, json, os
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, "../shopify")
L = json.load(open(f"{S}/listing.json"))
RAW = "https://raw.githubusercontent.com/veerajskotecha-max/naira-scroll/claude/higgfield-12-angles-4j09gn/docs/creative/baguette-colours/"
CDN = "https://cdn.shopify.com/s/files/1/0680/9606/5698/files/"
LOCATION = "gid://shopify/Location/76267389090"
PUBS = ["164676042914", "164676108450", "167637745826", "175106293922", "180607254690", "180607746210"]
CARE = "Keep it dry and away from perfume and harsh chemicals. Wipe with a soft dry cloth and store it flat in its pouch."
e = html.escape
def product(p):
    t = p["title"]; card = f"{p['handle']}-size-guide.jpg"
    body = (f"<p>{e(p['intro_body'])}</p><p><strong>STYLING TIP:</strong> {e(p['tip'])}</p><p><strong>Details</strong></p><ul>\n"
            + "".join(f"<li>{e(x)}</li>\n" for x in p["details"]) + "</ul>"
            + f"<p><img src=\"{CDN}{card}\" alt=\"Size guide — {e(t)}\" width=\"420\"></p>"
            + f"<p><strong>Care</strong></p><p>{e(CARE)}</p><p>You will receive your piece in a Naira Petite box.</p>")
    files = [{"originalSource": f"{RAW}exports/{p['handle']}-{n}.jpg", "alt": f"{t} — {alt}", "contentType": "IMAGE"} for n, alt in p["images"]]
    files.append({"originalSource": f"{RAW}shopify/{card}", "filename": card, "alt": f"Size guide — {t}", "contentType": "IMAGE"})
    plating = "18k Gold Tone Plated" if p["metal"] == "gold" else "Rhodium Silver Tone Plated"
    variant = {"optionValues": [{"optionName": "Title", "name": "Default Title"}], "sku": p["sku"], "price": f"{p['price']:.2f}",
               "inventoryPolicy": "DENY", "inventoryItem": {"tracked": True},
               "inventoryQuantities": [{"locationId": LOCATION, "name": "available", "quantity": p["units"]}],
               "file": {"originalSource": files[0]["originalSource"], "contentType": "IMAGE"}}
    return {"title": t, "handle": p["handle"], "status": "DRAFT", "vendor": "Naira Petite", "productType": "Bracelet",
            "category": "gid://shopify/TaxonomyCategory/aa-6-3", "descriptionHtml": body,
            "tags": sorted({plating, "Aditya", "Bracelet", "Cubic Zirconia", "Demi Fine", "Naira Petite", "Tennis"}),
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
    doc = ("mutation BaguetteColours($on: PublicationUpdateInput!, $off: PublicationUpdateInput!, " + ", ".join(f"${i}: ProductSetInput!" for i in ids) + ") {\n"
           + "".join(f"  on{n}: publicationUpdate(id: \"gid://shopify/Publication/{pub}\", input: $on) {sel}\n" for n, pub in enumerate(PUBS))
           + "".join(f"  {i}: productSet(input: ${i}, synchronous: true) {ps}\n" for i in ids)
           + "".join(f"  off{n}: publicationUpdate(id: \"gid://shopify/Publication/{pub}\", input: $off) {sel}\n" for n, pub in enumerate(PUBS)) + "}\n")
    json.dump(var, open(f"{S}/ship.json", "w"), ensure_ascii=False, separators=(",", ":")); open(f"{S}/ship.graphql", "w").write(doc)
    for p in L: print(p["sku"], p["handle"], p["price"], p["units"], "units")
