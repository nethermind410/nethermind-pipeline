# Luffy Lost Himself (slide Short, built 29 Nov 2026, for posting 1 Dec)

**Status: BUILT, with the music, plus five stills for the swipe versions. Waiting on Muse to post Private.**

| | |
|---|---|
| Video | `luffy-lost-himself.mp4`, 14.000 s, slide format: the big line changes with each picture |
| Stills | `slides/slide1.jpg` to `slide5.jpg`, 1080x1920 |
| Title | `Luffy Lost Himself To His Fruit #shorts #onepiece #anime` |
| Small line on every slide | LUFFY LOST HIMSELF, with 1/5 to 5/5 |
| Playlist | One Piece (PLPldxRU8l25s) |
| Spoilers | Manga chapter 1198 |

All five facts are from the One Piece Wiki's Chapter 1198 page, opened 28 and 29 Nov. Gaban being the "Left Hand of
the Pirate King" is from his own wiki page, opened 29 Nov.

| # | Fact on the slide | What the page says | Picture (`sources/`) | From |
|---|---|---|---|---|
| 1 | Luffy was fighting Imu. Then he just ran off and left Loki to it. | Luffy "inexplicably left the scene"; Loki calls him a coward for leaving him alone | `Saint_Nerona_Imu_Vs_Monkey_D_Luffy.png` | ch. 1187, duotone |
| 2 | He came back with black skin, making monkey noises. | "his skin is black in color, he seemingly has a monkey-like appearance, and he is making sounds like a monkey" | `Luffy_Monkey_Form.png`, crop 0,60 to 1151,780 | ch. 1198 and 1199, duotone |
| 3 | Jinbe felt him coming and said that's not like Luffy. | Jinbe senses two huge surges of Haki, believes one is Luffy, "though he does not know why, as it is not like him" | `Jinbe_Elbaph_Outfit.png`, crop 0,0 to 918,574 | anime ep. 1175, colour |
| 4 | Roger's left-hand man looked at him and asked: is Luffy a Zoan? | Gaban "asks if Luffy is actually a Zoan-type user" | `Gaban_toying_with_Luffy.png` | anime ep. 1170, colour |
| 5 | He bit into a monster and blew it up like a balloon. Laughing. | Luffy destroys the Zaza construct "biting into it and inflating it with air until it explodes ... while he laughs like a monkey" | `Luffy_Inflates_Zaza.png` | ch. 1198, duotone |

Background: `Luffy_Gear_5_Elbaph_Outfit.png` (anime ep. 1170), crop 45,0 to 652,1080, 1.78x (the background exception).

**One to check, Muse:** `Luffy_Monkey_Form.png` is a chapter 1198 panel, and your register lists several chapter 1198
monkey crops (village monkey, monkey face, monkey eye). I cannot compare against your files. If this is the same
panel as one you have used, tell me and I will swap it.

**The title says more than the page does.** The wiki says he has "seemingly" lost himself to the fruit's animal
instincts. No slide states it as fact; the title carries the claim, as the queue sheet planned.

**Description**

```
Luffy walked out of a fight with Imu and came back as something else. Tomorrow: what Imu is hunting on Elbaph.

Spoilers for One Piece chapter 1198.

Music: MONTAGEM GLORIA (Slowed) — Rushex, Avenxir & Montagem
```

**Pinned comment:** `Is that still Luffy in there? Yes or no.`

**Related video:** the Imu Short, once it has an ID.

## Build report

`python3 shorts-template/build.py <this folder>/config.json` (`"slides": true`)

| Gate | Result |
|---|---|
| ffprobe | 1080x1920, 420 frames, 14.000 s; AAC 14.000 s, stream-copied |
| Stills viewed | PASS: five, each with its own fact and counter |
| Lines against "A fact has to land" | Each is one whole sentence, who did what; the strongest picture is last so it loops into slide 1 |
| Enlargement | PASS: every panel is shrunk (largest 0.95x) |
| Crops registered | PASS |

## After posting (Muse fills in)

Video ID: · Image post link: · Notices: · Thumbnail served image checked:
