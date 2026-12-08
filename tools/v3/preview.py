"""Local QA sheet for a v3 reel without voice: python3 tools/v3/preview.py <id> -> /tmp/prev_<id>.jpg (12 frames: plate + overlay)."""
import sys, os, json, subprocess, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
key = sys.argv[1]
sh = open(f"{ROOT}/tools/v3/compose.sh").read()
py = sh.split("<<'PY'\n", 1)[1].split("\nPY\n", 1)[0]
py = py.split("N = round(DUR * FPS)")[0]          # keep only the frame functions
edl = json.load(open(f"{ROOT}/v/{key}_edl.json"))
os.environ["EDL_FILE"] = f"{ROOT}/v/{key}_edl.json"
for p in {p["img"] for p in edl["plates"]}:
    os.environ[p.upper()] = f"{ROOT}/r3d/{p[3:]}.jpg" if p.startswith("r3_") else f"{ROOT}/r3d/{p}.jpg"
g = {}; exec(py, g)
from PIL import Image
D = edl["dur"]; ts = [0.5 + (D - 1) * i / 11 for i in range(12)]
tiles = []
for t in ts:
    fr = g["frame"](t).convert("RGBA")
    ov = subprocess.run(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-ss", f"{t:.2f}", "-i", f"{ROOT}/v/{key}_ov.webm", "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    import io; o = Image.open(io.BytesIO(ov)).convert("RGBA"); fr.alpha_composite(o)
    tiles.append(fr.convert("RGB").resize((270, 480)))
sheet = Image.new("RGB", (270 * 6, 480 * 2))
for i, im in enumerate(tiles): sheet.paste(im, ((i % 6) * 270, (i // 6) * 480))
sheet.save(f"/tmp/prev_{key}.jpg", quality=85); print(f"/tmp/prev_{key}.jpg")
