# Qwen3-TTS trial — nnethermind voice — 8 Dec 2026

TRIAL ONLY. Nothing published, no Short built.

## Question
Can Qwen3-TTS (github.com/QwenLM/Qwen3-TTS) clone Courtney's voice locally and beat the
current benchmark on speed, at a pace inside the locked 160–180 wpm band?

Benchmark: CosyVoice 3 (VoiceStudio local, Fun-CosyVoice3-0.5B), approved by Courtney
("Perfect!!"). Same test line, same prompt segment. CosyVoice log
(studio/assets/voice/clone-test.log): tts_generate 148.0s, total 157.4s for the line,
output 5.04s long.

## Licence (checked before generating)
- Code: Apache-2.0 (repo LICENSE).
- Model weights: Hugging Face model card for Qwen/Qwen3-TTS-12Hz-0.6B-Base,
  cardData license field = "apache-2.0" (read via the HF API on 8 Dec 2026).
  The 1.7B-Base card also states apache-2.0. Commercial-safe. Trial proceeded.

## Setup
- Folder: studio/tools-trials/qwen3-tts/ (repo cloned --depth 1, venv inside it).
- pip installed torch CPU first, then `pip install -e ./repo`. The repo install pulled a
  CUDA torchaudio build that failed to load (OSError: libcudart.so.13). Fixed by
  force-reinstalling the CPU pair: torch 2.15.0+cpu, torchaudio 2.11.1+cpu.
- SoX binary is absent on this VM; qwen_tts warns about it but generation worked
  (audio loaded via soundfile/librosa path).
- Model used: Qwen/Qwen3-TTS-12Hz-0.6B-Base, device cpu, dtype float32.
  Model files total ~2.52 GB in the HF cache.
- First from_pretrained call took 660.7s wall clock, most of it the first-run model
  download. A warm load time was not separately measured.

## Clone prompt
- ref-segment-prompt-cut.wav (14.106s, 24 kHz mono) — the exact prompt segment used for
  the CosyVoice benchmark, re-cut from studio/assets/voice/prompt-cut.wav with
  ffmpeg -y -nostdin.
- Its transcript (from studio/assets/voice/run_clone_test.py): "His real name. Oda named
  him after the swirl on top of ramen — narutomaki. Look at his eyebrows. That's the
  swirl. Then Kishimoto started Naruto in the same magazine. Oda took one look and knew
  it was running for years."

## Results (run_trial.py, trial-results-20261208-035834.json)
| Line | Text | Gen time | Duration | Pace |
|---|---|---|---|---|
| line1 | Everyone's got Blackbeard wrong. He's already holding a third Devil Fruit. | 117.45s | 4.32s | 152.8 wpm — BELOW the 160–180 band |
| line2 | Oda named him after the swirl on top of ramen — narutomaki. | 106.11s | 3.84s | 171.9 wpm (11 spoken words) — inside the band |

- Speed vs benchmark: line1 generation 117.45s vs CosyVoice 148.0s for the same line —
  faster, but the same order of magnitude on this 1.5-CPU VM, not a step change.
- No speed changes or atempo were applied to any output.
- ffprobe verified both outputs: pcm_s16le, 24000 Hz, mono, audio stream present,
  durations 4.32s / 3.84s.
- Intelligibility check (faster-whisper small, local): line1 transcribed word-for-word;
  line2 transcribed with one ASR mis-hear ("All that named him" for "Oda named him").
  Both outputs are on-script speech, not noise or silence.
- Sound quality / likeness: NOT judged here. Courtney judges with his ears.

## Output files (local only — the pipeline repo holds no test audio, so none was committed)
- studio/tools-trials/qwen3-tts/qwen3-tts-test-line1-20261208-035834.wav
- studio/tools-trials/qwen3-tts/qwen3-tts-test-line2-20261208-035834.wav
- Benchmark for comparison: studio/assets/voice/courtney-clone-test-blackbeard-hook.wav
