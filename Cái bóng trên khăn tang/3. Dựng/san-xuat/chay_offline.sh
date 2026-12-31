#!/usr/bin/env bash
# Tách mạng bằng kernel, không chỉ tắt cờ telemetry. Dừng nếu không kiểm chứng được.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
: "${VIENEU_ENV:?Cần đường dẫn virtualenv VieNeu đã cài}"
: "${VIENEU_DIR:?Cần thư mục model đã tải}"
PY="$VIENEU_ENV/bin/python"; test -x "$PY"
ROOT="$VIENEU_DIR/offline-home"; mkdir -p "$ROOT"
OUTER="$(readlink /proc/self/ns/net)"
# Không đưa biến proxy, token hay bí mật của môi trường vào tiến trình đọc truyện.
exec unshare --user --map-root-user --net -- env -i \
  PATH="$VIENEU_ENV/bin:/usr/bin:/bin" HOME="$ROOT" \
  LC_ALL=C.UTF-8 LANG=C.UTF-8 PYTHONUNBUFFERED=1 \
  HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_DATASETS_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 \
  HF_HOME="$VIENEU_DIR/hf" VIENEU_DIR="$VIENEU_DIR" \
  OUTER_NETNS="$OUTER" OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=2 \
  "$PY" "$HERE/kiem_offline.py" "$@"
