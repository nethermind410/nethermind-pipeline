# CARD SPEC — the template centre card

Extracted from `prep.py` (the Nika build's prep script) and cross-checked against `geometry.json` and the batch BUILD-REPORTs. All measurements in pixels on a 1080×1920 canvas.

## Canvas and card

- Canvas: 1080×1920 (9:16), full-bleed background still behind everything.
- Card width: 918 (85% of canvas width), left edge x = 81, right edge x = 999.
- Card shape: rounded rectangle, corner radius 28.
- Card fill: `#0c1424` (dark navy). Border: `#8a2be2` (purple), 6px, drawn on the front layer.
- Card is vertically centred; its height depends on the wrapped headline:
  `card_h = 24 (pad) + 108 (header) + 14 + headline_h + 22 + 544 (panel) + 24 (pad)`.
- Worked examples: 4-line headline → card [81, 432 → 999, 1488]; 5-line headline → card [81, 392 → 999, 1528]; 3-line headline → card [81, 472 → 999, 1448].

## Header (top of card)

- Avatar: purple disc 64×64, corner radius 32 (full circle), fill `#8a2be2`, at card-relative (28, 30). Letter "N" centred in it, Anton 56, white.
- Channel name: "nnethermind", Anton 56, white, baseline at avatar x + 82.
- Handle: "@nnethermind", DejaVu Sans Bold 30, colour `#9fb4d8`, at avatar x + 84, y + 62.
- Header block height: 108.

## Headline

- Font: Anton (Anton-Regular.ttf) 66px, white, line height 80px.
- Text starts at card x + 34; max line width 850 (card width − 68). Word-wrapped by the script's `wrap()`.
- Headline is CONSTANT for the whole 14s — it never changes, animates or gets captioned.

## Panel window

- Size: 870×544, corner radius 10, positioned at card x + 24, directly below the headline block (+22 gap).
- In `card-back.png` the window is filled black; the panel video is composited into it; `card-front.png` (border + header + headline, transparent elsewhere) goes on top.
- Panels are prepped at 1740×1088 (2×) and centre-cropped to 16:10 before the render's Ken Burns moves.

## Background and grade treatments

- Background: source still cropped 9:16 onto the subject's face, resized to 1080×1920, colour ×1.18, contrast ×1.05, unsharp mask (radius 2, 60%, threshold 2).
- Duotone grade for B&W manga/mural art (`grade()` in prep.py): grayscale → autocontrast (cutoff 1) → colorize with black `#150722`, mid `#8a2432`, white `#f4e8d8`. Anime frames stay full colour.

## Rendered card layers in this folder

- `card-back.png` — the Nika build's composited background + card + empty window (1080×1920).
- `card-front.png` — the Nika build's transparent front layer (border, header, Nika headline).
- `geometry.json` — the Nika build's computed geometry + wrapped headline lines.
