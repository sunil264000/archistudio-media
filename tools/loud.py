"""Two-pass loudness fix: -14 LUFS integrated, true peak <= -1.5 dBTP (QUALITY.md 5). Video stream copied.
Usage: python3 tools/loud.py v/<id>.mp4 [more.mp4 ...]   (rewrites in place, prints before/after)"""
import sys, json, subprocess, re, os
def measure(f):
    e = subprocess.run(["ffmpeg", "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = e[e.rfind("Summary"):]; I = float(re.search(r"I:\s+(-?[\d.]+)", s).group(1)); P = float(re.search(r"Peak:\s+(-?[\d.]+)", s).group(1)); return I, P
for f in sys.argv[1:]:
    b = measure(f)
    g = float(os.environ.get("TGT", "-14")) - b[0]  # gain to target, then a 4x-oversampled limiter at -2 dBFS keeps true peak under -1 dBTP after AAC
    LIM = os.environ.get("LIM", "0.79"); af = f"volume={g:.2f}dB,aresample=176400,alimiter=limit={LIM}:attack=1:release=50:level=false,aresample=48000"
    tmp = f + ".loud.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-map", "0:v", "-map", "0:a", "-c:v", "copy", "-af", af, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, f); print(f, "before I=%.1f peak=%.1f" % b, "after I=%.1f peak=%.1f" % measure(f))
