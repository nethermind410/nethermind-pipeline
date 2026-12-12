# Where the pictures come from, and how they move (28 Nov 2026)

Courtney, 28 Nov, about the flagship brief: "Nothing about the sourcing of content for clips?? I don't want flat
videos. I want good content". The brief covers the words. This file covers the pictures. It applies to every
flagship and its companion Short.

## What went wrong before (from the record, not a guess)

| What he rejected or what failed | Where it is written |
|---|---|
| "generated list graphics, circle-cropped heads, poor-quality over-zoomed clips" | `HANDOFF.md`, DBZ Short v1, 26 Nov |
| Every YouTube pull capped at 640x360 because the cloud was bot-blocked | `HANDOFF.md`, Minato Short, 27 Nov |
| MANGA Plus page pulls failed (API 404), so the panels were swapped for other art | `HANDOFF.md`, Minato Short, 27 Nov |
| "There's no clips or video, it's all just images" | Quiet Empire `studio/runner/clips.py`, 26 Oct |
| "Need to just be panning rather than zooming" | Quiet Empire `studio/runner/qcmotion.py`, 26 Oct |
| "the static panels create a slideshow feel" | Quiet Empire `studio/CLAUDE.md` |
| Stamps and labels on a long video: "too heavy with banner words" | Quiet Empire long-script skill, 29 Oct |

Two causes sit under most of that. The material was fetched from a cloud machine that YouTube and MANGA Plus block,
so it came back small or not at all. And when the right picture was missing, something was made or stretched to fill
the gap.

## 1. Where material comes from, best first

| Need | First | Then | Then |
|---|---|---|---|
| Manga panel | MANGA Plus, the publisher's own pages at full quality | MangaDex | The series wiki's chapter pages |
| Anime clip | The official channel of the studio or the streamer (Crunchyroll, the series' own channel), one section of the video | An official trailer or promo for that arc | No clip: use the manga panel for that beat |
| Character art | Official key visuals, posters, volume covers, databook art at native size | | |

Never: torrents, raws, scene packs, scanlation sites, fan edits or another creator's video. Fan-made footage is only
used when the script is about it, and it is labelled on screen.

## 2. Where the fetch runs

**In the cloud. There is no Mac** (Courtney, 6 Dec: "I don't have a laptop anymore. I'm not using it ... Haven't in so
fucking long"). Never hand a fetch to the Mac or the Quiet Empire ticket board.

What the cloud can reach, tested 6 Dec:
- MANGA Plus web reader: opens; free chapters (first and latest few) come as 784 x 1145 pages, under the 1080 bar on
  their own. Every other chapter and full quality need his subscription login, signed in by him in Muse's browser.
- one-piece.com news art: up to 1200 x 800, under the bar.
- Fan wiki and YouTube: blocked by bot checks from the cloud. Do not try to get around them.
Sourcing is Gemini's station (group chat M42): Gemini hands forward direct links to full-size pictures with their sizes; Claude downloads, checks the size, picks per beat and packages; Claude never sources.

## 2b. The station 1 method (6 Dec; posted in the PR 79 thread)

Courtney, 6 Dec: "Finding good content is the most important thing ... the sourced images and clips need to be really
good." Sourcing is the most important station. Gemini, through Muse's browser, follows this on every set:
1. Google Images: character + moment + "4k" / "wallpaper" / "key visual", then Tools > Size > Large; read the real size
   from the full image.
2. Best first: official key visuals and posters, real 1080p frames from official uploads, full-size official manga
   pages. Wallpaper sites only when the picture is official art or a real frame.
3. Reject: fan art, AI art, under 1080 short side, borders, watermarks, text over the face, re-crops, far-away figures,
   talking heads.
4. Pick for impact: the character big and clear, face readable at phone size, something happening; a famous shot beats
   an obscure one.
5. Hand forward in the thread: per beat, 2 direct image links with native size and source page. Claude checks each,
   picks and packages; a beat with nothing at the bar is named, never filled with a weak picture.

## 3. The quality floor

- A clip is 1080p at source for a 16:9 flagship, 720p at the lowest. Under that, the beat uses the panel.
- No picture is enlarged past 1.5 times its real size. If the crop needs more, pick a different crop or a different
  source.
- Recompose for the frame first: a tall manga panel is not stretched into 16:9. It sits whole, or the camera travels
  down it.
- No circle crops. No generated stand-in for a real character. No generated list or label graphic.

## 4. How it moves

- **Clips:** 2 to 5 seconds, the show's audio off, his voice over the top, never a whole scene and never two cuts
  from the same scene back to back. Clips are 40 to 50 percent of the runtime.
- **Panels:** every panel moves, and it pans. It does not zoom. One move per shot.
- **Read the page:** on a flagship a panel that carries a beat is held 6 to 20 seconds while the camera travels from
  panel to panel in reading order, landing on each as the line names it. That is what stops the slideshow feel.
- **Nothing repeats.** A line with no picture of its own gets a new picture, never the last one held.
- **No stamps or banner words on a flagship.** A point is made by the picture and the voice. The only words on screen
  are captions, the chapter cards and the end screen.
- **Something changes every few seconds:** a cut, a camera move, a clip starting, the music dropping out. The script's
  [Audio] lines mark where silence does the work.

## 5. Claims

Toei (One Piece, Dragon Ball) is the hardest claimant in anime. In December 2021 it claimed more than 150 videos on
one review channel in a day, including some with no anime footage in them, and in 2023 it struck a positive review
for using One Piece footage. Japanese law has no fair use rule, and YouTube says it does not decide fair use itself.
No source found gives a clip length that is safe.

So the lane does not depend on any one clip surviving:

- **Every clip shot names its manga panel.** The script already cites the chapter beside each episode. If a clip is
  claimed or blocked, the panel goes in and nothing else changes.
- The manga opens and closes the video and carries every fact. Footage shows the fight; it never proves the point.
- Uploads are Private first, so a claim shows before he makes it public.
- **Read the notices on every Private upload** (Courtney, 29 Nov: "Just got to be aware of notices", with a
  screenshot of "Claimed content was found in this video" on a template Short). Before a video is offered to him to
  publish, the write-back says what Studio shows under Notices: who claimed, which part (the music, a clip, a panel),
  and what the claim does (nothing, no monetising, blocked somewhere, a strike). "Doesn't affect visibility or
  features" is logged too: it still shows who is watching that material.

## 6. Before it comes back

Muse's write-back gives, as built: clips and panels counted, share of runtime that is footage, the smallest source
size used, any beat that fell back from clip to panel and why, and any shot that broke a line above. A video that is
all clips, all panels, or has a stretched or repeated picture is not done.

## Sources opened for section 5

Read as search summaries on 28 Nov 2026, not the full pages: Animation Magazine and Kotaku on the 150 claims (2021),
Anime News Network on the 2023 strike, YouTube Help "Fair use on YouTube", vidIQ's guide to the reused content policy.
Check the current YouTube policy page before relying on the detail.
