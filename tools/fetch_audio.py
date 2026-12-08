"""Download an ElevenLabs render into pipeline/story/audio/<slug>.mp3.
Usage: python3 tools/fetch_audio.py <slug> "<full_res_url or preview_url>"
Get the URL from the ElevenLabs connector: creative_get_flow_node (generation_id) -> creative_get_generations.
"""
import os, sys, subprocess, urllib.request
slug, url = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = f"{ROOT}/pipeline/story/audio/{slug}.mp3"
urllib.request.urlretrieve(url, out + ".part")
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out + ".part"],
                           capture_output=True, text=True, check=True).stdout.strip())
assert dur > 3, f"audio too short ({dur}s)"
os.replace(out + ".part", out)
print(out, f"{dur:.1f}s")
