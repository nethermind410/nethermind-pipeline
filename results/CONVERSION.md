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

## What we do not know yet, and when we will

Which videos made the 58 subscribers. Nobody has looked: Muse's Analytics pipe is off, and `results/log.csv` has no
subscriber numbers in it. vidIQ can pull subscribers gained per video straight from Studio for 5 credits. It has 1
credit until the reset on 30 Nov, so **the pull runs on 30 Nov** and the table goes at the bottom of this file. Until
then everything under "Why" is a reading of the record, not a finding.

## Why a viewer does not subscribe (reading of the record)

1. **The channel page does not say what it is.** A viewer who taps through from a Hulk Short finds One Piece essays,
   rain ambience loops, a new-anime roundup and GTA. There is no one thing to subscribe to.
2. **Most Shorts end finished.** One fact, told, done. Nothing is promised next, so following gains the viewer nothing.
3. **The pieces that chained did best on views.** The Jujutsu Kaisen ending Short (11,882) was followed by two
   sequels that named it in their descriptions ("Part 2 to our Jujutsu Kaisen ending Short"): 1,699 and 3,729, both
   above the channel's usual 1,585. Whether they also made subscribers is what the 30 Nov pull shows.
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

| video | type | views | subs gained | per 1,000 |
|---|---|---|---|---|

## Sources

Outside figures were read as search summaries on 29 Nov 2026, not full pages: ShortsFast on Shorts against long-form
conversion, OwlClaw's Shorts benchmarks, Fluxnote's Shorts-to-subscribers guide, Miraflow on views without
subscribers. All are tool vendors. None is used as a target.
