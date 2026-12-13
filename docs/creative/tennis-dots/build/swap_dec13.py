# 13 Dec: the photo swaps for the five Filament drafts pulled for image faults (drafts_audit.md), plus the other changes
# that wait for the owner's yes. Writes ../shopify/swap_dec13.json; nothing here writes to Shopify.
# Usage: python3 -I swap_dec13.py <40-char commit SHA that holds the files>
#   A  fileUpdate in place: new 01 / macro / card over the old media (keeps media ids and the card's file name, which the
#      description links to). Rouge and Verdant: 01-04 in place, card kept.
#   B  productUpdate media: append 02 (worn) and 03 (worn close) to Noir — Silver and Rose Tone, then reorder to
#      01, 02, 03, close-up, card.
#   C  Lilac Filament — Silver becomes Amethyst Filament Bracelet — Silver: five new media appended, the three old ones
#      removed, new title, handle (with redirect), copy, SEO and SKU.
#   D  other drafts: remove Crystal Filament (gold) photo 3 (nose; same file as Aquarelle White); archive Bordeaux Carré.
#   E  live listings: fixed card on Crystal Filament — Silver (in place) and its packshot back to first; add the new
#      close-up to Midnight Rivière and Crystal Rivière.
import json, os, re, sys
from PIL import Image

SHA = sys.argv[1] if len(sys.argv) > 1 else ""
assert re.fullmatch(r"[0-9a-f]{40}", SHA), "pass the full commit SHA"
H = os.path.dirname(os.path.abspath(__file__)); TD = os.path.dirname(H)
RAW = f"https://raw.githubusercontent.com/veerajskotecha-max/naira-scroll/{SHA}/docs/creative/tennis-dots/"
M = "gid://shopify/MediaImage/"; P = "gid://shopify/Product/"
CHECK = []

def src(rel, size):
    path = os.path.join(TD, rel); im = Image.open(path)
    assert im.size == size, (rel, im.size, size)
    CHECK.append({"url": RAW + rel, "bytes": os.path.getsize(path)})
    return RAW + rel

def tall(rel): return src(rel, (1288, 1600))
def sq(rel): return src(rel, (1288, 1288))
def card(rel): return src(rel, (1600, 1600))

file_update, append, order = [], [], {}

# Rouge and Verdant: 01-04 in place (positions match), card kept.
for pid, h, ids in (("10441823223970", "rouge-filament-bracelet", ("47226172244130", "47226172276898", "47226172309666", "47226172342434")),
                    ("10441823289506", "verdant-filament-bracelet", ("47226172440738", "47226172473506", "47226172506274", "47226172539042"))):
    for n, mid in zip(("01", "02", "03", "04"), ids):
        file_update.append({"id": M + mid, "originalSource": (sq if n == "01" else tall)(f"exports/{h}-{n}.jpg")})

# Noir — Silver and Rose Tone: 01, close-up and card in place; 02 and 03 appended, then reordered.
for pid, h, title, (m01, mmac, mcard) in (
        ("10441823387810", "noir-filament-bracelet-silver", "Noir Filament Bracelet — Silver", ("47226172997794", "47226173030562", "47226173063330")),
        ("10441821126818", "crystal-filament-bracelet-rose-tone", "Crystal Filament Bracelet — Rose Tone", ("47226164150434", "47226164183202", "47226164215970"))):
    file_update += [{"id": M + m01, "originalSource": sq(f"exports/{h}-01.jpg")},
                    {"id": M + mmac, "originalSource": tall(f"exports/{h}-04.jpg")},
                    {"id": M + mcard, "originalSource": card(f"shopify/{h}-size-guide.jpg")}]
    append.append({"productId": P + pid, "media": [
        {"originalSource": tall(f"exports/{h}-02.jpg"), "alt": f"{title} — worn on the model", "mediaContentType": "IMAGE"},
        {"originalSource": tall(f"exports/{h}-03.jpg"), "alt": f"{title} — worn on the wrist, close", "mediaContentType": "IMAGE"}]})
    order[P + pid] = [M + m01, "new 02", "new 03", M + mmac, M + mcard]

# Lilac Filament — Silver -> Amethyst Filament Bracelet — Silver.
AM = "amethyst-filament-bracelet-silver"; T = "Amethyst Filament Bracelet — Silver"
LEAD = ("A fine tennis bracelet of small round brilliant cut amethyst purple cubic zirconia of about 3mm, each stone in its own "
        "silver tone claw cup and linked straight into the next.")
body = (f"<p>{LEAD}</p><p><strong>STYLING TIP:</strong> Wear it with grey, white or denim for a cool line of colour.</p>"
        "<p><strong>Details</strong></p><ul>\n<li>Length: Approximately 17.5cm</li>\n"
        "<li>Stone: Round brilliant cut amethyst purple cubic zirconia, approximately 3mm each</li>\n"
        "<li>Setting: Individual silver tone claw cups linked directly to one another</li>\n<li>Closure: Fold over clasp</li>\n"
        "<li>Finish: Polished silver tone</li>\n</ul>"
        f"<p><img src=\"https://cdn.shopify.com/s/files/1/0680/9606/5698/files/{AM}-size-guide.jpg\" alt=\"Size guide — {T}\" width=\"420\"></p>"
        "<p><strong>Care</strong></p><p>Keep it dry and away from perfume and harsh chemicals. Wipe with a soft dry cloth and "
        "store it flat in its pouch.</p><p>You will receive your piece in a Naira Petite box.</p>")
seo_d = f"{LEAD} {T} by Naira Petite."
assert len(seo_d) <= 320 and "!" not in body + seo_d
rename = {
    "productId": P + "10441823453346",
    "product": {"id": P + "10441823453346", "title": T, "handle": AM, "redirectNewHandle": True, "descriptionHtml": body,
                "seo": {"title": f"{T} — Bracelet | Naira Petite", "description": seo_d}},
    "media": [{"originalSource": sq(f"exports/{AM}-01.jpg"), "alt": f"{T} — on a cream plaster block, the full piece", "mediaContentType": "IMAGE"},
              {"originalSource": tall(f"exports/{AM}-02.jpg"), "alt": f"{T} — worn on the model", "mediaContentType": "IMAGE"},
              {"originalSource": tall(f"exports/{AM}-03.jpg"), "alt": f"{T} — worn on the wrist, close", "mediaContentType": "IMAGE"},
              {"originalSource": tall(f"exports/{AM}-04.jpg"), "alt": f"{T} — macro detail: amethyst purple stones in silver tone claws", "mediaContentType": "IMAGE"},
              {"originalSource": card(f"shopify/{AM}-size-guide.jpg"), "alt": f"Size guide — {T}", "mediaContentType": "IMAGE"}],
    "remove_media": [M + "47226173391010", M + "47226173423778", M + "47226173456546"],
    "sku": {"variantId": "gid://shopify/ProductVariant/51081939910818", "from": "ADT54-LV-SV", "to": "ADT54-AM-SV", "optional": True},
}

other = {
    "crystal_filament_gold_remove_photo_3": {"productId": P + "10441821159586", "mediaId": M + "47226164314274"},
    "bordeaux_carre_archive": {"productId": P + "10441820995746", "status": "ARCHIVED", "units": 7,
                               "why": "the same 7 round dark red units are the Rouge Rivière Bracelet draft (ADT05-RG)"},
}
live = {
    "crystal_filament_silver_card": {"id": M + "47226164478114", "originalSource": card("shopify/crystal-filament-bracelet-silver-size-guide.jpg")},
    "crystal_filament_silver_packshot_first": {"productId": P + "10441821192354", "moves": [{"id": M + "47226164412578", "newPosition": "0"}]},
    "midnight_riviere_add_closeup": {"productId": P + "10353413259426", "media": [
        {"originalSource": tall("exports/midnight-riviere-bracelet-04-new-closeup.jpg"),
         "alt": "Midnight Rivière Bracelet — macro detail: navy blue stones in gold tone claws", "mediaContentType": "IMAGE"}],
        "position": 2},
    "crystal_riviere_add_closeup": {"productId": P + "10441820438690", "media": [
        {"originalSource": tall("exports/crystal-riviere-bracelet-03-closeup.jpg"),
         "alt": "Crystal Rivière Bracelet — macro detail: clear stones in gold tone claws", "mediaContentType": "IMAGE"}],
        "position": 2},
}
out = {"sha": SHA, "fileUpdate": file_update, "append": append, "order": order, "rename": rename, "other": other, "live": live,
       "check": CHECK}
dst = os.path.join(TD, "shopify", "swap_dec13.json")
json.dump(out, open(dst, "w"), ensure_ascii=False, indent=1)
print(dst, "fileUpdate", len(file_update), "append", sum(len(a["media"]) for a in append), "rename media", len(rename["media"]),
      "urls", len(CHECK))
