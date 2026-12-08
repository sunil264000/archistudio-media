import json, re
exec(open('cap.py').read().replace("json.dump(out, open('captions.json','w'), ensure_ascii=False, indent=1)", "").replace("print(len(out)); print(list(out.values())[-1])", ""))
VOICE = "\nVoiceover: ElevenLabs (elevenlabs.io)"
meta = {}
YT_Q = ["architecture quiz", "architecture student", "b arch", "civil engineering quiz", "nata preparation", "jee paper 2", "architecture hinglish", "archi studio"]
YT_C = ["chandigarh", "le corbusier", "chandigarh history", "urban planning", "city beautiful", "chandigarh facts", "architecture hinglish", "archi studio"]
YT_A = ["architecture explained", "building construction", "civil engineering", "architecture student", "b arch", "structure basics", "architecture hinglish", "archi studio"]
for name, cap in out.items():
    voiced = not name.startswith("Archi Quiz")
    ig = cap
    if re.search(r'Ep01 ', name): ig = re.sub(r'📌 .*\n', '📌 Series ka pehla episode. Save karo, roz naya episode aayega!\n', ig, count=1)
    if voiced: ig = cap.replace("(Visuals and voice made with digital tools incl. AI voice. Facts checked from published sources.)", "(AI voiceover. Facts checked from published sources.)") + VOICE
    hook = cap.split("\n")[0].strip()
    series = "Archi Quiz" if name.startswith("Archi Quiz") else ("Chandigarh Decoded" if name.startswith("Chandigarh") else "Architecture Explained")
    m = re.search(r"Ep(\d+) (.*)", name); ep, title = int(m.group(1)), m.group(2)
    yt_title = f"{title} | {series} Ep {ep:02d} #shorts"
    if len(yt_title) > 95: yt_title = yt_title[:92] + "…"
    tags = YT_Q if series == "Archi Quiz" else (YT_C if series == "Chandigarh Decoded" else YT_A)
    body = "\n".join(l for l in ig.split("\n") if not l.startswith("#"))
    desc = body.strip() + "\n\n" + " ".join("#" + t.replace(" ", "") for t in tags[:5])
    meta[name] = dict(series=series, ep=ep, ig_caption=ig, yt_title=yt_title, yt_description=desc, yt_tags=tags, voiced=voiced)
json.dump(meta, open('meta.json', 'w'), ensure_ascii=False, indent=1)
print(len(meta)); k = "Chandigarh Decoded Ep08 Rock Garden ki kahani"; print(meta[k]["yt_title"]); print(meta[k]["ig_caption"][-160:])
