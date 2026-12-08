"""After render_remote.py: make the designed cover and append it as the last 0.2 s -> v/<key>_silent.mp4"""
import sys, os, subprocess, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for key in sys.argv[1:]:
    body = f"/tmp/r_{key}/body.mp4"; tmpv = f"{ROOT}/v/{key}.mp4"
    shutil.copy(body, tmpv)
    subprocess.run([sys.executable, f"{ROOT}/tools/cover.py", key], check=True)
    os.remove(tmpv)
    cov = f"{ROOT}/v/{key}_cover.jpg"; out = f"{ROOT}/v/{key}_silent.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", body, "-loop", "1", "-t", "0.2", "-framerate", "30", "-i", cov,
        "-filter_complex", "[1:v]scale=1080:1920,format=yuv420p,setsar=1[c];[0:v]setsar=1[b];[b][c]concat=n=2:v=1:a=0[v];[0:a]apad=pad_dur=0.2[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-r", "30",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out + ".tmp.mp4"], check=True)
    os.replace(out + ".tmp.mp4", out); print("SILENT", key, os.path.getsize(out) // 1024, "KB")
