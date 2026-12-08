"""Pack all plate images of one v3 episode into a single JPEG (r3d/pack/<id>.jpg) + manifest (r3d/pack/<id>.json),
so the ElevenLabs sandbox needs one attachment per reel instead of one per plate.
python3 tools/v3/pack.py <id> [<id> ...]"""
import sys, os, json
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def path(p): return f"{ROOT}/r3d/{p[3:]}.jpg" if p.startswith("r3_") else f"{ROOT}/r3d/{p}.jpg"
for key in sys.argv[1:]:
    edl = json.load(open(f"{ROOT}/v/{key}_edl.json"))
    imgs = sorted({p["img"] for p in edl["plates"]})
    ims = [(i, Image.open(path(i)).convert("RGB")) for i in imgs]
    cols = 4; man = {}; x = y = rowh = 0; W = 0
    for k, (i, im) in enumerate(ims):
        if k and k % cols == 0: x = 0; y += rowh; rowh = 0
        man[i] = [x, y, im.width, im.height]; x += im.width; rowh = max(rowh, im.height); W = max(W, x)
    H = y + rowh; out = Image.new("RGB", (W, H))
    for i, im in ims: out.paste(im, tuple(man[i][:2]))
    out.save(f"{ROOT}/r3d/pack/{key}.jpg", quality=95)
    json.dump(man, open(f"{ROOT}/r3d/pack/{key}.json", "w"))
    print(key, len(ims), out.size, os.path.getsize(f"{ROOT}/r3d/pack/{key}.jpg") // 1024, "KB")
