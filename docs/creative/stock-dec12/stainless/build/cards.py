# 13 Dec: size-guide cards for the ten stainless pieces, in the house formats (../../../size-cards/build/cards.py):
#   photo     earrings: listing photo 01 in a panel with measurement bars (aditya-jewellery sizeguide.photo);
#   necklace  necklaces and sets: the neck outline with the house reference lengths and the piece's own in gold.
# Usage: cards.py  -> ../cards/<handle>-size-guide.jpg   (reads ../cards.json)
import importlib.util, json, os
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.dirname(H)
spec = importlib.util.spec_from_file_location("cards", os.path.join(S, "../../size-cards/build/cards.py"))
CARDS = importlib.util.module_from_spec(spec); spec.loader.exec_module(CARDS)
if __name__ == "__main__":
    os.makedirs(os.path.join(S, "cards"), exist_ok=True)
    for c in json.load(open(os.path.join(S, "cards.json")))["cards"]:
        if c["kind"] == "photo":
            im = CARDS.SGJ.photo(c["title"], dict(c, path=os.path.join(S, c["path"])))
        else:
            im = CARDS.necklace(c["title"], c["lengths"], c["line"], c["note"])
        im.save(os.path.join(S, "cards", f"{c['handle']}-size-guide.jpg"), quality=92); print(c["handle"], c["kind"])
