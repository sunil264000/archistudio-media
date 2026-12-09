"""Quality-lane fix for older voiced reels (cd/ae/db v2 format): hide the white flash at 0.0 s (hold the 0.30 s frame) and replace the end-card pill FOLLOW @strugglingarchistudent with @the.arch_studio_.
Usage: ffmpeg -ss <dur-0.3> -i v/<id>.mp4 -frames:v 1 /tmp/qa/end_<id>.png; python3 tools/fix_endcard.py <id> <end-card start s>  -> /tmp/qa/<id>_fixed.mp4 (check frames, then copy to v/)"""
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont
i, t_end = sys.argv[1], float(sys.argv[2])
src = f'v/{i}.mp4'
im = Image.open(f'/tmp/qa/end_{i}.png').convert('RGB'); px = im.load()
col = px[120, 820]
pill = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(pill)
d.rounded_rectangle([90, 762, 990, 878], radius=58, fill=col + (255,))
f = ImageFont.truetype('pipeline/fonts/InterDisplay-Black.otf', 50)
txt = 'FOLLOW @the.arch_studio_'
w = d.textlength(txt, font=f); d.text(((1080 - w) / 2, 820), txt, font=f, fill=(30, 12, 0), anchor='lm')
pill.save(f'/tmp/qa/pill_{i}.png')
subprocess.run(['ffmpeg','-v','error','-y','-ss','0.30','-i',src,'-frames:v','1',f'/tmp/qa/h03_{i}.png'],check=True)
# frame-1 fix: hold the frame at 0.30 s for the first 0.30 s (white flash removed), audio untouched
ffm = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-loop', '1', '-i', f'/tmp/qa/pill_{i}.png', '-i', f'/tmp/qa/h03_{i}.png', '-filter_complex',
       f"[2:v]format=rgba[h];[0:v][h]overlay=0:0:eof_action=repeat:enable='lt(t,0.31)'[v0];"
       f"[v0][1:v]overlay=0:0:shortest=1:enable='gte(t,{t_end})'[v]",
       '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '9M', '-bufsize', '18M', '-pix_fmt', 'yuv420p',
       '-r', '30', '-c:a', 'copy', '-movflags', '+faststart', f'/tmp/qa/{i}_fixed.mp4']
subprocess.run(ffm, check=True)
print('ok', i)
