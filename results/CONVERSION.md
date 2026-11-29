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
2. **Home page shelves by series**, best first: One Piece, Jujutsu Kaisen, Naruto, then the flagships. The channel
   trailer for people who have not subscribed is the best flagship (today: the Luffy 2nd Gear essay).
3. **The off-subject videos.** The two rain ambience loops (1 and 2 views) and the roundup sit on the page a new
   viewer judges. Proposal: set them Unlisted. Nothing is deleted. His call.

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
