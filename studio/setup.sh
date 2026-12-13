#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
./setup.sh --install-only
test -x .studio-env/bin/python || python3 -m venv .studio-env
if ! sha256sum -c .studio-env/lock >/dev/null 2>&1; then
  .studio-env/bin/pip install -r studio/requirements.txt
  sha256sum studio/requirements.txt >.studio-env/lock
fi
mkdir -p .models/studio/tiny
while read -r hash file; do
  dest=.models/studio/$file
  if echo "$hash  $dest" | sha256sum -c - >/dev/null 2>&1; then continue; fi
  case "$file" in
    rvm.onnx) url=https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx ;;
    model_quantized.onnx) url=https://huggingface.co/Xenova/segformer_b2_clothes/resolve/main/onnx/model_quantized.onnx ;;
    tiny/*) url=https://huggingface.co/Systran/faster-whisper-tiny/resolve/main/${file#tiny/} ;;
    *) exit 1 ;;
  esac
  curl -fLsS --retry 3 "$url" -o "$dest.part"
  echo "$hash  $dest.part" | sha256sum -c -
  mv "$dest.part" "$dest"
done < studio/models.sha256
