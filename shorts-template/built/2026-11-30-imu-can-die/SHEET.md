# Imu Can Die (template Short, built 29 Nov 2026, for posting 30 Nov)

**Status: BUILT, with the music. Waiting on Muse to post Private.** Nothing has been uploaded.

| | |
|---|---|
| File | `imu-can-die.mp4` |
| Title | `Imu Can Die #shorts #onepiece #anime` |
| Headline on the card | Imu can die?! He just hit his limit — stay out of Mary Geoise and it kills him! |
| Playlist | One Piece (PLPldxRU8l25s) |
| Spoilers | Manga chapter 1198 |

**Description**

```
Tomorrow: Luffy's fruit was a lie.

In chapter 1198 Imu cuts down Loki, then admits he has hit his limit: if he does not get back to Mary Geoise soon,
his life is in danger. Spoilers for One Piece chapter 1198.

Music: MONTAGEM GLORIA (Slowed) — Rushex, Avenxir & Montagem
```

**Pinned comment:** `So who lands the hit that ends Imu: Luffy, Loki or Dragon? Tomorrow: Luffy's fruit was a lie.`

**Related video (long-form, always):** `Why Did Luffy Stop Using 2nd Gear?` (2FrDd8VD48U) now. Switch to the Haki flagship the day it is public.

## Checked fact

Opened on the One Piece Wiki, Chapter 1198 page, 29 Nov 2026: Imu takes a new form and cuts down Loki; in his own
thoughts he has reached his limit, and if he does not return to Mary Geoise soon his life is in danger.

## Pictures: all real, none generated

All from the One Piece Wiki, which names the chapter or episode on each file's page. The claim is from chapter 1198,
but **none of the pictures are**: Muse's builds have already used most of that chapter's Imu panels
(`parts/used-panels.md`), so these are from earlier in the same arc and none repeats a registered crop.

| Slot | File in `sources/` | From (per its wiki file page) | Crop | Shown at |
|---|---|---|---|---|
| Background | `Nerona_Imu_Manga_Color_Scheme.png` | colour cover art of Imu | 0,885 to 773,2259 | 1.4x |
| Panel 1 | `Imu_Further_Transformation.png` | Chapter 1191 | whole, centred 16:10 | 0.53x |
| Panel 2 | `Imu_Vs_Niddhoggr_Loki.png` | Chapter 1183 | whole, centred 16:10 | 0.42x |
| Panel 3 | `Imu_Struck_By_Niflheim.png` | Chapter 1178 | whole, centred 16:10 | 0.57x |
| Panel 4 | `Mary_Geoise_Elbaph_Arc.png` | Chapter 1178 | whole, centred 16:10 | 0.88x |
| Panel 5 | `Empty_Throne.png` | the anime, episode 886 | 0,300 to 1920,1500, colour | 0.45x |

Panels 1 to 4 have the duotone grade. Japanese text is left in (his rule, 29 Nov). The story the five tell: Imu's
monster form, the fight with Loki, Imu taking a hit, the place he has to get back to, and the throne standing empty.

## Build report

`python3 shorts-template/build.py <this folder>/config.json`

| Gate | Result |
|---|---|
| ffprobe | h264 1080x1920, 30 fps, 420 frames, 14.000 s; AAC audio, 14.000 s, stream-copied from `parts/montagem-gloria-slowed-cut.m4a` |
| Frame strip, 6 timestamps, viewed | PASS: panels 1 to 5 in order, glitch seen on the cut at 5.65 s, card constant |
| Background | Rebuilt once: the first crop hid Imu's face behind the card. Now his eye sits above it. |
| Every panel viewed before use | PASS |
| Enlargement | PASS: every panel is shrunk; background 1.4x |
| Crops registered | PASS: `parts/used-panels.md` |

## After posting (Muse fills in)

Video ID: FYk1gucJ2QI · Notices Studio shows: Copyright claim (MONTAGEM GLORIA (Slowed), owner allowing use, no channel impact); Community Guidelines no issues · Thumbnail served image checked: Private — served check runs after publish
