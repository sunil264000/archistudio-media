"""One sandbox call that composes several v3 reels (reuses compose.sh already in the session).
python3 tools/v3/sbx_multi.py cd12 cd13  -> /tmp/sbxm.json {inputs, command}; outputs $OUT/<id>.mp4"""
import sys, os, json, base64
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = json.load(open(f"{ROOT}/state/el_assets.json")); EM = json.load(open(f"{ROOT}/state/el_media.json"))
inputs, seen, parts, missing = [], set(), [], []
for key in sys.argv[1:]:
    edl = json.load(open(f"{ROOT}/v/{key}_edl.json")); imgs = sorted({p["img"] for p in edl["plates"]})
    for i in imgs:
        if i not in A["nodes"]: missing.append(i); continue
        if i not in seen: inputs.append({"node_id": A["nodes"][i], "filename": f"{i}.jpg"}); seen.add(i)
    if f"{key}_ov" not in A["nodes"]: missing.append(f"{key}_ov")
    else: inputs.append({"node_id": A["nodes"][f"{key}_ov"], "filename": f"{key}_ov.webm"})
    inputs.append({"generation_id": EM[key]["voice_gen"], "filename": f"{key}_voice.mp3"})
    env = " ".join(f"{i.upper()}=in/{i}.jpg" for i in imgs)
    b2 = base64.b64encode(json.dumps(edl).encode()).decode()
    parts.append(f"echo {b2} | base64 -d > edl_{key}.json && {env} OV=in/{key}_ov.webm VOICE=in/{key}_voice.mp3 EDL_FILE=edl_{key}.json TMP=tmpc bash compose.sh 2>&1 | grep -v 'swscaler\\|repeated\\|Thread message' | tail -3; mv \"$OUT\"/reel.mp4 \"$OUT\"/{key}.mp4; echo {key} $(ffprobe -v error -show_entries format=duration -of csv=p=0 \"$OUT\"/{key}.mp4)")
cmd = "cd /workspace && mkdir -p tmpc && test -f compose.sh && " + " ; ".join(parts)
json.dump({"inputs": inputs, "command": cmd, "missing": missing}, open("/tmp/sbxm.json", "w"))
print("missing", missing, "inputs", len(inputs), "chars", len(cmd))
