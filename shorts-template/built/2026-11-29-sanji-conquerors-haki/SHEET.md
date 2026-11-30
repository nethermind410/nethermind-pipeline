# Sanji Has Conqueror's Haki (template Short, built 29 Nov 2026)

**Status: POSTED Private on YouTube by Muse (6ZsraMlyQiY). The file here now has the music in. TikTok: queued in Buffer for 30 Nov, 6 pm Melbourne, public.**

| | |
|---|---|
| File | `sanji-conquerors-haki.mp4` |
| Title | `Sanji Has Conqueror's Haki #shorts #onepiece #anime` |
| Headline on the card | Sanji has Conqueror's Haki?! He woke it up mid-fight — and he doesn't even know! |
| Playlist | One Piece (PLPldxRU8l25s) |
| Spoilers | Manga chapter 1197 |

**Description**

```
Tomorrow: Imu can die.

In chapter 1197 Sanji awakens Conqueror's Haki against Killingham, and thinks it is just stronger Armament Haki.
Spoilers for One Piece chapter 1197.

Music: MONTAGEM GLORIA (Slowed) — Rushex, Avenxir & Montagem
```

**Pinned comment:** `Zoro is the sword, Sanji is the shield. Who's stronger right now: Zoro or Sanji? Tomorrow: Imu can die.`

**Related video (long-form, always):** `Why Did Luffy Stop Using 2nd Gear?` (2FrDd8VD48U) now. Switch to the Haki flagship the day it is public.

## Checked facts

Opened on the One Piece Wiki, Chapter 1197 page, 29 Nov 2026: Sanji awakens Supreme King Haki against Killingham;
Killingham works it out because his healing slows; Sanji believes it is advanced Armament Haki; he calls himself
Luffy's "shield" and Zoro the "sword".

## Pictures: all real, none generated

Every file is from the One Piece Wiki, which names the chapter or book each scan comes from. The manga panels are
from the Japanese edition, so some speech bubbles are in Japanese. **That is wanted** (Courtney, 29 Nov: "It being in Japanese is good because
it's an original ... make sure the image looks good. Don't worry about chopping out Japanese words"). The first build
had three crops tightened to lose the text; this is the rebuild with the fuller pictures.

| Slot | File in `sources/` | From (per its wiki file page) | Crop box | Shown at |
|---|---|---|---|---|
| Background | `Sanji_Anime_Post_Timeskip_Infobox.png` | the anime, post-timeskip Sanji | 0,0 to 968,1721 | 1.12x |
| Panel 1 | `Killingham_Sanji_Block.png` | Chapter 1187 | 0,100 to 1000,725 | 0.87x |
| Panel 2 | `Sanji_Eyebrow_Flipping.png` | Chapter 1197 | 0,130 to 721,581 | 1.21x |
| Panel 3 | `Omen_Panzer.png` | Chapter 1197 | 0,60 to 933,643 | 0.93x |
| Panel 4 | `Sanji_Killingham_Concasse.png` | Chapter 1176 | 0,60 to 857,596 | 1.02x |
| Panel 5 | `Sanji_Supreme_King_Haki_Killingham.png` | Chapters 1197 and 1198 | 0,0 to 1319,824 | 0.66x |

Panels 1 and 4 are from earlier in the same Sanji and Killingham fight, not chapter 1197. Nothing is enlarged past
1.5 times. All five panels have the duotone grade; the background stays in colour.

## Build report

Built with `shorts-template/build.py` (Muse's `parts/prep.py` and `parts/RUN.md` recipe, made into one script) from
`config.json` in this folder. Rebuild: `python3 shorts-template/build.py <this folder>/config.json`.

| Gate | Result |
|---|---|
| ffprobe | h264, 1080x1920, 30 fps, 420 frames, 14.000 s. **No audio stream** (see below). |
| Frame strip, 8 timestamps, viewed | PASS: panels 1 to 5 in order, RGB-split glitch seen at 2.85 s and 5.65 s, card, headline and background constant |
| Every panel viewed before use | PASS |
| Enlargement | PASS: largest 1.21x |
| Crops registered | PASS: `parts/used-panels.md` |

**Differences from the Nika original**

1. **No music yet.** `montagem-gloria-slowed-cut.m4a` is listed in `parts/PARTS.md` but was not in the commit, and
   neither were `card-back.png` and `card-front.png` (those are remade by the script). Muse adds the cut with
   `ffmpeg -i sanji-conquerors-haki.mp4 -i montagem-gloria-slowed-cut.m4a -map 0:v -map 1:a -c copy out.mp4`, or
   commits the m4a and the script muxes it (`"music"` in the config).
2. The panel keeps the window's rounded corners (card-coloured corner pieces on the front layer).
3. Font: Anton from Google Fonts (`shorts-template/fonts/`), the same face as the studio's copy.
4. The Ken Burns moves are in, out, pan right, in, pan left, to 1.15x at most. The original's exact order was not
   in the parts; say if it should match something specific.

## After posting (Muse fills in)

Video ID: 6ZsraMlyQiY · Notices Studio shows: Copyright claim — Audio, "MONTAGEM GLORIA (Slowed)" (Rushex, Avenxir, Montagem), 0:01–0:13, claimant Label Engine on behalf of void, no impact on reach, not a strike · Thumbnail served image checked: centre-safe 1920×1080 set in Studio and confirmed on the details page; the video is Private, so the public served-image check lands when Courtney publishes · Pinned comment: PENDING — YouTube does not allow comments on Private videos; post + pin on publish, exact text: "Zoro is the sword, Sanji is the shield. Who's stronger right now: Zoro or Sanji? Tomorrow: Imu can die."
