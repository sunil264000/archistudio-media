"""Render a story2 reel WITHOUT the voice file (audio stays in ElevenLabs).
Uses line times measured in the ElevenLabs sandbox (state/voice_times.json: key -> [dur, start1, start2, ...]).
Writes v/<key>_silent.mp4 (video + music/sfx bed, no voice, cover appended as last 0.2 s).
The voice is mixed in later inside the ElevenLabs sandbox (sidechain duck + loudnorm)."""
import sys, os, json, subprocess
sys.path.insert(0, "/home/claude/story")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(f"{ROOT}/state/voice_times.json"))
_argv = sys.argv; sys.argv = ["x", "lib"]
import story as ST
import story2 as S2
sys.argv = _argv
def lt(key, audio):
    d = T[key]; dur = d[0]; st = d[1:]
    return list(zip(st, st[1:] + [dur])), dur
ST.line_times = lt
class NoVoiceMix(S2.fx.Mix):
    def load_voice(self, path, at=0.0): pass
S2.fx.Mix = NoVoiceMix
key = sys.argv[1]; out = f"{ROOT}/v/{key}_silent.mp4"; tmp = f"/tmp/r_{key}"; os.makedirs(tmp, exist_ok=True)
ep = S2.Ep2(key, None)
vt = f"{tmp}/v.mp4"; nfr = round(ep.dur * S2.FPS)
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{S2.W}x{S2.H}", "-r", str(S2.FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", vt], stdin=subprocess.PIPE)
for i in range(nfr): p.stdin.write(ep.frame(i / S2.FPS).tobytes())
p.stdin.close(); assert p.wait() == 0
S2.sound(ep, key, None, f"{tmp}/bed.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vt, "-i", f"{tmp}/bed.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", f"{tmp}/body.mp4"], check=True)
print("BODY", key, ep.dur)
