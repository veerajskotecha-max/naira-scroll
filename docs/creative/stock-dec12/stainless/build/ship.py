# 13 Dec: the Shopify requests that create the 14 new drafts in ../../listings.json: the ten stainless steel products
# (the fish drops as one product with a Colour option, Blue FDB and White FDW, each colour with its own four photos and
# its square packshot as the variant image, as on the live Aquarelle Rivière) and the four 4 mm Rivière bracelets.
# Each draft gets: copy, SEO, tags, vendor and type from listings.json; the price there (exact 4 x unit cost for the
# stainless pieces, Crystal Rivière parity for the bracelets) and no compare-at price; SKU and units at Forest Colony
# Parijat Nagar, tracked, sales stop at zero; the category and the Google / Facebook feed metafields that the live
# listings of the same type carry; the photos in the house order and the size card last, which the description shows.
# Status DRAFT and on no sales channel: the owner chooses the channels when setting each one Active.
# Usage: python3 -I ship.py COMMIT -> ../shopify/ship_{1,2,3}.json (variables) and ship_{1,2,3}.graphql, files pinned
# to COMMIT, which must already be pushed. Every file, size, alt text and price is checked before anything is written.
import json, os, sys
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); DEC12 = os.path.normpath(os.path.join(H, "..", ".."))
CREATIVE = os.path.normpath(os.path.join(DEC12, ".."))
sys.path.insert(0, H)
from export import ORDER   # the stainless photo order, the same list that wrote the exports
L = json.load(open(os.path.join(DEC12, "listings.json")))
SHA = sys.argv[1]; assert len(SHA) == 40, "pin the files to a full pushed commit"
RAW = f"https://raw.githubusercontent.com/veerajskotecha-max/naira-scroll/{SHA}/docs/creative/"
CDN = "https://cdn.shopify.com/s/files/1/0680/9606/5698/files/"
LOCATION = "gid://shopify/Location/76267389090"
TYPE = {   # category, Google category, Facebook category id: as on the live listings of each type (12 Dec read)
    "Earrings": ("gid://shopify/TaxonomyCategory/aa-6-6", "Apparel & Accessories > Jewelry > Earrings", "194"),       # Cascade Pear Drop Earrings
    "Necklace": ("gid://shopify/TaxonomyCategory/aa-6-8", "Apparel & Accessories > Jewelry > Necklaces", "196"),      # Molten Solitaire Pendant
    "Jewellery Set": ("gid://shopify/TaxonomyCategory/aa-6-7", "Apparel & Accessories > Jewelry > Jewelry Sets", "6463"),  # Bow and Heart Gift Set
    "Bracelet": ("gid://shopify/TaxonomyCategory/aa-6-3", "Apparel & Accessories > Jewelry > Bracelets", "191"),      # Crystal Rivière Bracelet
}
RIVIERE = ["H", "W1", "W2", "M"]   # tennis-dots/exports/<handle>-01..04: cover, worn, worn close, close-up
BATCHES = [["MHS", "FMS", "ECS", "FLD", "FDB+FDW"], ["WPN", "MCP", "CBS", "RBS", "TBS"],
           ["ADT05-AM", "ADT05-RG", "ADT05-GN", "ADT05-NR-SV"]]
def photo(rel, alt, size):
    path = os.path.join(CREATIVE, rel); assert os.path.isfile(path), path
    assert Image.open(path).size == size, (rel, Image.open(path).size, size)
    return {"originalSource": RAW + rel, "alt": alt, "contentType": "IMAGE"}
def gallery(p):
    h, t = p["handle"], p["title"]
    if h in ORDER:   # stainless
        out = []
        for n, k in enumerate(ORDER[h], 1):
            pre, frame = k.split("_")
            alts = p["alt"] if not p.get("variants") else next(v["alt"] for v in p["variants"] if v["sku"] == pre)
            square = n == 1 or k == "FDW_H"
            out.append(photo(f"stock-dec12/stainless/exports/{h}-{n:02d}.jpg", alts[frame], (1288, 1288) if square else (1288, 1600)))
        card = f"stock-dec12/stainless/cards/{h}-size-guide.jpg"
    else:            # 4 mm Rivière
        out = [photo(f"tennis-dots/exports/{h}-{n:02d}.jpg", p["alt"][f], (1288, 1288) if n == 1 else (1288, 1600))
               for n, f in enumerate(RIVIERE, 1)]
        card = f"tennis-dots/shopify/{h}-size-guide.jpg"
    c = photo(card, p["alt"]["card"], (1600, 1600)); c["filename"] = f"{h}-size-guide.jpg"
    out.append(c)
    for f in out: assert f["alt"].startswith(t.split(" — ")[0]) or f["alt"] == f"Size guide — {t}", (h, f["alt"])
    return out
def variant(sku, qty, price, option, file):
    return {"optionValues": [option], "sku": sku, "price": price, "inventoryPolicy": "DENY", "inventoryItem": {"tracked": True},
            "inventoryQuantities": [{"locationId": LOCATION, "name": "available", "quantity": qty}],
            "file": {"originalSource": file["originalSource"], "contentType": "IMAGE"}}
def product(p):
    t, h = p["title"], p["handle"]; cat, google, fb = TYPE[p["product_type"]]
    body = p["body_html"]
    assert f'<img src="{CDN}{h}-size-guide.jpg" alt="Size guide — {t}" width="420">' in body, h
    assert "!" not in body + p["seo_description"] and len(p["seo_description"]) <= 320, h
    assert float(p["price"]) > 0 and "compare" not in json.dumps(p).lower().replace("compare-at", ""), h
    files = gallery(p)
    if p.get("variants"):
        opt = p["variants"][0]["option"]
        options = [{"name": opt, "values": [{"name": v["value"]} for v in p["variants"]]}]
        first = {v["sku"]: next(f for f in files if f["alt"] == v["alt"]["H"]) for v in p["variants"]}
        variants = [variant(v["sku"], v["quantity"], p["price"], {"optionName": opt, "name": v["value"]}, first[v["sku"]]) for v in p["variants"]]
        assert sum(v["quantity"] for v in p["variants"]) == p["quantity"], h
    else:
        options = [{"name": "Title", "values": [{"name": "Default Title"}]}]
        variants = [variant(p["sku"], p["quantity"], p["price"], {"optionName": "Title", "name": "Default Title"}, files[0])]
    meta = [("mm-google-shopping", "google_product_category", google), ("mm-google-shopping", "gender", "Female"),
            ("mm-google-shopping", "age_group", "Adult"), ("mm-google-shopping", "condition", "New"),
            ("mc-facebook", "google_product_category", fb)]
    return {"title": t, "handle": h, "status": "DRAFT", "vendor": p["vendor"], "productType": p["product_type"], "category": cat,
            "descriptionHtml": body, "tags": sorted(p["tags"]), "seo": {"title": p["seo_title"], "description": p["seo_description"]},
            "productOptions": options, "variants": variants, "files": files,
            "metafields": [{"namespace": n, "key": k, "type": "single_line_text_field", "value": v} for n, k, v in meta]}
if __name__ == "__main__":
    by = {p["key"]: p for p in L}
    assert sorted(k for b in BATCHES for k in b) == sorted(by), "every listing in exactly one batch"
    assert {by[k]["handle"] for k in by if by[k]["handle"] in ORDER} == set(ORDER), "every stainless handle listed"
    out = os.path.join(H, "..", "shopify"); os.makedirs(out, exist_ok=True)
    sel = ("{ product { id handle status mediaCount { count } variants(first: 2) { nodes { sku price inventoryQuantity } } } "
           "userErrors { field message code } }")
    for b, keys in enumerate(BATCHES, 1):
        ids = [f"p{i}" for i in range(len(keys))]
        var = {i: product(by[k]) for i, k in zip(ids, keys)}
        doc = (f"mutation StockDec12Drafts{b}(" + ", ".join(f"${i}: ProductSetInput!" for i in ids) + ") {\n"
               + "".join(f"  {i}: productSet(input: ${i}, synchronous: true) {sel}\n" for i in ids) + "}\n")
        json.dump(var, open(os.path.join(out, f"ship_{b}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
        open(os.path.join(out, f"ship_{b}.graphql"), "w").write(doc)
        for i, k in zip(ids, keys):
            v = var[i]
            print(b, i, k, v["handle"], v["productType"], [(x["sku"], x["price"], x["inventoryQuantities"][0]["quantity"]) for x in v["variants"]],
                  len(v["files"]), "files")
        print("batch", b, "variables chars", len(json.dumps(var, ensure_ascii=False, separators=(",", ":"))))
