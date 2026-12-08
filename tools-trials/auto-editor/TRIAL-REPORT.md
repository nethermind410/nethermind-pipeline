# Auto-Editor trial — nnethermind — 8 Dec 2026

TRIAL ONLY. Nothing published, no Short built.

## Question
Can Auto-Editor (github.com/WyattBlue/auto-editor) strip dead space from a real
nnethermind video on this VM, and export a usable timeline, as a pre-edit step
for on-camera footage (the weekly defence rant)?

## Licence
Unlicense — confirmed from the installed package metadata
(`auto_editor-31.12.0.dist-info`: `License: Unlicense`). No restrictions on
commercial use.

## Setup
- `python3 -m venv venv && ./venv/bin/pip install auto-editor` (see setup.sh)
- Installed version: **31.12.0** (`auto-editor --version` → 31.12.0)
- No faults during install. One operator error on first launch (`/usr/bin/time`
  does not exist on this VM) — the run was relaunched without it; not a tool fault.

## Source file (same file as the AutoClip trial)
- `~/workspace/goals/monetising-my-youtube-channel-nnethermind/studio/output/hercules-final/hercules-final.mp4`
- Duration **434.5s** (ffprobe), size 252,154,511 bytes, 1920×1080 h264 + AAC.
  A finished long-form essay render with a continuous music bed under the voice.

## Run (default settings)
Command:
```
./venv/bin/auto-editor <source> --output auto-editor-test-hercules-20261208.mp4
```
- Exit 0. Auto-Editor's own log line: `Finished. took 978.7 seconds (0:16:19)`
- Output: `auto-editor-test-hercules-20261208.mp4` in this folder,
  85,617,282 bytes, ffprobe-verified: h264 1920×1080 + AAC, duration **434.2s**.

## Result
- Input 434.5s → output 434.2s. **Time cut: 0.3s.**
- A Premiere timeline export was also produced
  (`./venv/bin/auto-editor <source> --export premiere --output auto-editor-timeline-hercules-20261208.xml`,
  exit 0, instant): the XML contains **one single clipitem, in 0 → out 13026
  frames @30fps (434.2s)** — i.e. no internal cuts at all.
- Why so little was cut, verified mechanically: ffmpeg `silencedetect`
  (noise=-50dB, min duration 0.5s) finds **0 silences in the source** and
  **0 silences in the output**. This source is a tightly edited essay with a
  continuous music bed, so at Auto-Editor's default threshold there is
  essentially no dead space in it to remove. The tool behaved correctly on
  material that has nothing for it to do.
- Clean-join spot check: **not applicable, stated plainly** — the timeline has
  no internal cut points (one uncut segment), so there is no join to inspect.
  Whether it cuts true dead air cleanly (no clipped words) is **not
  demonstrated by this trial**, because no on-camera rant recording with real
  pauses exists in the workspace to test on, and the trial brief required the
  same source file for both tools.

## Verdict: PASS (mechanical) — with the caveat above
- Install, run, video output and Premiere timeline export all verified working
  on this VM, licence unrestricted.
- Processing cost is real: 978.7s to process a 434.5s file (≈2.25× realtime)
  on this shared-CPU VM, most of it the full re-encode.
- Its value for the rant use-case is plausible but **unproven** until it is run
  on actual on-camera footage with pauses. That test should use the first real
  defence-rant recording, not another finished essay.
