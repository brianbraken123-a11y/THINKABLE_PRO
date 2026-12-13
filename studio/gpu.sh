#!/bin/bash
# Optional local weights only. CPU installations never download Wan.
set -euo pipefail
cd "$(dirname "$0")/.."
command -v nvidia-smi >/dev/null || exit 1
free=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits | head -1)
(( free >= 16000 )) || exit 1
test -f .models/studio/wan/model_index.json || test "$(df -Pk . | awk 'NR==2{print $4}')" -gt 41943040
.studio-env/bin/pip install -r studio/requirements-gpu.txt
.studio-env/bin/python - <<'PY'
from huggingface_hub import snapshot_download
import torch
if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
    raise RuntimeError('Cannot use BF16 on this GPU')
snapshot_download('Wan-AI/Wan2.1-VACE-1.3B-diffusers',local_dir='.models/studio/wan')
PY
