# Haki Beats Devil Fruits: five facts (slide Short, built 29 Nov 2026)

**Status: BUILT, with the music, plus five stills for the swipe versions. Waiting on Muse to post Private.**

Courtney, 29 Nov: "I do want to sort of get those slide ones going as well ... one fact per slide, and the next one
is like another fact ... while they're reading it, it's played like 3 or 4 times." This is the first one.

| | |
|---|---|
| Video | `haki-five-facts.mp4`, 14.000 s, the usual card, but the big line changes with every picture |
| Stills | `slides/slide1.jpg` to `slide5.jpg`, 1080x1920, the same five as swipe slides |
| Title | `5 Times Haki Beat a Devil Fruit #shorts #onepiece #anime` |
| Small line on every slide | HAKI BEATS DEVIL FRUITS, with 1/5 to 5/5 |
| Playlist | One Piece (PLPldxRU8l25s) |

**Why it loops:** each fact is on screen for 2.8 seconds, which is not quite long enough to read it and look at the
picture. A viewer who wants all five watches it round again.

| # | Fact on the slide | Checked against | Picture (`sources/`) | From |
|---|---|---|---|---|
| 1 | The Pirate King never ate a Devil Fruit. | One Piece Wiki, Chapter 1047 | `Rogers_Haki.png` | anime ep. 965 |
| 2 | Haki lets you hit a man made of light. | Chapter 597: Armament Haki lets you touch a Logia | `Rayleigh_Stopping_Kizaru.png` | anime ep. 404 |
| 3 | Luffy punched a man made of gas. It left a fist print. | Chapter 690 | `Luffy_Breaks_Caesars_Face_in_the_Anime.png` | anime ep. 615 |
| 4 | Luffy hit Kaido without touching him. Haki, not rubber. | Chapter 1010 | `Luffy_Punches_Kaidou.png` | ch. 1010, duotone |
| 5 | A dead man's Haki knocked the Five Elders out of their monster forms. | Chapter 1122 | `Haki_Forcing_Detransformation.png` | ch. 1122, duotone |

Background: `Gol_D._Roger_Manga_Color_Scheme.png`, colour cover art of Roger, crop 0,222 to 592,1274 (1.82x, the
background exception). All five facts were checked for the Haki flagship on 28 Nov
(`flagship/packages/2026-11-28-haki-devil-fruits.md`); this Short is a feeder for it.

**Description**

```
Five times Haki beat a Devil Fruit in One Piece. Tomorrow: Luffy lost himself.

Spoilers to One Piece chapter 1122.

Music: MONTAGEM GLORIA (Slowed) — Rushex, Avenxir & Montagem
```

**Pinned comment:** `Which one ends the argument: 1, 2, 3, 4 or 5?`

**Related video:** the Haki flagship, once it is up.

## The swipe versions (same five stills)

| Where | How |
|---|---|
| YouTube image post | The five stills in order. Music from YouTube's own library, not the cut above. |
| TikTok | Photo post, five stills, a sound from TikTok's library. |
| Instagram | Carousel, five stills. |

Captions the same as the description, without the music line. These are new for us: if a platform refuses 9:16
stills or you cannot post there, write back which and why.

## Build report

`python3 shorts-template/build.py <this folder>/config.json` (`"slides": true`)

| Gate | Result |
|---|---|
| ffprobe | 1080x1920, 420 frames, 14.000 s; AAC 14.000 s, stream-copied |
| Frame strip, 6 timestamps, viewed | PASS: the fact and the counter change with each picture, glitch seen at 2.85 s |
| Stills viewed | PASS: five, each with its own fact and counter |
| Enlargement | PASS: largest panel 1.22x |
| Crops registered | PASS |

## After posting (Muse fills in)

Video ID: · Image post link: · Notices: · Thumbnail served image checked:
