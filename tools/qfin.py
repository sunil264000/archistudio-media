"""Finish a rendered quiz: copy render -> v/<name>.mp4 + v/<name>.jpg, loudness fix, integrity check.
Usage: python3 tools/qfin.py <ep> [b]   (b = trial variant from out2/epNNb -> v/qNNb.*)"""
import sys, glob, shutil, subprocess, os
ep = int(sys.argv[1]); var = sys.argv[2] if len(sys.argv) > 2 else ""
od = f"/home/claude/q3/out2/ep{ep:02d}{var}"; name = f"q{ep:02d}{var}"
mp4 = [f for f in glob.glob(od + "/Archi Quiz*.mp4") if not f.endswith(".tmp.mp4")][0]
shutil.copy(mp4, f"v/{name}.mp4"); shutil.copy(glob.glob(od + "/*cover.jpg")[0], f"v/{name}.jpg")
subprocess.run(["python3", "tools/loud.py", f"v/{name}.mp4"], env=dict(os.environ, LIM="0.56", TGT="-12.2"), check=True)
subprocess.run(["ffmpeg", "-v", "error", "-i", f"v/{name}.mp4", "-f", "null", "-"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "0.05", "-i", f"v/{name}.mp4", "-frames:v", "1", f"/tmp/{name}_f1.jpg"], check=True)
print("ok", name)
