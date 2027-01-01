#!/usr/bin/env bash
# Setup online ONLY; never sends narration or reference audio.
# Usage: bash setup_voxcpm2.sh /absolute/path/to/model-cache
set -euo pipefail
ROOT="${1:?Specify model cache directory with at least 4GB free}"
mkdir -p "$ROOT/voxcpm2-gguf" "$ROOT/voxcpm2-runtime"
MODEL="$ROOT/voxcpm2-gguf"; RUNTIME="$ROOT/voxcpm2-runtime"
BASE=https://huggingface.co/ggml-org/VoxCPM2-GGUF/resolve/7ea3060b0878d56dc14325b24daadd18de7a943c
get(){ out="$1"; url="$2"; sha="$3"; if test -f "$out" && printf '%s  %s\n' "$sha" "$out" | sha256sum -c -; then return; fi; curl --fail --location --retry 2 --connect-timeout 15 --output "$out.part" "$url"; printf '%s  %s\n' "$sha" "$out.part" | sha256sum -c -; mv "$out.part" "$out"; }
get "$MODEL/VoxCPM2-Q8_0.gguf" "$BASE/VoxCPM2-Q8_0.gguf" b09cd3afab454f23922632fd474aa0d5d667e128e8bf36e81e77ec7e71fac64b
get "$MODEL/mmproj-VoxCPM2-BF16.gguf" "$BASE/mmproj-VoxCPM2-BF16.gguf" 2d0be367461d11e12a8544487491936a8f1d61d70d5313bb25dd50a4693be2ee
get "$RUNTIME/llama-b13880.tar.gz" https://github.com/ggml-org/llama.cpp/releases/download/b13880/llama-b13880-bin-ubuntu-x64.tar.gz 968a0f3ce8e134d4495c13cbe3eedbbbd3f41e5955024181b2bdbf8d9d5cb2f6
tar -xzf "$RUNTIME/llama-b13880.tar.gz" -C "$RUNTIME"
echo 'OK. Run voxcpm2_offline.py with these exact local files; do not use -hf at inference.'
