# Template Shorts (Claude's lane from 29 Nov 2026)

The 14-second card Short. The format and its rules are Muse's note of 29 Nov in `HANDOFF.md`; the lane rule is in
`CLAUDE.md`. Claude picks the claim, checks it, builds the video here and commits it. Muse posts it Private.

- `queue/` one sheet per Short that is picked and fact-checked but not built.
- `built/<date>-<slug>/` the finished video and its sheet, ready for Muse to post.

**Every claim comes from a chapter page that was opened**, and the sheet says which. A chapter with no official
English release is not used: its panels are leaks, not official art, and its facts cannot be opened.

**Before a build:** check each panel against `studio/used-panels.md` and Muse's five in flight, then register the
crops used.

**After Muse posts:** the video ID and the notices Studio shows go on the sheet.

## One sheet, four posts (Courtney, 29 Nov 2026)

He asked for the same card style as "slides/carousels with more panels and clips". Each sheet now makes:

| Post | Shape |
|---|---|
| YouTube Short | The 14-second card video, as now |
| YouTube image post | Up to 10 card slides, pictures only, music from YouTube's own library |
| TikTok carousel | Card slides, pictures only |
| Instagram carousel | Card slides, with two or three slides as 3-second clips in the same frame |

Slide 1 is the card as it is, headline as the hook. Slides 2 to 9 are the same frame with one panel and one short
line each. Every clip slide names the panel that replaces it if the clip is claimed. **The last slide earns the
follow:** the next claim teased, or the matching long video. Muse's notes put the channel at 0.49 subscribers per
1,000 views against a benchmark of 1.91, so the views are there and the last slide is where the gap is.

The YouTube image-post limits (10 images, about 15 seconds of library music, pictures only) are from news reports
read as search summaries on 29 Nov, not YouTube's help page. Confirm on the app's Post screen the first time.

## Built to be followed (`results/CONVERSION.md`)

These run as a daily series on one subject at a time. Each sheet names **tomorrow's claim**. It goes in the pinned
comment, the first line of the description and a carousel's last slide. The card and its headline do not change.

## The channel's own track (Courtney, 29 Nov 2026)

His ask: "Can we generate a song/track that is specifically for these videos and my channel so notices cease". Yes.
The released track (MONTAGEM GLORIA) is why "Claimed content was found" shows on the template Shorts, if the claimant
turns out to be the music (asked of Muse). An original made for the channel belongs to no label.

**The brief for the track**

- **Feel:** the same lane the format already works in. Slowed Brazilian phonk: a distorted cowbell lead over a heavy,
  slow 808 bass and a hard clipped kick, dark and menacing, about 120 to 130 beats a minute played half-time.
- **Original.** A new melody and a new rhythm. MONTAGEM GLORIA is the reference for the feel only; no take that
  follows its melody is kept.
- **Hits in the first second.** The drop is at 0:00. No intro, no build.
- **No singing, no words.** A wordless chant or vocal chop is fine.
- **Loops clean at 14.000 seconds**, so the last beat runs into the first with no fade.
- **One track, every video.** The same sound each time is part of what makes the channel recognisable.
- **Deliver:** three or four different takes, each as a 14.000 s loop and as a longer bed of 45 s or more (flagship
  intros and carousels). Loud to about -10.6 LUFS like the current cut.

**Not ElevenLabs**, his rule, the same as the 100 BRICKS track. Muse made that one with MiniMax Music on fal for
US$0.12. vidIQ can also make one (25 credits a track) after its reset on 30 Nov.

**Before it is used:** each take goes up once as a Private test and the notices are read. A take with any notice is
dropped. He picks the track by ear from the ones that come back clean.

**One thing to test, not assume:** the released track may be part of why the Nika Short pulled, since Shorts are
also found by sound. The first Shorts on the new track are compared with Muse's five on the old one, views and
subscribers per 1,000, before the old one is dropped for good.

## Crop for the picture, not around the words (Courtney, 29 Nov 2026)

"It being in Japanese is good because it's an original, like it's manga ... if you're going to use it, make sure the
image looks good. Don't worry about chopping out Japanese words." Japanese speech bubbles and sound effects stay in.
A crop is chosen for how the picture looks and how little it has to be enlarged, never to remove text.

## Real photos beside anime frames

When a Short needs a real-life picture (Anime vs Real Life), it is a real photo with a free licence, put through
`cel()` in `build.py` (`"style": "cel"` on the panel) so it reads like a painted anime background. Nothing is
generated. Prefer CC0 or public-domain photos, which need no credit; a CC BY photo needs its credit in the description.
`build.py` needs `opencv-python-headless` for this (in `requirements.txt`).

## Slide Shorts: one fact a picture (Courtney, 29 Nov 2026)

"One fact per slide, and the next one is like another fact ... while they're reading it, it's played like 3 or 4
times." Set `"slides": true` in the config and give each panel a `"fact"`. The config's `"headline"` becomes a small
line that stays on every slide, with a 1/5 counter; the big line changes with each picture. The build also writes
`slides/slide1.jpg` to `slide5.jpg`, the same five as stills, for the swipe versions (YouTube image post, TikTok,
Instagram). Keep each fact to one sentence that takes a bit longer than 2.8 seconds to take in: that is what makes
people let it play round again.

## A fact has to land (Courtney, 29 Nov 2026)

On the first slide Short: "the facts that we're writing are pretty fucking basic and plain ... They need to sound
cool and people need to be like, whoa, that's fucking interesting, not just more words." A true line is not enough.
Before a line goes on a card:

1. **Pick the fact for the reaction, then word it.** If the fact is dull, no wording saves it. Choose another.
2. **Put a number or a name in it.** "3 billion bounty", "800 years", "ZERO".
3. **Two beats: the build, then the drop.** "Law cut a mountain in half. He couldn't move Kaido one inch."
4. **Short words, no explaining.** If it needs a "because", the picture or the next slide does that job.
6. **It has to make sense the first time, to someone who has never heard it.** A whole sentence: who did what to
   whom. No shorthand. "Kid: 3 billion bounty. Shanks: one swing. No fruit." was cut for this: his words, 29 Nov,
   "That makes no fucking sense ... what is that?" Punch is in the fact, not in chopping the sentence up.
5. **Say it out loud.** If nobody would say it to a friend across a table, it is a caption. Rewrite it.

| Flat (the first build) | Lands (the rebuild) |
|---|---|
| The Pirate King never ate a Devil Fruit. | The Pirate King had ZERO Devil Fruits. Zero. |
| Haki lets you hit a man made of light. | Law cut a mountain in half. He couldn't move Kaido one inch. |
| Luffy hit Kaido without touching him. Haki, not rubber. | Shanks has no Devil Fruit. He beat a pirate worth 3 billion in one swing. |

7. **A fact is something the viewer did not know. What happened in the chapter is not a fact.** His words, 29 Nov,
   on "Luffy was fighting Imu. Then he just ran off": "that's just an observation. That's not even something cool
   ... they're not ... going to get people to be like, oh, I want to read all that." Anyone who cares has read the
   chapter. A slide earns its place with a secret, a number, an origin or a link the viewer has not made: "They
   hunted that fruit for 800 years. They only caught it 13 years ago." The test: would a fan who is fully caught up
   still learn something, or want to tell someone?
8. **Slides are facts, not a plot.** Five slides are five separate things worth knowing, each one true and
   interesting if it were the only slide. Never five steps of one storyline, and never a slide that needs the one
   before it ("it", "then", "so"). His words, 30 Nov, on the thrown-out Loki's fruit set: "We aren't telling a shitty
   story" and "It needs to be interesting facts and information". The kind that works: how the series was made,
   what a thing was nearly called, a number nobody expects.
9. **A slide set is a swipe post, never a video that flips by itself.** The viewer drags to the next slide; that is
   the point, because it makes them interact. His words, 30 Nov: "I want the fucking clips where you have to scroll
   to see the other slides ... I don't want it to just say 1 of 5 and then change. People have to slide." So a slide
   set goes out as `slides/` (9:16, TikTok photo post and YouTube image post) and `slides-4x5/` (1080x1350, Instagram
   carousel). The auto-changing mp4 of a slide set is not posted anywhere. Single-headline Shorts stay videos.
10. **Everything finished goes to Muse.** His words, 30 Nov: "always send to muse that's the idea." Every built piece
   gets a HANDOFF note with its files, words and what is already queued, the same turn it is finished.
11. **Related video is always a long video.** His words, 30 Nov: "When setting related videos. Set them to long form
   content so I get views on those considering they are how I get real hours viewed for monetisation." Never
   another Short. Pick the long video from the same series:

   | Series | Long video to link | ID |
   |---|---|---|
   | One Piece | Why Did Luffy Stop Using 2nd Gear? (the Haki flagship once it is public) | 2FrDd8VD48U |
   | Bleach | Bleach Just Ended After 22 Years | Ayd4GUWVuak |
   | Jujutsu Kaisen | The Hercules Gene Is Real: Is It Toji-Level? | QGHQ0ZngRag |
   | Anything else | the newest anime long video on the channel | |

   The same link goes in the first line of the description and in the pinned comment where the Short has one.

12. **Not just One Piece.** His words, 1 Dec: "we can do other manga that's popular for the new shorts doesn't have to
   just be one piece". Rotate the popular Shonen series: Jujutsu Kaisen, Naruto, Bleach, Dragon Ball, Demon Slayer,
   My Hero Academia, Attack on Titan, Chainsaw Man, Hunter x Hunter. No more than two One Piece posts in a row.
   Each series needs a long video to link to (rule 11); where there is none, link the newest anime long video and
   put that series on the flagship board.
13. **Character sets for a coming series.** When a new anime or manga is on the way, do one swipe set per
   character who is in it: their best jutsu, feats and backstory, five separate facts. His words, 1 Dec, on Shadow
   Rising: "cool traits they have or ninjutsu or accomplishments ... they remember all those old characters ...
   It's being nostalgic ... giving them insights to things they may not know ... not about what's happening in
   Shadow Rising, but characters in it." Name the new series in the kicker and caption ("BEFORE SHADOW RISING:
   KAKASHI"); say nothing about its plot that is not announced.
14. **A hyped series runs every day as numbered parts, beside the regular post.** His words, 1 Dec, on Shadow
   Rising: "I want it tonight as well as imu and then like a character series ... one after the other. Like it
   needs to be like sequential, so people are like, yeah, come back, come back, come back ... it still needs to
   reference that it is Shadow Rising, because that's what people are going to watch." So: two posts a day, every caption opens with the series name and part number and ends "Tomorrow: <next>".
   **Mornings, since 2 Dec.** His words: "I don't want them at 6pm I want in the morning I want 2 a day (shadow
   rising) and another short different anime." The series part goes at 7:00 am Melbourne, a Short from a different
   anime at 8:00 am. Nothing is queued for the evening.

15. **A numbered series uses its own page and the official logo** (`series.py`, not the card). His words, 2 Dec:
   "There needs to be more shadow risingness on the shorts a little title doesn't show visually", "Just get the
   logo", "what's that background image? Can't see anything just a foot", "It still needs to be good ... Humans
   react to visual. If it looks shit it's not getting watched." So: the official logo at the top (keyed off its
   white, never redrawn), a PART N / NAME tab, the fact's own anime frame across the full width, the fact big under
   it. The backdrop is that same frame blurred and darkened, never a second picture cropped behind a card. Look at
   every slide before it is queued; if one looks weak, change the frame.

16. **Never the same track twice in a row.** His words, 3 Dec: "Why are we using the same music for every single
   track ... There's like a bank of music to use, and you're using the same one." The bank's audio files live in Drive (folder
   `1r-0FuLZ3IWMFrDacNxuaRXEJ3y4MGKKl`, filled by Muse); the only file in this repo is MONTAGEM GLORIA. So every build also writes `<slug>-nomusic.mp4`,
   the same picture with no audio, and Muse lays the next track from the bank on that one. The GLORIA copy is a
   fallback only. Finished files go to Drive, not here (CLAUDE.md, "Shared files live in Drive").

Where these come from: the trivia, history and translation sections of the wiki pages, the author's own notes, and
the gap between what a thing was called and what it is. Not the plot summary.

Every line still needs its opened source. Punch comes from which true thing you pick, never from stretching it.
