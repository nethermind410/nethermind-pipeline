#!/usr/bin/env bash
# IndexTTS2 GHA pipeline: install (CPU torch) -> checkpoints -> generate.
# Every phase is logged by the workflow step (tee -> run.log, committed back).
# On any failure: writes status.json {state: failed, phase: N} and exits.
cd "$(dirname "$0")" || exit 99
set -x

fail() {
  python3 -c "import json; json.dump({'state':'failed','phase':$1}, open('status.json','w'))" 2>/dev/null || \
    printf '{"state":"failed","phase":%s}\n' "$1" > status.json
  exit "$1"
}

echo "=== phase 0: env ==="
python3 --version || fail 1
df -h / | tail -1
free -m | head -2
nproc

echo "=== phase 1: venv + CPU torch ==="
python3 -m venv .venv || fail 11
# shellcheck disable=SC1091
. .venv/bin/activate
pip install --upgrade pip || fail 12
pip install torch==2.8.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cpu || fail 13
python - <<'EOF' > constraints.txt || fail 14
import torch, torchaudio
print(f"torch=={torch.__version__.split('+')[0]}")
print(f"torchaudio=={torchaudio.__version__.split('+')[0]}")
EOF
cat constraints.txt

echo "=== phase 2: official index-tts install ==="
git clone --depth 1 https://github.com/index-tts/index-tts.git index-tts-src || fail 21
pip install -e ./index-tts-src -c constraints.txt || fail 22
python -c "from indextts.infer_v2 import IndexTTS2; print('IMPORT_OK')" || fail 23

echo "=== phase 3: checkpoints (IndexTeam/IndexTTS-2) ==="
pip install -q "huggingface_hub[cli]" || fail 31
huggingface-cli download IndexTeam/IndexTTS-2 --local-dir checkpoints || \
  hf download IndexTeam/IndexTTS-2 --local-dir checkpoints || fail 32
ls -la checkpoints

echo "=== phase 4: generate ==="
python gen_indextts2.py || fail 41

echo "=== run_all OK ==="
