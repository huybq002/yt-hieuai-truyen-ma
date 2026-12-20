#!/usr/bin/env bash
# In ra Python dùng được (cần numpy + scipy + pillow; có mlx_whisper/faster_whisper thì tốt nhất). Không cài gì. Chạy trên Mac và Git Bash của Windows.
c=("$TRUYENMA_PY"); for v in hieuai-truyen-ma hieuai-body-explainer '*'; do for p in "$HOME"/.venvs/$v/bin/python "$HOME"/.venvs/$v/Scripts/python.exe; do c+=("$p"); done; done; c+=("$(command -v python3)" "$(command -v python)")
for p in "${c[@]}"; do [ -n "$p" ] && [ -x "$p" ] && "$p" -c "import numpy,scipy,PIL" 2>/dev/null && { echo "$p"; exit 0; }; done
echo "KHONG_TIM_THAY: hỏi người dùng rồi mới chạy bộ cài của skill: Mac setup.sh, Windows setup.ps1" >&2; exit 1
