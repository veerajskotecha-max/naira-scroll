# Targeted edits of a generated packshot with the same model (no hand retouching, no compositing): used when the model keeps
# adding one wrong detail from scratch. 12 Dec: the cushion set came out three times with claws inside its bezels, which the
# supplier's set does not have; the third version (job 6bd9f243, index 24) is right in every other way, so only its claws go.
# Usage: edit.py > req_29.json
import json, os
H = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(f"{H}/ref_ids.json"))
EDITS = {29: ("CBS_H", "6bd9f243-b9ea-4521-8e7c-bb9f2e83de5d", R["CBS_order"],
  "EDIT IMAGE 1, a finished e-commerce product photograph of a cushion solitaire set (one necklace and a pair of studs) on a cream plaster cube. "
  "Change ONE thing only: each of the three clear cushion stones is held by four small round gold claws at its corners; remove those twelve claws "
  "completely, so every stone sits directly inside the smooth, continuous polished gold bezel lip that already surrounds it, the lip running "
  "unbroken round all four corners, as clean at the corners as along the sides, exactly like the supplier's own set in IMAGE 2 (look only at its "
  "bezels; ignore its card, its bag and its background). Keep everything else in IMAGE 1 exactly as it is: the same framing and crop, the same "
  "cube, background, light and shadows, the same chain and the same single round ring above the pendant, the same stone facets, sizes, shapes and "
  "positions, the same gold tone. Do not move, resize, redraw or restyle anything else. No lettering, no watermark.")}
out = []; idx = {}
for i, (name, src, ref, prompt) in EDITS.items():
    out.append({"index": i, "params": {"model": "nano_banana_pro", "resolution": "2k", "aspect_ratio": "4:5", "prompt": prompt,
                "medias": [{"value": src, "role": "image_references"}, {"value": ref, "role": "image_references"}]}})
    idx[i] = name + " (edit of " + src[:8] + ")"
json.dump(idx, open(f"{H}/idx_29.json", "w")); print(json.dumps(out, ensure_ascii=False))
