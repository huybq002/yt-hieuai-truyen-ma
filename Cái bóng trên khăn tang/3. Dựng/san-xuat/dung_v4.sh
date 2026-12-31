#!/usr/bin/env bash
# Dựng theo từng đoạn có voice và stem V4, giữ bản xem lại cho đến khi QA.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
E="$(cd "$HERE/../../../.claude/skills/hieuai-truyen-ma/engine" && pwd)"
V4="$(cd "$HERE/../../../.claude/skills/horror-sound-designer/scripts" && pwd)/mix_v4.py"
: "${VIENEU_ENV:?Môi trường V4/VieNeu}"
OUT="${VIDEO_OUT:-$HERE/../video-v4-review}"
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
FIRST="${1:-4}"; LAST="${2:-42}"; PY="${PYTHON_RENDER:-python3}"
# Chỉ render khi toàn bộ công đoạn chuẩn bị đoạn đó thành công; không bỏ qua lỗi.
for ((n=FIRST;n<=LAST;n++)); do
  printf -v nn '%02d' "$n"; D="$HERE/doan-$nn"
  echo "=== V4 ĐOẠN $nn ==="
  if [[ -s "$OUT/doan-$nn.mp4" ]]; then
    echo "Giữ đoạn đã xuất"; continue
  fi
  (
    cd "$D"
    "$PY" "$E/thoai.py"
    "$PY" "$E/moc.py" | tee ra/moc-v4.txt
    "$PY" "$E/am.py"
    "$VIENEU_ENV/bin/python" "$V4" ra
    "$PY" "$HERE/render_doan.py" "$D" "$D/ra/xem-v4" --preview
    # Bản cho SOI, chưa coi là đạt khi chưa kiểm từng cảnh và giọng.
    "$PY" "$HERE/render_doan.py" "$D" "$D/ra/picture-v4.mp4"
    ffmpeg -y -v error -i ra/picture-v4.mp4 -i ra/mix-v4.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT/doan-$nn.tmp.mp4"
    ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration -of json "$OUT/doan-$nn.tmp.mp4" > "$OUT/doan-$nn.probe.json"
    mv "$OUT/doan-$nn.tmp.mp4" "$OUT/doan-$nn.mp4"
  )
done
