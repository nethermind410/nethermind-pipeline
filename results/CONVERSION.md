# Views into subscribers (Claude's job from 29 Nov 2026)

Courtney, 29 Nov: "So the views are already coming, and the gap is turning them into subs. That's your job".

## Where it stands

| | Number | From |
|---|---|---|
| Subscribers | 58 | vidIQ, the connected channel, 29 Nov |
| Views, all time | 65,426 across 56 videos | same |
| Subscribers per 1,000 views, all time | 0.89 | 58 / 65.4 |
| Subscribers per 1,000 views, last 28 days | 0.49 | Muse, `HANDOFF.md` studio state, 27 Nov |
| Benchmark Muse uses | 1.91 | same |
| Six recent Shorts | about 2,900 views, 0 comments, 0 shares, 0 confirmed subs | same |

Outside figures do not agree with each other (one report says about 1.7 subscribers per 1,000 Shorts views, another
0.5 to 5 per 1,000, a third 3 to 8), and all are from tool vendors. So the target is our own number: **get the 28-day
rate from 0.49 to 1.9**, and judge every change against our own videos.

## What the 30 Nov pull found

One vidIQ pull on 30 Nov 2026 (5 credits, Studio numbers, 1 Sep to 30 Nov, by video). 74 videos, 76,335 views, 58
subscribers gained on a video. That is **0.76 per 1,000 views**. The full table is at the bottom.

| Kind | Videos | Views | Subs gained | Per 1,000 |
|---|---|---|---|---|
| Anime and manga | 20 | 41,459 | 24 | 0.58 |
| Marvel | 14 | 18,738 | 20 | 1.07 |
| Not public now (title not readable) | 6 | 4,896 | 10 | 2.04 |
| DC | 2 | 2,028 | 2 | 0.99 |
| Pixel "Nether" | 1 | 505 | 1 | 1.98 |
| Gaming | 2 | 3,264 | 1 | 0.31 |
| Everything else, 29 small videos | 29 | 5,445 | 0 | 0 |

1. **No video is a subscriber machine.** The most any one made is 5. The 58 are spread over 34 videos, one or two
   each. 40 videos made none.
2. **The biggest video barely converted.** "Jujutsu Kaisen Was Supposed to End in 2023": 11,882 views, 5
   subscribers, 0.4 per 1,000. Views alone did not make followers.
3. **Comics converted about twice as well as anime per view** (1.07 against 0.58), and Marvel, DC and gaming
   together made 23 of the 58. So about four in ten of today's subscribers followed for something the channel no
   longer makes. Expect them to be quiet on anime uploads.
4. **The titles at the top share one shape, in both subjects: "the thing you know was not always that".** Wolverine
   Wasn't Always a Mutant (5 from 1,355 views, 3.7 per 1,000), Doctor Doom's Face Wasn't Always Ruined (3, 2.3), One
   Piece Was Supposed to End in 2002 (2, 2.0), Luffy's Fruit Was Never Gum Gum (2, 1.0), Jujutsu Kaisen Was Supposed
   to End in 2023 (5). These are counts of 2 to 5, so this is a hint, not a result.
5. **The long videos did not convert.** "Why Did Luffy Stop Using 2nd Gear?": 2,297 views, 1 subscriber, 21.6% of it
   watched on average. The Batman essay: 848 views, 1. Two videos is too few to judge long-form.
6. **Shares and comments are close to zero everywhere.** No video has more than 4 shares or 3 comments.

What this cannot show: subscribers who followed from the channel page or search without a video being credited, and
the six videos that are no longer public, whose titles could not be read.

## Why a viewer does not subscribe (checked against the 30 Nov pull)

1. **The channel page does not say what it is.** A viewer who taps through from a Hulk Short finds One Piece essays,
   rain ambience loops, a new-anime roundup and GTA. There is no one thing to subscribe to.
2. **Most Shorts end finished.** One fact, told, done. Nothing is promised next, so following gains the viewer nothing.
3. **The pieces that chained did best on views.** The Jujutsu Kaisen ending Short (11,882) was followed by two
   sequels that named it in their descriptions ("Part 2 to our Jujutsu Kaisen ending Short"): 1,699 and 3,729, both
   above the channel's usual 1,585. **Found 30 Nov: the chain made views, not followers.** The first made 5 subscribers, the
   two sequels 0 and 1.
4. **Nothing asks for a reply.** Zero comments on six Shorts. A viewer who comments has started a relationship; one
   who swipes has not.
5. **No Short points at a long video.** `linked_long_video_id` is empty on all 44 rows of `titles-current.csv`.

## What changes now, in the lanes Claude writes

| Lane | Change | Where it is written |
|---|---|---|
| Template Shorts and carousels | Made as a daily run on one subject at a time (this week: One Piece, Elbaph). The pinned comment and the first line of the description name tomorrow's claim. A carousel's last slide does the same. | `shorts-template/README.md` |
| Daily Short | Comes in pairs or threes when the subject holds it: the last line opens the next one, and the next one's description names the first. A stand-alone ends on a pick-a-side question instead of a moral only. | each file in `shorts/` |
| Flagship | Ends on the debate question, then the end screen names one next video. Its companion Short sends people to it. Already in the brief. | `flagship/` |
| Every sheet | Carries a pinned comment written to be answered in a word or two, and the related video to set. | the sheet |

None of this adds "subscribe" to a script. The reason to follow is that the next piece is already promised.

## What Claude drafts for Courtney and Muse to apply

These are on the channel itself, so they are his to approve and Muse's to set.

1. **One line that says what the channel is**, for the banner and the top of the description. Draft, for him to
   rewrite in his own words: "Anime lore, argued badly on purpose. One new claim every day."
   **Approved 29 Nov** ("Channel Description is good to change"). Muse applies it.
2. **Home page shelves by series**, best first: One Piece, Jujutsu Kaisen, Naruto, then the flagships. The channel
   trailer for people who have not subscribed is the best flagship (today: the Luffy 2nd Gear essay).
3. **The off-subject videos.** The two rain ambience loops (1 and 2 views) and the roundup sit on the page a new
   viewer judges. Proposal: set them Unlisted. Nothing is deleted. His call.

**After the pull, which of the five held up:** point 1 fits (four in ten subscribers came for comics on a channel
that is now anime). Point 3 is answered above. Points 2, 4 and 5 are still readings: the pull has no before and after
for them yet. The "Tomorrow" line, the pinned question and the related video went on from 29 Nov, so the first
comparison is due once five Shorts with them have a week of numbers.

## The clean-up to anime and manga (his call, 29 Nov 2026)

Courtney, 29 Nov, on the channel page proposals above: "Let's clean it up to anime and manga then". Claude decided how.

**From today everything new on @nnethermind is anime and manga.** That covers the daily Short, the template Shorts,
the carousels and the flagships. No more Marvel, DC, gaming or ambience on this channel.

**What is on the channel now** (the 44 public videos in `titles-current.csv`, pulled 25 Nov):

| | Videos | Views | Share of views |
|---|---|---|---|
| Anime and manga | 25 | 39,958 | 67.5% |
| Not anime or manga | 19 | 19,238 | 32.5% |

Anime Shorts also do a little better: median 1,536 views against 1,305 for the Marvel and DC Shorts.

### Step 1, now: four videos to Unlisted

They have 8 views or fewer, so nothing is lost. Unlisted, not deleted.

| video_id | Kind | Type | Views | Title |
|---|---|---|---|---|
| hovS5bj0d_o | Gaming | short | 8 | Pac-Man's 4 ghosts each chase you differently |
| neNNwqFEGsI | Ambience | long | 2 | Anime Rain Ambience — Rainy Shinobi Village | Rain Sounds for Sleep, S |
| 4CUNKFGkDEY | Ambience | long | 1 | Anime Rain Ambience — Rainy Manga Alley Night | Rain Sounds for Sleep, |
| c9zQ9zdL4IM | 100 BRICKS | short | 2 | 100 BRICKS — Part 1: The Statue's Hand |

### Step 2, now: the home page

Shelves by series, anime only, best first: One Piece, Jujutsu Kaisen, Naruto, Bleach, then the flagships. The trailer
for people who have not subscribed is the Luffy 2nd Gear essay. No Marvel, DC or gaming video is featured anywhere on
the home page, and each is taken out of any playlist that shows there.

### Step 3, decided after the 30 Nov pull: the 15 with real views

These hold 19,225 views between them. They stay Public for one more day, for one reason: tomorrow's pull shows which
videos made the 58 subscribers. If these made few, they go Unlisted. If they made many, the people who followed came
for Marvel, and that changes what the first anime weeks need to do. Either way no more are made.

| video_id | Kind | Type | Views | Title |
|---|---|---|---|---|
| xBW_I7v5Gjg | Marvel | short | 3,707 | Thor's Hammer Had One Brutal Side Effect |
| v55NhUff9T0 | Marvel | short | 1,891 | The New Avengers Weren't Always Heroes |
| wrzC-Fx3f5g | Marvel | short | 1,644 | The Hulk Wasn't Always Green |
| 9mwk2WLdcqw | Marvel | short | 1,525 | Banner Dies. Then Night Falls. |
| z78YIyoQy_c | Marvel | short | 1,355 | Wolverine Wasn't Always a Mutant — Marvel Almost Made Him an Actual An |
| brBwrbfyDck | Marvel | short | 1,313 | Doctor Doom's Face Wasn't Always Ruined |
| wvq9HsFAY18 | Gaming | short | 1,301 | Breath of the Wild Started as an NES Game |
| P7jpjQNTy8A | Marvel | short | 1,297 | Marvel Made a Hero Whose Stomach Lives Outside His Body |
| DzAj7sVYU1c | Marvel | short | 1,290 | The Avengers Once Hired Three Villains |
| Em7US5CpsPE | Marvel | short | 1,227 | The First Avengers Call Was Meant for Someone Else |
| Us9Fru9LOn4 | DC | short | 1,178 | Wonder Woman Saved a Planet. Her Reward Was Weird. |
| 9uW5gABPMww | DC | long | 830 | Bruce Wayne Isn't the Mask. Neither Is Batman. |
| OAyeV00GIs0 | Marvel | short | 290 | Doom Doesn't Want the Throne. He Wants an Apology. |
| uzFoGfduubw | Marvel | short | 263 | Before "I Am Groot", Groot Was a Talking Monster Who Wanted to Kidnap  |
| fwBrTEHKDGU | Marvel | long | 114 | Who Is Marvel's Sun King? |

**Decided 30 Nov, after the pull: all 15 go Unlisted.** They made 23 of the 58 subscribers, so they were not dead
weight, but the channel is anime and manga only (his call 29 Nov, locked as L-004 in the shared Handoff doc on 30
Nov), and a visitor who sees Marvel on the page is the "what is this channel" problem in point 1. Unlisted, not
deleted: the links still work and any of them can come back. Muse sets them; Claude cannot reach Studio.
What to carry over from them is the title shape in finding 4, used on anime.

### 100 BRICKS: decided

**100 BRICKS** is Lego stop-motion, not anime, and it is a live series on this channel with Part 2 in production and a
"thank you for 50 subs" Short planned. Asked 29 Nov. His answer: "Yes we can moves 100 bricks to a channel we repurpose". So 100 BRICKS leaves
@nnethermind. Claude decided 29 Nov: it goes to @32bitshonen (`channels/PLAN.md`), unless Muse finds a clash there.

## How it is measured

- Every Monday: subscribers gained per 1,000 views, last 28 days, and the same per video for anything published in the
  last 14 days. One pull, 5 vidIQ credits.
- `results/log.csv` gets `d7_subs_gained` filled for every video from now on.
- A change is kept when videos made with it beat videos made without it on subscribers per 1,000 views over at least
  five videos each. Fewer than five is a hint, not a result.

## Subscribers gained per video (filled 30 Nov)

Every video that gained at least one subscriber, 1 Sep to 30 Nov 2026, most first. The other 40 gained none.

| video | kind | type | views | subs gained | per 1,000 | avg viewed % |
|---|---|---|---|---|---|---|
| Jujutsu Kaisen Was Supposed to End in 2023 (`NhG1nnZaTHU`) | Anime | short | 11,882 | 5 | 0.4 | 87 |
| Wolverine Wasn't Always a Mutant (`z78YIyoQy_c`) | Marvel | short | 1,355 | 5 | 3.7 | 59 |
| (not public now, title not readable) (`QwR2wpzzhCU`) | ? | ? | 1,086 | 4 | 3.7 | 56 |
| Doctor Doom's Face Wasn't Always Ruined (`brBwrbfyDck`) | Marvel | short | 1,314 | 3 | 2.3 | 65 |
| Benimaru Doesn't Have Rivals. He Has Witnesses. (`0z137P4giBw`) | Anime | short | 1,151 | 2 | 1.7 | 64 |
| Luffy's Fruit Was Never Gum Gum (`4hcuBfGKpNo`) | Anime | short | 1,944 | 2 | 1.0 | 105 |
| Banner Dies. Then Night Falls. (`9mwk2WLdcqw`) | Marvel | short | 1,530 | 2 | 1.3 | 82 |
| Who Really Created Venom? (`DKi-hJ6i6DU`) | Marvel | short | 1,314 | 2 | 1.5 | 50 |
| Kashimo Dodged the Slash That Killed Gojo (`Dy2xYXiIbto`) | Anime | short | 1,117 | 2 | 1.8 | 71 |
| Why Sukuna Saved Megumi (`HhOtn9BAwp0`) | Anime | short | 1,384 | 2 | 1.4 | 74 |
| The fight was rigged. Itachi's final act. (`I6-0yzlOwwQ`) | Anime | short | 1,225 | 2 | 1.6 | 83 |
| Marvel Made a Hero Whose Stomach Lives Outside His Body (`P7jpjQNTy8A`) | Marvel | short | 1,297 | 2 | 1.5 | 55 |
| (not public now, title not readable) (`qfc9qXx-aCE`) | ? | ? | 1,022 | 2 | 2.0 | 84 |
| One Piece Was Supposed to End in 2002 (`x4i9iUnvjuc`) | Anime | short | 1,024 | 2 | 2.0 | 57 |
| Thor's Hammer Had One Brutal Side Effect (`xBW_I7v5Gjg`) | Marvel | short | 3,709 | 2 | 0.5 | 85 |
| The Nether is coming for you (pixel) (`1P9RgvLhAtw`) | Pixel | short | 505 | 1 | 2.0 | 31 |
| Why Did Luffy Stop Using 2nd Gear? (`2FrDd8VD48U`) | Anime | long | 2,297 | 1 | 0.4 | 22 |
| (not public now, title not readable) (`2KVfpBJGhRo`) | ? | ? | 1,255 | 1 | 0.8 | 56 |
| Why Is Mayuri's Bankai So Nasty!? (`6o2rKsUxB-k`) | Anime | short | 2,213 | 1 | 0.5 | 78 |
| Bruce Wayne Isn't the Mask. Neither Is Batman. (`9uW5gABPMww`) | DC | long | 848 | 1 | 1.2 | 22 |
| (not public now, title not readable) (`A07yU1LFyjY`) | ? | ? | 55 | 1 | 18.2 | 20 |
| Luffy Isn't in Control Anymore. Nika Is. (`BHaJECuQav8`) | Anime | short | 1,306 | 1 | 0.8 | 41 |
| The First Avengers Call Was Meant for Someone Else (`Em7US5CpsPE`) | Marvel | short | 1,227 | 1 | 0.8 | 45 |
| Before "I Am Groot", Groot Was a Talking Monster (`S9cScxHnPkw`) | Marvel | short | 1,055 | 1 | 0.9 | 35 |
| Wonder Woman Saved a Planet. Her Reward Was Weird. (`Us9Fru9LOn4`) | DC | short | 1,180 | 1 | 0.8 | 46 |
| Why Is Shunsui's Shikai So Broken!? (`a6CEuYQy3rI`) | Anime | short | 1,766 | 1 | 0.6 | 77 |
| (not public now, title not readable) (`klDYZT91XmM`) | ? | ? | 472 | 1 | 2.1 | 37 |
| 5th Gear Doesn't Run on Haki. It Runs on Lunch. (`rY3UToJ7ZbI`) | Anime | short | 876 | 1 | 1.1 | 36 |
| Nobody Laughs at Takaba's Jokes. Kenjaku Did. (`tjREBjmbWtU`) | Anime | short | 3,733 | 1 | 0.3 | 83 |
| Before "I Am Groot" (second upload) (`uzFoGfduubw`) | Marvel | short | 264 | 1 | 3.8 | 41 |
| New Anime Just Got Announced and They Look CRAZY (`vm1hhAcAZY0`) | Anime | long | 89 | 1 | 11.2 | 18 |
| The Hulk Wasn't Always Green (`wrzC-Fx3f5g`) | Marvel | short | 1,644 | 1 | 0.6 | 68 |
| Breath of the Wild Started as an NES Game (`wvq9HsFAY18`) | Gaming | short | 1,301 | 1 | 0.8 | 68 |
| (not public now, title not readable) (`xKt4U3sMHqo`) | ? | ? | 1,006 | 1 | 1.0 | 33 |

## Sources

Outside figures were read as search summaries on 29 Nov 2026, not full pages: ShortsFast on Shorts against long-form
conversion, OwlClaw's Shorts benchmarks, Fluxnote's Shorts-to-subscribers guide, Miraflow on views without
subscribers. All are tool vendors. None is used as a target.
