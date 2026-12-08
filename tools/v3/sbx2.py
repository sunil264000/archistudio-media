"""One-reel ElevenLabs sandbox compose command (fits the 180 s sandbox limit; use size=large).
python3 tools/v3/sbx2.py <id>  -> /tmp/sbx_<id>.json {"inputs": [...], "command": "..."}
Plates come either from per-plate nodes in state/el_assets.json or from a pack node "<id>_pack"
(r3d/pack/<id>.jpg + .json, made by tools/v3/pack.py). Overlay node "<id>_ov". Voice = voice_gen in state/el_media.json."""
import sys, os, json, base64
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
key = sys.argv[1]
A = json.load(open(f"{ROOT}/state/el_assets.json")); N = A["nodes"]
EM = json.load(open(f"{ROOT}/state/el_media.json"))
edl = json.load(open(f"{ROOT}/v/{key}_edl.json"))
imgs = sorted({p["img"] for p in edl["plates"]})
inputs, pre = [], ""
if all(i in N for i in imgs):
    inputs += [{"node_id": N[i], "filename": f"{i}.jpg"} for i in imgs]
else:
    man = json.load(open(f"{ROOT}/r3d/pack/{key}.json"))
    inputs.append({"node_id": N[f"{key}_pack"], "filename": "pack.jpg"})
    m64 = base64.b64encode(json.dumps(man).encode()).decode()
    pre = ("python3 -c \"import json,base64;from PIL import Image;m=json.loads(base64.b64decode('" + m64 + "'));"
           "im=Image.open('in/pack.jpg');[im.crop((x,y,x+w,y+h)).save('in/'+k+'.jpg',quality=95) for k,(x,y,w,h) in m.items()]\" && ")
inputs.append({"node_id": N[f"{key}_ov"], "filename": "ov.webm"})
inputs.append({"generation_id": EM[key]["voice_gen"], "filename": "voice.mp3"})
env = " ".join(f"{i.upper()}=in/{i}.jpg" for i in imgs)
b1 = base64.b64encode(open(f"{ROOT}/tools/v3/compose.sh", "rb").read()).decode()
b2 = base64.b64encode(json.dumps(edl).encode()).decode()
w1 = "" if "--short" in sys.argv else f"echo {b1} | base64 -d > compose.sh && "   # --short: reuse a session that already has compose.sh
cmd = (f"cd /workspace && mkdir -p tmpc && {pre}{w1}echo {b2} | base64 -d > edl.json && "
       f"{env} OV=in/ov.webm VOICE=in/voice.mp3 EDL_FILE=edl.json TMP=tmpc bash compose.sh 2>&1 | grep -v 'swscaler\\|repeated\\|Thread message' | tail -3; "
       f"mv \"$OUT\"/reel.mp4 \"$OUT\"/{key}_reel.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 \"$OUT\"/{key}_reel.mp4; "
       f"ffmpeg -v error -i \"$OUT\"/{key}_reel.mp4 -vf \"fps=1/4,scale=270:480,tile=6x2\" -frames:v 1 -update 1 \"$OUT\"/sheet_{key}.jpg")
json.dump({"inputs": inputs, "command": cmd}, open(f"/tmp/sbx_{key}.json", "w"))
print(key, len(cmd), "chars", len(inputs), "inputs")
