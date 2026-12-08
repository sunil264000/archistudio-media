"""Prepare an ElevenLabs sandbox compose run for a v3 episode.
python3 tools/v3/sbx.py <id>  -> prints JSON {"inputs": [...], "command": "..."} for creative_execute_sandbox,
and lists plate images that still need attaching (state/el_assets.json maps asset name -> node_id on the production flow).
Images: r3_<name> -> r3d/<name>.jpg ; ig_<name> -> r3d/ig_<name>.jpg ; anything else -> existing asset name.
Raw URL for attaching: https://raw.githubusercontent.com/sunil264000/archistudio-media/main/<path>"""
import sys, os, json, base64
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
key = sys.argv[1]

A = json.load(open(f"{ROOT}/state/el_assets.json")) if os.path.exists(f"{ROOT}/state/el_assets.json") else {"flow": "", "nodes": {}}
EM = json.load(open(f"{ROOT}/state/el_media.json"))
edl = json.load(open(f"{ROOT}/v/{key}_edl.json"))
imgs = sorted({p["img"] for p in edl["plates"]})
def path_of(img):
    if img.startswith("r3_"): return f"r3d/{img[3:]}.jpg"
    if img.startswith("ig_"): return f"r3d/{img}.jpg"
    return None
missing = [i for i in imgs if i not in A["nodes"]]
inputs = [{"node_id": A["nodes"][i], "filename": f"{i}.jpg"} for i in imgs if i in A["nodes"]]
ov = f"{key}_ov"
if ov in A["nodes"]: inputs.append({"node_id": A["nodes"][ov], "filename": "ov.webm"})
else: missing.append(ov)
inputs.append({"generation_id": EM[key]["voice_gen"], "filename": "voice.mp3"})
env = " ".join(f"{i.upper()}=in/{i}.jpg" for i in imgs)
b1 = base64.b64encode(open(f"{ROOT}/tools/v3/compose.sh", "rb").read()).decode()
b2 = base64.b64encode(json.dumps(edl).encode()).decode()
short = "--short" in sys.argv
cmd = (f"cd /workspace && mkdir -p tmpc && " + ("" if short else f"echo {b1} | base64 -d > compose.sh && ") + f"echo {b2} | base64 -d > edl.json && "
       f"{env} OV=in/ov.webm VOICE=in/voice.mp3 EDL_FILE=edl.json TMP=tmpc bash compose.sh 2>&1 | grep -v 'swscaler\\|repeated\\|Thread message' | tail -5; "
       f"ffprobe -v error -show_entries format=duration -of csv=p=0 \"$OUT\"/reel.mp4; "
       f"ffmpeg -v error -i \"$OUT\"/reel.mp4 -vf \"fps=1/4,scale=270:480,tile=6x2\" -frames:v 1 -update 1 \"$OUT\"/sheet_{key}.jpg")
out = {"missing": [(m, path_of(m) or f"v/{m}.webm") for m in missing], "inputs": inputs}
json.dump(out, open(f"/tmp/sbx_{key}.json", "w"), indent=1)
open(f"/tmp/sbx_{key}.cmd", "w").write(cmd)
print(json.dumps(out["missing"]), len(cmd), "chars cmd")
