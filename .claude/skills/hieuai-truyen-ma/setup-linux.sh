#!/usr/bin/env bash
# Cài đồ nghề trên máy Linux (phiên Claude Code trên mây). Chạy lại được. Chỉ tải từ PyPI/npm chính thức.
# Mô hình giọng VieNeu (~2 GB) và dò chữ whisper (~1,6 GB) tự tải từ huggingface.co ở lần dùng đầu.
set -e; cd "$(dirname "$0")"
command -v ffmpeg >/dev/null || { echo "THIẾU ffmpeg → sudo apt-get install -y ffmpeg"; exit 1; }
command -v node >/dev/null || { echo "THIẾU Node.js"; exit 1; }
thu_pw(){ node --input-type=module -e "import {chromium} from './engine/pw.mjs';const b=await chromium().launch();await b.close()"; }
thu_pw 2>/dev/null || { echo "Đang tải Playwright + Chromium…"; npm install --no-audit --no-fund --silent; npx playwright install chromium; thu_pw; }
cai(){ [ -x "$1/bin/python" ] || python3 -m venv "$1"; "$1/bin/python" -m pip install -q --upgrade pip; "$1/bin/python" -m pip install -q "${@:2}"; }
A="$HOME/.venvs/hieuai-truyen-ma"; B="$HOME/.venvs/hieuai-truyen-ma-giong"
echo "Đang cài thư viện dựng hình…"; cai "$A" numpy scipy pillow faster-whisper==1.2.1 "av<17"
echo "Đang cài thư viện giọng đọc…"; cai "$B" vieneu==3.9.0 "tokenizers<0.23" numpy scipy pillow soundfile faster-whisper==1.2.1 "av<17"
echo "XONG."
echo "Dựng hình:  $A/bin/python scripts/tm.py <lệnh>"
echo "Giọng đọc:  $B/bin/python scripts/giong_vieneu.py <thư mục đoạn>"
