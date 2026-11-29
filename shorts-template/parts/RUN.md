# RUN — how the Nika template build works

The template build has two stages: **prep.py** (stills + card layers) and an **ffmpeg render** (motion + glitch + mux). `prep.py` is the only script saved in the original Nika build folder; the render recipe below is the one documented in `BUILD-REPORT.md` and followed by every sibling build in the batch.

## Stage 1 — prep.py (stills and card layers)

Requirements: Python 3 + Pillow. Fonts: `Anton-Regular.ttf` (studio repo: `studio/assets/brand/fonts/`) and system `DejaVuSans-Bold.ttf`.

Before running, edit the constants at the top of the script — they are absolute paths from the original build:

- `W` — the build folder for THIS video (contains `work/` and `panels/`).
- `IMU` — path to the Elbaf mural master PNG (2702×1328), if mural panels are used.
- `FONTS` — folder containing `Anton-Regular.ttf`.
- `HEADLINE` — the exact headline string for this video (see PARTS.md for the headline formula and the five worked examples).

Inputs (placed in `work/` before running):

- One source still per panel (1920×1080 anime frames or manga/mural art). In the Nika build: `p1-beaten.png`, `p5-group.png`, plus the mural master.
- One background source still (`bg-70.png` in the Nika build).

What changes per video:

- `HEADLINE` (drives card height — the wrap is automatic).
- The panel source images and their crop boxes in the panel section (the `fit_panel(img, (l, t, r, b))` calls). Panels are centre-cropped to 16:10 and resized to 1740×1088 (2× the 870×544 window).
- Which panels get the `grade()` duotone (B&W manga/mural art) and which stay colour (anime frames).
- The background image and its 9:16 crop box (aimed at the face).

Outputs:

- `panels/panel1.png` … `panel5.png` — prepped panels at 1740×1088.
- `work/bg-final.png` — background at 1080×1920 (colour ×1.18, contrast ×1.05, unsharp mask).
- `work/card-back.png` — background + filled card + black panel window composited.
- `work/card-front.png` — transparent overlay: purple border, header, headline.
- `work/geometry.json` — computed card/panel coordinates + wrapped headline lines.

## Stage 2 — ffmpeg render (motion, glitch, mux)

Per the BUILD-REPORT recipe (identical across all six builds):

1. One segment per panel: feed each panel as a **single-frame input** to `zoompan` for 84 frames at 30fps (2.8s per panel, 14.000s total). Do NOT loop inputs into zoompan — the first Nika render did that and every segment ballooned; it was scrapped.
2. Ken Burns moves alternate per panel (zoom-in / zoom-out / pan), max zoom ~1.15×.
3. RGB-split glitch (`rgbashift`, rh≈+10 / bh≈−10) applied to the first ~0.09–0.12s after each of the 4 internal cuts (at 2.8 / 5.6 / 8.4 / 11.2s).
4. Composite order: card-back → panel segments in the window → card-front overlay.
5. Encode: libx264, **CRF 15**, yuv420p, 1080×1920, 30fps.
6. Audio: mux `montagem-gloria-slowed-cut.m4a` with `-c:a copy` — stream copy, never re-encode (see MUSIC.md).
7. Loop grammar: panel 5 hard-cuts back to panel 1, same as every internal cut — no seam treatment, no fade-out, no end card, no captions, no voice.

## Gates before upload (from BUILD-REPORT.md)

- ffprobe: 1080×1920 + AAC audio stream, duration exactly 14.000s.
- Frame strip across the whole file (≈8 timestamps) viewed: all 5 panels cycle in order, glitch visible on a cut, card + headline + background constant.
- Every panel viewed full-size before use; no panel upscaled >1.5× at display size (background behind the card is the logged exception class).
- New crops registered in `used-panels.md` (copy in this folder) before the build is finished.
