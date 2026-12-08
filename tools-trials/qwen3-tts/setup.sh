#!/bin/bash
set -x
cd "$(dirname "$0")"
python3 -m venv venv
. venv/bin/activate
pip install -U pip --quiet
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -e ./repo
pip install soundfile librosa
echo SETUP_DONE
