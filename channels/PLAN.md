# The other three channels: put to work, one lane each (29 Nov 2026)

Courtney, 29 Nov: "I do want the other channels making content as well. They are there and we can put them to use.
But smartly not just slop".

## The rule that keeps it from being slop

A channel posts only when all three are true:

1. **One named series.** A viewer can say what the channel is in a sentence, and what comes next.
2. **Real material in hand** before a script is approved: the panels, clips or captured footage the video is about.
3. **A slot in the week.** It has its own day, and nothing is made to fill a gap.

No channel gets the same video as another. No channel gets a daily just because the main one has one.

## Where each channel is today (from this repo)

| Channel | What it is | Ready | Blocked on |
|---|---|---|---|
| @nnethermind | Anime and manga, the main channel | Running | nothing |
| @talk.nojutsu | Naruto only | Two researched packages (`channels/talknojutsu/`), look live | a script and a build |
| @vicerat | GTA 6 | One researched package, one public Short | his own captured gameplay |
| @32bitshonen | Retro anime games, pixel look | One researched package, look live | captured footage from discs |

Subscribers and uploads on the three are asked of Muse; this table is from the files, not from Studio.

## The plan

### @talk.nojutsu: start now

- **Lane:** Naruto, and only Naruto. @nnethermind covers every series with one claim a day; this one goes deep on one.
- **Series:** *Talk No Jutsu*. One speech an episode: did the words work, and was he right. Episode 1 is Naruto and
  Pain (`001`).
- **First job, with a date on it:** `002`, Naruto: Shadow Rising. The Naruto stage at Jump Festa is Saturday 19
  December 2026. The video has to be live by about 12 December to be found before it, and a follow-up goes up within
  a day of the stage. The package was checked on 24 Nov; every fact is opened again before the script is final.
- **Rhythm:** one long video a fortnight, with two or three Shorts cut from each. No daily.
- **Why first:** it needs no footage from him, it uses the same panel and clip route as the main channel, and it has
  the only hard date on the board.

### LAST BRICK (was @32bitshonen): the made-things channel, and the new home of 100 BRICKS

**Name: LAST BRICK** (his pick, 29 Nov, from three options). At zero bricks the hero is a statue, so the name is the
stakes, and it still fits later seasons. Look: torch gold and amber on black, pixel lettering in the family of the
series font, one glowing brick as the logo, the statue corridor as the banner. Drafts are in `channels/look-drafts/`
(Higgsfield jobs 9727501a-f9b7-4dbb-a73f-c16072173c6f and 07f077c2-ce14-4aad-8a55-1af1a1797db1, 0.75 credits each,
1.5 quoted and spent). Not approved yet. To fix in the final banner: the brick sits below the 1546x423 safe area, so
it moves up beside or under the lettering inside that band.

**Finals plan, waiting on one yes (29 Nov). Total spend: 2 credits.**

| | How | Cost |
|---|---|---|
| Logo | Done in code from the draft: left half mirrored onto the right, so it is exactly symmetrical. `channels/look-drafts/lastbrick-logo-mirrored.png`, 1024x1024, big enough to upload as it is. A second version with NETHER on the front face, in the series font, also made in code after he asked "Should it say nether on the brick?": `lastbrick-logo-nether.png`. It reads at 98 pixels. | 0 |
| Banner | One generation, high quality, 2k, 16:9, with the draft as the reference picture. Keep: the corridor, the statues, the torches, the lettering style and colour. Change one thing: the brick moves up to sit directly under the lettering, so lettering and brick both fit inside the middle 1546x423 strip. Then in code: resize to 2560x1440, mirror one half outside the lettering for an exact mirror, and check with the safe-area box drawn on. | 2 |

If the generation misses (a letter wrong, the brick still low), it is fixed in code by moving or pasting from the
draft. No second generation without a new plan.

**Banner plan revised the same day, after marking the safe strip on the draft** (`lastbrick-banner-safe-area.png`).
The lettering already fills the strip phones show, so the brick cannot fit under it without shrinking the name. New
plan, still 2 credits: do not redraw anything. **Upscale the draft as it is** (Higgsfield upscale to 4k, quoted at 2
credits with a cost check, no job run), then resize to 2560x1440 and mirror one half outside the lettering in code.
The brick stays on the floor as a detail for TVs and wide screens. On a phone the brick is still there, because the
profile picture beside the banner is the brick. An upscale cannot change a letter or move anything, so there is no
version to argue about.

**Rejected by him, 29 Nov:** "It needs to look good on the phone as well, though. It can't just say last brick ...
it really does need to be compatible for all formats and screens." The upscale plan is dropped.

**Banner plan 3: phone first. Waiting on one yes. 4 credits, two pictures, each made once.**

1. **Make the phone strip as its own picture** (2 credits, high quality, the exact shape phones show). In it, left
   to right: a stone statue from the chest up with a burning torch, the word LAST, the glowing brick, the word BRICK,
   a matching statue and torch. Corridor arches behind, dark. Same gold pixel lettering as the draft; the brick
   matches the logo. References: the draft banner for the style, the logo for the brick. He sees it and says yes
   before step 2.
2. **Grow the corridor around it** (2 credits). The strip is placed dead centre on a full banner canvas and the
   model fills in above, below and to the sides: arches overhead, the floor, more statues. Then the approved strip
   is pasted back over the middle in code, so the phone view is exactly the picture he approved.
3. **In code, free:** exact mirror, YouTube's size, and one check picture with the phone, tablet, desktop and TV
   frames drawn on it.

**His yes, 29 Nov:** "That should be good, nether". The logo is `lastbrick-logo-nether.png`.

**Step 1 done, 2 credits.** Job 5be13e5c-911c-40b3-8e52-2e4732304523, high, 2k, 21:9 (2688x1152), saved as
`lastbrick-strip-wide.jpg`. The phone view is the full width cut to the phone's shape:
`lastbrick-phone-view.jpg`. A first try at a custom 2048x560 size failed on Higgsfield's side (job
54888e7d-c804-4cd4-8d4d-d62e65ec7b20) and was not charged; the balance before and after was checked. Step 2 waits
on his yes to the phone view.

**His yes to the phone view, 29 Nov:** "Looks good".

**Step 2 done, 2 credits.** Job fd28b035-2ef5-45f5-b72e-0c175191e346 (high, 2k, 16:9), from a canvas with the approved
picture placed dead centre. The model redrew the middle a little smaller than it was given, so the plan's last step
mattered: in code the surround was resized to 2560x1440, its left half mirrored onto the right, and the approved
picture pasted back over the middle with a soft edge. The phone strip is the approved picture; only its outer 22
pixels each side are blended into the surround. Result: `look-final/lastbrick-banner-2560x1440.jpg`, and
`look-final/lastbrick-banner-screens-check.jpg` with the phone, tablet, desktop and TV frames drawn on it.
Waiting on his yes to the finished banner. Logo final: `look-final/lastbrick-logo-1024.jpg`.

**Go-ahead, 29 Nov:** "Will need to move the brick videos to the new channel once rebrand is done". Finals are in
`channels/look-final/`; the drafts folder is gone (the earlier drafts are in git history).

**Moving the brick videos.** YouTube cannot move a video from one channel to another. Each one is uploaded again on
LAST BRICK from its original file, and the copy on @nnethermind is set Unlisted with a line pointing to the new
channel. Views and comments do not carry over, so the Part 1 vote count is copied into the new upload's pinned
comment. Order: rebrand first, then Part 1, then Part 2.

**Spend on the LAST BRICK look: 5.5 credits** (two drafts at 0.75, the strip at 2, the surround at 2).

If step 2 comes back wrong the strip still stands, and the surround falls back to a fade to black in code, as on the
vicerat banner.

- **Lane:** series that are built by hand in a retro look: pixel and brick.
- **Series:** 100 BRICKS moves here (his call, 29 Nov: "moves 100 bricks to a channel we repurpose"). Part 1 is
  re-uploaded here and Part 2 follows.
- **The ranked-games video** (`001`) stays on the shelf until there is captured footage from the discs. It is not
  made from other people's footage.
- **Rhythm:** one episode a week. Nothing else.
- **Open for Muse:** what is on this channel today, and whether anything there clashes.

### @vicerat: parked until there is footage

- **Lane:** GTA 6 secrets, the *Unsolved Leonida* series.
- **Why parked:** every video needs his own captured gameplay, and the "week one" package is now out of date. A GTA
  channel made from other people's clips is exactly the slop he does not want, and the claim risk is highest there.
- **To start it:** one capture session from him. One session makes one episode and its Shorts.

## The week, once all of it is running

| | @nnethermind | @talk.nojutsu | @32bitshonen | @vicerat |
|---|---|---|---|---|
| Daily | daily Short, template Short or carousel | | | |
| Weekly | one flagship | | one episode | |
| Fortnightly | | one long video and its Shorts | | |
| When there is footage | | | | one episode |

## What it costs

Four channels are four separate climbs to 1,000 subscribers each. The main channel keeps the daily work and the
flagship, because it is closest. The others get one series each so they can be fed properly. If a channel's series
has made nothing after six pieces, it is stopped and the reason is written here.
