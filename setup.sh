#!/usr/bin/env bash
# One-time setup in a fresh cloud session. Run from the repo root: bash setup.sh
# The render scripts expect their folders at /home/claude/<name>, so we link them there.
set -e
REPO="$(cd "$(dirname "$0")" && pwd)"
mkdir -p /home/claude
for d in fx story q3 ep01 captions; do
  if [ -e "/home/claude/$d" ] && [ ! -L "/home/claude/$d" ]; then mv "/home/claude/$d" "/home/claude/$d.bak.$(date +%s)"; fi
  ln -sfn "$REPO/pipeline/$d" "/home/claude/$d"
done
mkdir -p "$REPO/pipeline/story/out2" "$REPO/pipeline/q3/out2" "$REPO/pipeline/story/audio"

# Fonts (same paths the code uses)
install_font () { [ -f "$2" ] || { sudo mkdir -p "$(dirname "$2")" 2>/dev/null || mkdir -p "$(dirname "$2")"; sudo cp "$REPO/pipeline/fonts/$1" "$2" 2>/dev/null || cp "$REPO/pipeline/fonts/$1" "$2"; }; }
install_font Anton-Regular.ttf /usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf
for w in Black Bold SemiBold; do install_font InterDisplay-$w.otf /usr/share/fonts/opentype/inter/InterDisplay-$w.otf; done
install_font DejaVuSansMono.ttf /usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf
install_font DejaVuSansMono-Bold.ttf /usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf

python3 -c "import PIL, numpy, openpyxl" 2>/dev/null || pip install --quiet --break-system-packages pillow numpy openpyxl
command -v ffmpeg >/dev/null || { sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg; }
echo "setup ok: $REPO"
