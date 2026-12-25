#!/bin/bash
# Full Detail Decoded build in the studio look: render (2 processes, resumable), compose, loudness, cover.
# Usage: tools/dd/make.sh ddNN [framedir]      (run in the background: setsid nohup tools/dd/make.sh dd28 > /tmp/dd28.log 2>&1 &)
set -e
cd "$(dirname "$0")/../.."
ID=$1; FD=${2:-/tmp/$ID}; SP=tools/dd/specs/$ID.json; mkdir -p "$FD"
N=$(python3 -c "import json;s=json.load(open('$SP'));n=len(s['layers']);print(int((1.6+n*1.25+3.2)*24))")
MID=$(( (38 + N) / 2 ))
DD_TO=$MID python3 tools/dd/dd_blender.py "$SP" "$FD" 24 "${SPP:-8}" "${SC:-0.75}" > "$FD/r1.log" 2>&1 &
P1=$!
DD_FROM=$((MID + 1)) python3 tools/dd/dd_blender.py "$SP" "$FD" 24 "${SPP:-8}" "${SC:-0.75}" > "$FD/r2.log" 2>&1 &
P2=$!
wait $P1; wait $P2
echo "RENDERED $ID $(ls "$FD"/*.png | wc -l)"
python3 tools/dd/dd_compose.py "$SP" "$FD" "v/$ID.mp4"
LIM=0.7 python3 tools/loud.py "v/$ID.mp4"
cp "v/${ID}_cover.jpg" "v/$ID.jpg"
echo "MADE $ID $(stat -c %s "v/$ID.mp4")"
