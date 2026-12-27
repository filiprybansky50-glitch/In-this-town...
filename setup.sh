#!/usr/bin/env bash
# Installs everything make.py needs. Safe to run again.
# Also needs: ffmpeg, Node with Playwright + Chromium, and the Inter font.
set -euo pipefail
cd "$(dirname "$0")"
[ -d node_modules/three ] || npm install --no-fund --no-audit
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip -q install -r requirements.txt
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get(){ [ -s "$1" ] || { curl -fsSL -o "$1.part" "$B/$2" && mv "$1.part" "$1"; }; }
get kokoro.onnx kokoro-v1.0.onnx
get voices.bin voices-v1.0.bin
