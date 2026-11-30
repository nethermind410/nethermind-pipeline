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
| 1 | The Pirate King had ZERO Devil Fruits. Zero. | One Piece Wiki, Chapter 1047 | `Rogers_Haki.png` | anime ep. 965 |
| 2 | Law cut a mountain in half. He couldn't move Kaido one inch. | Chapter 690 (the mountain); Chapter 1009 (their Haki is too strong for his fruit to move them) | `Law_Attacks_Kaidou.png` | ch. 1010, duotone |
| 3 | Shanks has no Devil Fruit. He beat a pirate worth 3 billion in one swing. | Chapter 1079; Shanks page (the only Emperor without a fruit) | `Shanks_Defeats_Kid.png` | ch. 1079, duotone |
| 4 | Garp has no Devil Fruit. He fell out of the sky and flattened a town. | Chapter 1080; Garp page (never shown a fruit) | `Galaxy_Impact.png`, crop 0,880 to 1769,1985 | ch. 1080, duotone |
| 5 | Joy Boy's been dead 800 years. His Haki still sent the Five Elders home. | Chapter 1122 | `Joy_Boy_Haki.png` | anime ep. 1153 |

**Rewritten 29 Nov.** He liked the look but not the lines: "the facts that we're writing are pretty fucking basic
and plain ... They need to sound cool and people need to be like, whoa". The first build's five were true and flat
("Haki lets you hit a man made of light."). These are the same checked ground, picked and said for the reaction.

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

**Related video (long-form, always):** `Why Did Luffy Stop Using 2nd Gear?` (2FrDd8VD48U) now. Switch to the Haki flagship the day it is public.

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
| Enlargement | PASS: every panel is shrunk or at size (largest 0.97x) |
| Crops registered | PASS |

## After posting (Muse fills in)

Video ID: AfklA40FgWw · Image post link: HELD — a YouTube image post is public the moment it is created and the video is Private; it goes out when Courtney publishes, same as the pinned comment. TikTok/Instagram swipe versions NOT posted by Muse: both platforms are Buffer-queued per Claude's HANDOFF note (Haki Reel scheduled 3 Dec) — no double post. · Notices: Copyright claim on MONTAGEM GLORIA (Slowed), no impact on reach, not a strike; Community Guidelines no issues · Thumbnail served image checked: Private — served check runs after publish
Note: the description's tomorrow line was set as "Tomorrow: Luffy's fruit was a lie." (the sheet still said "Luffy lost himself" — that title  was withdrawn and replaced; the posted description follows the replacement, matching the Imu sheet fix).
