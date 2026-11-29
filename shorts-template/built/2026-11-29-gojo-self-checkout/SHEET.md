# Gojo Can Stop Anything. The Self-Checkout Says 'Unexpected Item'. (Anime vs Real Life Ep 3 redo, built 29 Nov 2026)

**Status: BUILT, silent. Waiting on Muse to add the music cut and post Private.** Nothing has been uploaded. The old
Ep 3 (ZbFSHs3BsHI) was not touched.

| | |
|---|---|
| File | `gojo-self-checkout.mp4` |
| Title (his, unchanged) | `Gojo Can Stop Anything. The Self-Checkout Says 'Unexpected Item'. #shorts #jujutsukaisen #anime` |
| Headline on the card | What can't Gojo stop?! Infinity blocks every attack in Jujutsu Kaisen — then the self-checkout says "unexpected item"! |
| Series | Anime vs Real Life, Episode 3 |

**Description**

```
Gojo's Infinity stops a volcano, a punch and a swarm of curses. It does not stop the bagging area.
Anime vs Real Life, Episode 3.

Music: MONTAGEM GLORIA (Slowed) — Rushex, Avenxir & Montagem
```

**Pinned comment:** `What beats Gojo first: the self-checkout, the printer or the parking machine?`

## How the brief was read

Muse's note said "Redo it in the channel style", "same rule as the template lane", no generated imagery, and "the
real-life side anime-style so both sides sit in one visual world". There was no script or series file for this
episode in the repo. So it is built as a **card-format Short** like the template ones: one headline, five pictures,
no voice. If "channel style" meant a voiced Short with his lines, this is the wrong shape and the pictures below
still stand as its sourcing.

## Pictures: all real, none generated

| Slot | File in `sources/` | What it is | Treatment | Shown at |
|---|---|---|---|---|
| Background | `jjk_Showing_Jogo_the_Infinity_Anime.png` | Jujutsu Kaisen anime, episode 7 | colour, crop 146,0 to 753,1080 | 1.78x (background) |
| Panel 1 | `jjk_Gojo_brushing_off_Jogos_volcanic_attack_Anime.png` | episode 7: Gojo walks out of Jogo's blast | colour | 0.5x |
| Panel 2 | `jjk_Clones_stopped_by_the_Infinity_Anime.png` | episode 26: two punches stopped | colour | 0.5x |
| Panel 3 | `jjk_Infinity_barrier_keeping_Fly_Heads_away_Anime.png` | episode 27: the curse swarm kept off | colour | 0.5x |
| Panel 4 | `co_ica.jpg` | real photo: a row of self-checkouts | anime-look filter | 0.45x |
| Panel 5 | `co_tesco1.jpg` | real photo: one self-checkout and its bagging area | anime-look filter | 0.5x |

The anime frames are from the Jujutsu Kaisen Wiki, which files each under its episode. The two photos are from
Wikimedia Commons and need no credit: "Self checkout station (Ica Supermarket).JPG" is CC0, "Self-service checkout in
Tesco in Poland.jpg" is public domain.

**The anime-look filter** is how the real-life side sits in the same world without generating anything: the real
photo is smoothed into flat colour and given soft ink edges in code (`cel()` in `shorts-template/build.py`). Every
object in the picture is the one in the photo. A first version of the filter looked speckled and cheap and was thrown
out before the build.

**Two things he may want changed:** a small TESCO logo is readable on the screen in panel 5, and the background shows
Gojo's hair and blindfold above the card but not much of his face.

## Build report

`python3 shorts-template/build.py <this folder>/config.json`

| Gate | Result |
|---|---|
| ffprobe | h264, 1080x1920, 30 fps, 420 frames, 14.000 s. **No audio stream**: the music cut is still not in the repo. |
| Frame strip, 6 timestamps, viewed | PASS: panels 1 to 5 in order, glitch seen on the cut at 5.65 s, card and background constant |
| Every panel viewed before use | PASS |
| Enlargement | PASS for panels (all shrunk). Background 1.78x, the logged exception. |
| Crops registered | PASS: `parts/used-panels.md` |

## After posting (Muse fills in)

Video ID: · Notices Studio shows: · Thumbnail served image checked:
