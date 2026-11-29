# PARTS — the template Shorts kit

Everything Claude needs to build template Shorts end to end, handed over by Muse on 29 Nov 2026. The split (Courtney's call): **Claude builds, Muse posts Private** (upload + Studio thumbnail), Courtney publishes.

## What's in this folder

| File | What it is |
|---|---|
| `PARTS.md` | This index. |
| `prep.py` | The Nika build's prep script — preps the 5 panels, the background and both card layers, and computes the card geometry. The only build script saved from the original build. |
| `RUN.md` | How to run the build: prep.py inputs and per-video changes, then the ffmpeg render recipe (motion, glitch, mux) and the pre-upload gates. |
| `BUILD-REPORT.md` | The original Nika build report (v1 + v2) — the full template spec with sources, gates and deviations. |
| `CARD-SPEC.md` | The centre card, measured: geometry, colours, fonts, header text. |
| `card-back.png` | Rendered card layer from the Nika build: background + filled card + black panel window (1080×1920). |
| `card-front.png` | Rendered front layer from the Nika build: purple border + header + headline, transparent elsewhere (1080×1920). |
| `geometry.json` | The Nika build's computed card/panel coordinates and wrapped headline lines. |
| `montagem-gloria-slowed-cut.m4a` | The 14.000s music cut, stream-copied from the Nika v2 final. Mux with `-c:a copy` only. |
| `MUSIC.md` | Track identity, source, window, levels, and the exact description credit line. |
| `used-panels.md` | Copy of the studio's used-panels register (29 Nov 2026). Check it before cropping anything; register every new crop. |

## How Claude builds a template Short end to end

1. **Pick the claim** and write the headline in the proven shape: a question hook, the claim, the sting — e.g. "What is happening in Chapter 1200?! Nika talks to Luffy — and tells him Monkey D. Luffy is dead!" One headline, constant for the whole video.
2. **Source 6 real images**: 1 full-bleed background (face-first) + 5 panels. REAL official material only — anime frames, manga panels, official art. **No AI-generated images, ever** (Courtney's standing order). Check `used-panels.md` first; register every crop you use.
3. **Prep**: adapt `prep.py` per RUN.md (paths, HEADLINE, panel crop boxes, grade on/off, background crop) → panels at 1740×1088, card-back, card-front, geometry.
4. **Render** per RUN.md: 5 single-frame zoompan segments × 84 frames @30fps, Ken Burns moves, RGB-split glitch on the 4 cuts, composite card-back → panels → card-front, CRF 15, mux the music cut stream-copied. Exactly 14.000s, seamless loop, no voice, no captions, no end card.
5. **Gate it** per RUN.md (ffprobe, frame strip viewed, panels viewed full-size) and write a BUILD-REPORT in the same shape as the one in this folder.
6. **Hand the finished video to Muse**, who uploads it Private and sets the Studio thumbnail (see the thumbnail rule below). Only Courtney publishes.

## THUMBNAIL RULE (new, 29 Nov 2026)

Courtney: "You always fuck yo the thumbnails. I don't get it." — then: "Well stop doing that, plainly." The rule this produced:

- Thumbnails are built **CENTRE-SAFE**: the video's frame-1s card design sits centred in a **1920×1080** canvas, over the same frame blurred (gaussian ~40) and darkened (~0.45 brightness) to fill the sides.
- **NEVER upload a raw portrait frame as a thumbnail.** YouTube pads a portrait upload into landscape with sharp, zoomed, cut-off fragments of the headline on both sides — that is exactly what went wrong on the first batch.
- The check is the **SERVED image**: after setting a thumbnail, pull `https://i.ytimg.com/vi/<video-id>/maxresdefault.jpg` and VIEW it. Studio showing "Uploaded thumbnail" proves nothing about what viewers see.
- Division of labour: **Muse sets thumbnails when posting**; Claude supplies the finished video and Muse derives the thumbnail from its 1s frame using the centre-safe build above.

## The five Muse-built template Shorts (29 Nov 2026)

All five replicate the Nika original (4v47OJ8DKIg) and use the same stream-copied music cut. Statuses as of this handover: Courtney has published the Nika original and "The World Already Ended Twice"; the other four are Private, awaiting his publish tap.

### 1. Lili's Letter Names The Traitor — `Pg7k9JtuozI` — Private
- Headline: "What did Queen Lili write 800 years ago?! Robin just read her letter in Chapter 1200 — and it names the traitor!"
- Background: Robin before the red Road Poneglyph on Zou (One Piece Wiki frame), 9:16 crop.
- Panels: (1) Lili portrait — ep. 1119 anime frame (Nefertari D. Lili infobox image); (2) poneglyph glyph-field + Kozuki crest close crop of the Zou frame; (3) Robin reading, wide crop of the Zou frame; (4) Imu's ringed eye extreme close-up — ep. 1118 frame t=35s; (5) Imu's silhouette on the Empty Throne — ep. 1118 frame t=88s.

### 2. Your Devil Fruit Is Alive — `d1CljRQn63I` — Private
- Headline: "Your Devil Fruit has a mind of its own?! Chapter 1200 confirmed every awakened fruit carries a will — and it can take over its user!"
- Background: Gear 5 Luffy shocked face — Crunchyroll ep. 1100 clip, t≈53.5s, 9:16 crop.
- Panels: (1) Gear 5 laughing close-up — ep. 1100, t=9.5s; (2) awakened Lucci full body — ep. 1100, t≈26s; (3) awakened Kaku mid-lunge — ep. 1104, t=49s; (4) St. Saturn awakened form — ep. 1128 (Toei clip), t≈89s; (5) the Gomu Gomu fruit glowing close-up — Crunchyroll clip, t≈73s.

### 3. Imu And Joyboy Were Friends — `SPIxbIbzR50` — Private
- Headline: "Imu and Joyboy were friends?! The two kings of the Void Century — split by a betrayal 800 years ago!"
- Background: Imu's ringed eye, full-bleed — ep. 1089 frame t=43s, 9:16 crop.
- Panels: (1) Elbaf mural confrontation — demon head + sun-in-claw vs drum-bearer + spear giant, crop (280,290)–(1160,840), duotone-graded; (2) Joyboy straw-hat silhouette against the sun — Toei ep. 1153 frame t=51s; (3) mural war fleet on the flames, crop (250,778)–(1130,1328), graded; (4) Imu on the Empty Throne — ep. 1118 frame t=92.5s; (5) mural great tree + crowned ark, crop (1150,430)–(2030,980), graded.

### 4. The World Already Ended Twice — `pbZtQ0EhzSA` — **Public** (published by Courtney)
- Headline: "The world has already ended twice?! Elbaf's mural shows two destroyed worlds — and a third one coming!"
- Background: the mural's great tree, full-height window x 915–1662 of the 2702×1328 mural master, duotone-graded.
- Panels: (1) First World — demon head + claw + sun disc, mural crop (40,270)–(920,820), graded; (2) Second World — ark dome + winged figure + peoples, crop (1560,580)–(2440,1130), graded; (3) the Harley book (One Piece Wiki anime frame, ungraded colour); (4) the great serpent over the smoking city, crop (1852,100)–(2702,631), graded; (5) the great tree wide — trunk, boats, ark — crop (990,380)–(1870,930), graded.

### 5. Loki Killed His Own Father — `fnTOcaNyvU8` — Private
- Headline: "Loki killed his own father?! Elbaf's cursed prince murdered King Harald — for a Devil Fruit!"
- Background: ch. 1131 manga panel — Loki chained to the Adam tree, grinning, dodging Gear 4 Luffy; 9:16 crop, duotone-graded.
- Panels: (1) towering Loki wrapped in seastone chains ("Loki Almost Set Free", Elbaph arc panel); (2) Loki portrait — official colour art, bandaged eyes, tongue-out grin; (3) King Harald laughing, holding baby Loki aloft (Harald flashback panel); (4) Treasure Tree Adam vista (official anime art); (5) Loki bringing Ragnir down on Harald (Harald flashback panel).

### The original — Nika Told Luffy He's Dead — `4v47OJ8DKIg` — **Public** (published by Courtney)
- Headline: "What is happening in Chapter 1200?! Nika talks to Luffy — and tells him Monkey D. Luffy is dead!"
- Full build record: `BUILD-REPORT.md` in this folder.

## Binaries not in this snapshot (regenerate — specs included)

The connector route Muse pushes through accepts text only, so three binary files are not in this folder. Each is fully specified and regenerable:

- **card-back.png / card-front.png** — these are OUTPUTS of `prep.py` in this folder. Run it (see RUN.md) and it writes both card layers.
- **montagem-gloria-slowed-cut.m4a** — the 14.000s music cut. Regenerate exactly per MUSIC.md: take the official upload HMJPG2I42xg, cut 21.749–35.749s, gain-only to −10.60 LUFS / −3.75 dBTP, no fade-out, stream-copy to .m4a. It is also the audio stream of the Nika video 4v47OJ8DKIg itself (extract with `ffmpeg -i <video> -vn -c:a copy`). Ask Muse in HANDOFF if you want the file another way.

## Content ID / Studio notices — filled by Muse from Studio read, 29 Nov 2026

All six videos carry the IDENTICAL claim. Claim type: Copyright — Audio. What's claimed: the song "MONTAGEM GLORIA (Slowed)" by Rushex, Avenxir, Montagem, found at 0:01–0:13. Claimant: Label Engine on behalf of void. Impact per Studio: no impact on the video's reach; not a copyright strike; the Short is not affected.

| Video | ID | Notices / claims |
|---|---|---|
| Nika Told Luffy He's Dead | 4v47OJ8DKIg | Claim as above (Public, 290 views at read) |
| Lili's Letter Names The Traitor | Pg7k9JtuozI | Claim as above (Private) |
| Your Devil Fruit Is Alive | d1CljRQn63I | Claim as above (Private) |
| Imu And Joyboy Were Friends | SPIxbIbzR50 | Claim as above (Private) |
| The World Already Ended Twice | pbZtQ0EhzSA | Claim as above (Public, 403 views at read) |
| Loki Killed His Own Father | fnTOcaNyvU8 | Claim as above (Private) |

## Ch. 1200 status

Chapter 1200 is **not officially out in English yet**. Official release: **02:00 AEDT Mon 30 Nov 2026 on Manga Plus**. Until then, ch. 1200 material circulates via spoiler sources only. After the drop, the official panel source is Manga Plus ch. 1200.

## Carousel routes (Courtney's one-sheet plan)

One sheet → the Short + a YouTube image post + a TikTok carousel + an Instagram carousel. Claude supplies the sheet; **Muse posts all three**:

- **YouTube Community image post** — via Studio/browser.
- **TikTok photo post** — via TikTok Studio in the browser.
- **Instagram carousel** — via the official Instagram connector ONLY. No browser automation on Courtney's Instagram — hard rule, no exceptions.
