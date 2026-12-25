#!/bin/bash
# Full Myth vs Fact / silent Drawing Basics build: compose, loudness, cover. Usage: tools/mf/make.sh mf33 | db28
set -e
cd "$(dirname "$0")/../.."
ID=$1; SP=tools/mf/specs/$ID.json; [ -f "$SP" ] || SP=tools/db/specs/$ID.json
python3 tools/mf/mf_compose.py "$SP" "v/$ID.mp4"
LIM=0.7 python3 tools/loud.py "v/$ID.mp4"
cp "v/${ID}_cover.jpg" "v/$ID.jpg"
echo "MADE $ID $(stat -c %s "v/$ID.mp4")"
