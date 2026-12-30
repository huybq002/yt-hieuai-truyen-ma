#!/usr/bin/env bash
# Run after native mixer and renderer. Retain 900 original frames, normalize stereo mix.
set -euo pipefail
cd "$(dirname "$0")"
ffmpeg -hide_banner -y -i "$1" -i ra/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -af 'loudnorm=I=-14:TP=-1.5:LRA=11' -ar 48000 -c:a aac -b:a 320k -t 30 -movflags +faststart "$2"
