#!/usr/bin/env bash
# One-time setup per session: free voice (Kokoro) + free images (SD-Turbo) + ffmpeg.
set -e
pip install --break-system-packages -q kokoro-onnx soundfile 2>&1 | grep -v -i warning || true
python3 -c "import torch" 2>/dev/null || pip install --break-system-packages -q torch --index-url https://download.pytorch.org/whl/cpu 2>&1 | grep -v -i warning || true
pip install --break-system-packages -q diffusers transformers accelerate pillow scipy 2>&1 | grep -v -i warning || true
mkdir -p "$HOME/models"
for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do
  [ -s "$HOME/models/$f" ] || curl -sL -o "$HOME/models/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
which ffmpeg >/dev/null || (apt-get install -y -q ffmpeg >/dev/null)
echo "setup ok"
