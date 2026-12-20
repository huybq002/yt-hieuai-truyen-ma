#!/usr/bin/env bash
# Chạy MỘT LẦN, khi người dùng ĐỒNG Ý. Chỉ tải từ nguồn chính thức: npm (Playwright của Microsoft) và PyPI. Dành cho macOS.
set -e; cd "$(dirname "$0")"
thieu(){ echo "THIẾU $1 → $2"; exit 1; }
command -v node >/dev/null || thieu "Node.js" "tải bản LTS ở https://nodejs.org"
command -v ffmpeg >/dev/null || thieu "ffmpeg" "cài Homebrew ở https://brew.sh rồi gõ: brew install ffmpeg"
command -v python3 >/dev/null || thieu "Python" "https://www.python.org/downloads"
node --input-type=module -e "import {chromium} from './engine/pw.mjs';const b=await chromium().launch();await b.close()" 2>/dev/null || { echo "Đang tải Playwright + Chromium…"; npm install --no-audit --no-fund --silent; npx playwright install chromium; }
P="$(bash scripts/tim_python.sh 2>/dev/null || true)"
if [ -z "$P" ] || ! { "$P" -c "import mlx_whisper" 2>/dev/null || "$P" -c "import faster_whisper" 2>/dev/null; }; then
  echo "Đang tải thư viện Python…"; V="$HOME/.venvs/hieuai-truyen-ma"; [ -x "$V/bin/python" ] || python3 -m venv "$V"; "$V/bin/python" -m pip install -q --upgrade pip
  "$V/bin/python" -m pip install -q numpy scipy pillow "$([ "$(uname -m)" = arm64 ] && echo mlx-whisper || echo faster-whisper)"
fi
say -v '?' 2>/dev/null | grep -q '^Linh' || echo "CHÚ Ý: máy chưa có giọng Linh để làm giọng nháp. Vào Cài đặt hệ thống, tìm 'Giọng nói hệ thống', thêm giọng tiếng Việt Linh."
echo "XONG. Python: $(bash scripts/tim_python.sh). Lần dò chữ đầu tiên sẽ tự tải thêm khoảng 1,6 GB."
