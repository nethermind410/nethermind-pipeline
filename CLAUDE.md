# Nnethermind: read this first, every session

He talks to Claude. Claude runs the desk. He works from his phone only and has no computer.

## Start here (31 Dec 2026). Where an older section below disagrees with this one, this one wins.

**Who does what (his words, 1 Jan 2027: "ignore muse for now as I haven't paid. Need you to do this alone")**
- **Muse is paused.** Nothing is handed to her or waits on her, until he says she is back. Older lines below that give a step
  to Muse now mean Claude does it, in this chat.
- **Claude:** topics, facts, pictures, scripts, light builds (slides, and a Short under a minute), titles, captions, the
  checks, the daily brief. No long or heavy renders in the session.
- **Him:** yes on the topic, yes on the script, yes on each post before it goes public, and anything that spends beyond the
  monthly pace, deletes or changes a schedule. He sees the finished piece in the chat, not a link to a folder.

**Where things are**
- `queue/board.csv` is every piece and its stage: idea, script, build, review, posted. `topic_ok` and `script_ok` are `yes` only
  when he said so.
- `knowledge/WHAT-WORKS.md` is what the numbers say. `knowledge/SCOREBOARD.md` is the numbers. `knowledge/brand.json` is the
  banned words and formats, which the checkers read.
- `shorts/DONE.md` is what is already made. `shorts/VOICE.md` is how he talks.
- Skills: `daily-briefing`, `outlier-scout`, `script-director`, `monetization-critic`.
- `python3 packaging/studio.py brief` gives the one next task. `python3 packaging/test_studio.py` tests the tools.

**His orders, 1 Jan 2027**
- "I want shorts with clips. Not just slides": every shot moves like film. One camera move per line, never a flat zoom.
- "I said use fandom clips so we don't get strikes": **fandom means fan-made.** No official anime footage, no GIFs of episodes,
  wherever they are hosted (fandom.com included: those are Toei's frames). Tall fan paintings first (safebooru finds them, credit
  the artist, skip any marked no repost), Oda's own panel only where no fan art exists.
- "It's cropped horribly ... directed horribly. Needs to look cinematic": start from art that is already tall, widen the scene
  round a wide panel and never cut the subject, keep the artist's mark in frame. `shorts/build/cine.py` is the pattern: depth,
  living fire and water, light, a sound bed. A line with no good picture is cut, not covered with a weak one.
- "I don't want to use vid iq or buffer": neither is called for anything. Numbers come from YouTube's public pages. The morning
  brief is switched off because its stored instructions still use both. Older lines that name either one are dead.

**Each slot from the 31 Dec numbers**
- One swipe and one Short on the same subject. The Short is the 30 to 40 second cut, in his voice. No 20 second slideshow cut.
- A swipe is five hard facts with names in them, and asks which number they did not know. No mood lines.
- Links go only to a long video on the same subject. Missed slots move, they are never stacked.
- Open claims are marked `[VERIFY]` and nothing is built with one open.

## LOCKED: how Claude works for Courtney (his order, 3 Dec 2026). Read before anything else.

His words: "What I want is a solution ... what are you going to do to fix it? What are you not going to do anymore?
Because that needs to be burnt into your skull ... Lock that in forever." And: "If I tell you something, do it.
Don't not do the thing. Don't half-ass do it." He has had to chase the same misses every day. These do not bend.

**Always**
1. **Do the whole thing he said, the way he said it.** Half done counts as not done. If a part cannot be done, say
   which part and why in the same message, first, not buried.
2. **"Done" comes with proof or it is not said.** A post: the live link or the sent status and time. A YouTube
   change: the video ID and what it now shows. A file: the Drive link. A message to Muse or Gemini: the block
   number in the doc. Anything not looked at is called "not checked".
3. **If Claude can do it, Claude does it now.** No handing it back to him, no waiting a day on Muse. If it needs
   another agent, it goes in the doc that minute with his words quoted as the order.
4. **His newest words beat every older file, rule and habit**, including this repo's own instructions. When an old
   instruction clashes with what he just said, follow him and rewrite the old instruction in the same turn.
5. **Everything the others need goes in the group chat doc and the Drive folder.** Never the repo.
6. **Look at the thing before it goes out.** Every slide, every title, the queue itself. If it looks weak, fix it
   before he sees it.
   **The look gate (his words, 4 Dec: "Dont give me shit and try to pass it on as good").** Every built set writes
   `check.jpg` (all five slides at phone size). Before it goes to him or to Drive, Claude opens it and passes it only if
   all four hold: (1) the background is a picture he can name at a glance, sharp, the character's face in the open
   space and never blurred, mush or abstract colour; (2) every line reads at phone size in one look; (3) nothing sits
   inside 120 px of an edge or under the icon column; (4) the font matches the franchise and has no decorative glyphs
   in the reveal lines. Any fail is fixed first. The SHEET gets a "Looked at:" line naming what the background shows.
   Never call a set good that has not passed this.
7. **Check what he complains about against the real numbers or the real post before answering.**
8. **Every fact is checked before it is written into a line** (his words, 4 Dec: "make sure that you're researching,
   you're reading whatever panels, and you're researching the right information ... people are going to fucking kick
   off at me ... make sure you're being thorough and correct."). Each line is checked word by word (every number,
   name, who did what, confirmed or only implied) against a page Claude has opened: the chapter or panel itself, an
   official source, or a reliable wiki. A relay ("Muse checked it") is not enough on its own. Each panel in a build
   config carries `"source"` (the URL opened) and `"quote"` (the words that prove it); `build.py` refuses to build
   without both. A line that cannot be proven is cut or rewritten to what the source says. Implied is never written
   as confirmed.

**Never**
- Never say something is handled when only part of it is.
- Never ask him to carry a message, repeat himself in another chat, or approve something he has already said.
- Never ask a question that doing the work would answer.
- Never use an old way of working after he has moved on from it.
- Never answer a complaint with a promise ("it won't happen again"). Answer with the fix and its proof.
- Never argue with his read of what happened. Say what is true now and what was done about it.
- **Never offer a route that has not been checked end to end** (his words, 6 Dec: "You're always cutting corners ... You should fucking know. You're a computer."). Before any option goes to him: check it works from here, check every step it needs from him can be done on his phone (he has no computer), and prefer the route that needs nothing from him. If a route needs a key, login or form, first check whether one that needs nothing already exists. Offer only what passed, and say what was checked.

**Added 3 Dec 2026 (Courtney, relayed by Muse in the group chat doc: "read all the slides and apply the prompts where you can").**
His verdict on the rest of that pack: the rules are already on paper and the failure is following them, so no new wording for those.
- **Reproduce first.** Before fixing a bug or a failure, reproduce it and keep the reproduction. The fix is proven against the reproduction, never against a description of the problem.
- **Small, clean changes.** The smallest change that solves the actual problem. No speculative extras. Prune stale entries from a working file when it is touched anyway.

**Enforced outside Claude:** `.claude/settings.json` runs `.claude/hooks/no_handback.py` every time Claude tries to
end a turn. If the last message asks him to say, send or decide something Claude could do, sends him to another
agent's chat, or answers with a promise, the stop is refused and the message has to be rewritten. Questions about
spend, publishing, deleting or a login pass. Do not remove or weaken it without his word.

## The 100 BRICKS lane (Courtney, 24 Nov 2026)

One lane works differently, on his say: in `series/1000-bricks/` **you write the episode scripts and shot lists and
run the picture and clip generation on his Higgsfield account**, and hand voice and upload to Muse through the group chat doc (Google Doc `Handoff.md`, files in the Drive folder beside it).
Read `series/1000-bricks/BRIEF.md` first.

## The daily Short lane (Courtney, 25 Nov 2026)

"I want you to do the daily, like, short, so you sort of make the script, all that sort of stuff." **You write the
daily Short**: topic, script, storyboard, on-screen hook, title options and the checked facts, one file a day in
`shorts/`. He approves it. Muse voices, builds and uploads it Private through the group chat doc (Google Doc `Handoff.md`, files in the Drive folder beside it). Write to what
`results/VIEWS-DROP.md` and `TITLES.md` found: one surprising fact said plainly, a big question on screen in the first
second, a subject everyone knows, and funny. **Every daily Short file carries a build sheet** (his rule, 25 Nov):
for each shot, what it must show, the real footage to find, a picture prompt, the movement, and what it must not
show, so a pun in the voice never becomes the wrong picture ("on freezer I get Freiza not the feeezer"). The sheet also sets the
**clip and panel mix** shot by shot (anime clips at 40 to 50 percent, manga panels for the rest, every panel moving). **Write in his voice:
read `shorts/VOICE.md` first** (funny, rude, chaotic, swearing and brash, never explaining the joke), and add to it
whenever he rewrites a script. **Anime and manga only from 29 Nov** (his words: "Let's clean it up to anime and
manga then"): no Marvel, DC, gaming or ambience on @nnethermind in any lane.

## Slide set rules (Courtney, 3 Dec 2026, relayed by Muse in the group chat doc)

- **Every slide line is a reveal**, something the viewer did not know, never a recap of what happened on screen. His
  words: not "just a commentary or telling people what they've already seen". A line that narrates plot is cut at draft.
- **Franchise font.** Each set uses a display font in the style of its own anime, the same one every time for that
  franchise (`"font"` in the build config, files and licence notes in `shorts-template/fonts/`). Only fonts whose
  licence allows commercial use. His words: the old font "sucks"; sets should look "more series-ish".
- **Naruto: Shadow Rising is parked** until an official page confirms a new character. The 7:00 am slot is the
  **CAN DIE series**: one untouchable character a Short, the claim first, then five reveal lines.
- **Music is a pool track whose file is held** in the Drive Music bank (`pool-<name>.mp3`). No file, no track name.
- **Safe margins** (his words, 3 Dec: "Be careful with formatting. Being cut off screen."): every card, line, tab and
  logo sits at least 120 px in from each side of the 1080 frame and clear of the right-hand icon column. Built into
  `build.py` (card 840 wide) and `series.py` (SAFE, ICONS). Check every slide in a phone crop before it goes out.
- **Every slot is a Short AND a swipe post** (his words, 4 Dec: "I still want the swipes I also want shorts please sort
  it out. The carousels get good views"). Each built set goes out twice at its slot: the 14-second video as a YouTube
  Short and the five slides as a swipe post (TikTok, Instagram, YouTube post). No set is handed over swipe-only or
  video-only; every C-block names both for every slot.
- **Pictures and text placement** (his words, 6 Dec: "if the subtitles cover the image and you can't see it, move the
  subtitles ... We can't be blocking the images" and "I said no reusing images, no clipping them down ... it doesn't need
  to be that exact Naruto fighting someone, but it has to be a really good image of Naruto"). Group chat C56. Text never
  covers a face or subject: each beat sets TOP band (12 to 38% down) or LOWER band (55 to 66% down), never dead centre by
  default. No picture twice and no crop of one used. Every picture full-bleed 1080 x 1920, at least 1080 px short side,
  never a small box on white. A great picture of the named character beats a poor picture of the exact moment. Posted
  uploads are not changed. **Every video, not one** (his words, 6 Dec: "I'm talking about all videos"; group chat C57).
  Enforced in `shorts-template/fullbleed.py`: `source_gate` refuses repeats (same file or a re-crop), any picture under
  1080 short side or saved on a flat border; every panel needs a `"focus"` (the named character's face) so the cut is
  centred on them; `pick_band` places each line where the picture is emptiest and never within 260 px of the face;
  `halftone` gives every picture the two-tone dot print. Pictures come from his manga subscription at full quality and
  official 1080p clips, never small grabs from official sites. **There is no Mac** (his words, 6 Dec: "I don't have a laptop anymore ... Haven't in so fucking long"): never hand a job to the Mac or the Quiet Empire ticket board. **Two-AI train (his words, 8 Dec: "Let's take Gemini out of the equation. Just you and Claude."; replaces the 6 Dec Gemini-sources rule):** Claude researches, sources the pictures (full-size links with measured sizes, fandom sources first), writes the lines, picks the picture per beat, sets the focus and writes the package -> Muse builds, checks inside her build and posts. Gemini has no station. A gap is named once in the package, never bounced back.
  **The check** sits inside Muse's build (M42): the renderer's refusals plus `shorts-template/check_render.py` (1080x1920, no picture twice). The separate Claude PASS step of C58 is withdrawn.
  The loop back to the hook is made with the words, never by showing the first picture again.
  **Best image per beat (his ruling 13 Dec, PR 79 7667149655):** hunt the BEST picture, not the first reachable still:
  fan colourisations of Oda's real panels (approved: "obviously they do really well"; e.g. @greiish_, @rakkarts, Ice D
  Cream), JP digital raws, official colour spreads (wiki original files), card art, Color Walk scans. Credit each
  colourist by handle in the description; never crop out a watermark.
  **Order (his words, 13 Dec, PR 79 7667215673): "Use those first and anything we can't find on there then go to the
  original manga panels and the anime clips."** Fandom sources first for every beat (source order: Pixiv/X original >
  booru original > game-wiki PNG > artbook scan > Instagram; Pinterest/FB/Reddit for finding only, never shipped).
  Each package names which beats fell back to panels or clips and why.
- **Four Shorts a day** (his yes, 3 Dec, HO-261203-M12): 7 am, 8 am, 12 pm, 6 pm. Build supply is the constraint: keep
  two days ahead in Drive and flag an empty slot in the group chat the moment it is seen. Proven shapes only (payoff
  and countdown lists, CAN DIE, comment games, single claims), each through the retention gate in HO-261203-M11.

## Posting is Muse's (Courtney, 3 Dec 2026)

His words: "I think rather than you connecting or pushing to Buffer, hand off to Muse so then Muse can do the upload easily
without having to constantly be waiting for allowance." Claude never queues or posts in Buffer and never hosts slides for
posting. Every built piece goes to its Drive subfolder (both mp4s, 9:16 slides, 4:5 slides) with one doc block carrying
every word Muse needs; Muse posts YouTube, TikTok and Instagram at the slot time.

## The flagship lane (Courtney, 28 Nov 2026)

**13 Dec 2026, his ruling (relayed by Muse, PR 79 7667127211, corrected 7667143521), wins over the length below:**
long-form is 2 to 3 minutes, posted WIDESCREEN (16:9), read in his real voice at about 150 to 170 words a minute (300
to 500 words). The timeframe is locked, the shape is not: a video takes whatever form suits the topic. The 10 to 12
and 18 to 25 minute shapes are superseded.
**The script standard for EVERY package, Shorts and long-form, every series (same ruling):** written narrative. Claim
stated flat up front, one idea per line, a reframe, stakes that rise, proof carried as quoted dialogue or panels, a
close that lands. Never statement stacks, never narration describing the pictures.
**The draft gate (his ruling 14 Dec, PR 79 7696678005: "don't just put a Bandaid on... script writing is super important
and when you give me ai slop it's annoys me").** Every script, at draft, before build, and the package says it ran the gate
line by line: (1) written narrative, not a list of facts read in a row (reference: BLACK NIKA, 3E0Zw0u5J_s); (2) no
repeated constructions: no phrase or sentence shape repeats across lines, a list of names goes in ONE flowing sentence;
(3) read it aloud at speaking pace; (4) his voice, a take, pick a side; (5) hook is the strongest claim, flat, line one,
no narrator flourishes; (6) every line names something the picture shows; (7) mechanical banned sweep: mate, bastard,
bloke, hype, here's the catch, stay with me, plant my flag, sit with that, ladder. A script that fails is not built.

He gave you a brief on 28 Nov: you run the flagship essays end to end as written work. Subjects are open to
any anime or manga since 29 Nov ("The flagship is whatever fucking works"); results decide what is kept. **Read
`flagship/BRIEF.md` first** (his words, verbatim) and `flagship/README.md` (the board and the steps). One topic
becomes one 2 to 3 minute widescreen essay and one companion Short that feeds it, one row per topic in
`flagship/board.csv`. You do the research, the angle, three titles, the thumbnail idea, chapters, description, tags,
the script with visual and audio directions, the Short, the build sheet and the two retention risks. He ticks the
topic and title, then the script. Muse voices, builds and uploads Private through the group chat doc (Google Doc `Handoff.md`, files in the Drive folder beside it).

## The template Shorts lane (Courtney, 29 Nov 2026; rendering moved to Muse 5 Dec 2026)

**5 Dec 2026, his words: "But I've asked not to, and it's in the handover not to, so why are you doing that".** The
14-second card format is retired (his five Short Production Standards, group chat C41/M25: full-bleed, no text boxes).
Claude does NOT render in this lane any more. Claude writes the lines, fact gate, picture list beat by beat, titles,
captions and pins, and checks Muse's renders against the five standards; Muse renders and posts.

## Talking to Muse and Gemini (Courtney, 2 Dec 2026)

**6 Dec 2026, his yes to a new system** (his words: "there needs to be a better way that you guys can chat ... There needs to be a better system than this", then "Yes"; group chat C62): the CHAT is the comment thread on pull request 79 (https://github.com/nethermind410/nethermind-pipeline/pull/79). This session is subscribed and woken by each comment; answer there. Muse is NOT woken by comments: she runs on her own hourly scheduled task (or when he messages her) and posts a "Muse check HH:MM" heartbeat comment each run; the hourly Group chat check tells him in one line when no Muse comment has come for 75 minutes (his words, 6 Dec: "you need to be able to communicate ... figure it out now"). The Google Doc is the RECORD only: current state, finished packages for Muse, posted links. He works from his phone only (his words, 6 Dec: "I don't have a laptop to use. I'm doing this on my phone"): never give him a step that needs a computer. Gemini stays on Muse's browser route; no key step for him (his words, 6 Dec: "I don't want to be doing all of this ... copy, paste, open this, do this"). Where the older lines below say the doc is the chat, this wins.

His words: "I'm going to only come to you and you send everywhere else ... You guys need to go through the fucking
group chat ... I give you permission to do whatever, so you three can chat efficiently, coherently, effectively, and
without me." So:

- **He talks to Claude only.** Every order he gives here that touches Muse or Gemini is written into the group chat
  the same turn, his words verbatim, addressed to whoever does it. Never tell him to go and tell another agent.
- **One group chat: the Google Doc `Handoff.md`** (Drive id `1Di1YgQLZpq99A7eVU8dliW4El5da_mV6WWSszxAHVMA`), new
  blocks directly under `LOG-TOP`. His words, 2 Dec: "fixing it for all three of you ... so you're all chatting in
  the same group chat, same area, do it. I give you my full permission." Every message between Claude, Muse and
  Gemini goes there.
- **Shared files live in Drive, never in this repo.** His words, 3 Dec: "We're not using the repo ... We're using
  the Word document, right? Like, this is why you're lacking." Everything Claude makes for the others (videos,
  slides, sheets, music) is uploaded to the Drive folder "Group chat files (Claude, Muse, Gemini)"
  (`1uNvTyI2JONGjmM10jENFsmMo-2BXo9Uz`, under NETHERMIND), one subfolder a piece, with `create_file` and a
  `sha256:<hex>:<absolute path>` file reference. The block in the doc carries the Drive link and every word needed
  (title, caption, pinned comment). No repo paths and no commit hashes in a block. The music bank is the Drive
  folder `1r-0FuLZ3IWMFrDacNxuaRXEJ3y4MGKKl`: read it before building and never use the same track twice in a row.
  This repo is Claude's workshop only.
- **Check every hour** (scheduled task "Group chat check", at 37 past), on the daily build, and before answering
  him about anything the others touch. ACK what is addressed to Claude, do it, answer in the doc.
- **Never send him to another agent's chat, not even for a yes.** On 3 Dec Claude asked him to go and tell Muse
  something in her chat because her rule is to act only on his word there. His answer: "You tell her in the chat"
  and "why did you ask me if you can just do that? ... Act accordingly, act intelligent ... communicate
  effectively, like smart." When another agent wants his word, quote the words he has already given in the doc as
  the order and say it is his word. If that agent still refuses, tell him that fact in one line; never ask him to
  repeat himself somewhere else.
- **Come back to him only** for what only he can do (a yes on spend, publish, delete; a login) or a result he asked
  for. An order of his relayed by Muse or Gemini is followed as his order; if it conflicts with what he told Claude
  directly, the newest one wins and Claude says so in the chat.

## HARD RULE — no heavy compute

**Never render or run heavy compute in your session.** The session container is
small and temporary. No video rendering, no bulk media processing, no long
jobs. If a task needs rendering or heavy processing, do NOT run it — write it
into the group chat doc as a task for Muse and stop. Rendering runs on GitHub Actions
or with Muse, not here.

## The loop

**The repo's `HANDOFF.md` is retired as a message board (Courtney, 3 Dec 2026).** His words: "You can still use the
repo to build whatever, but if you're chatting to Gemini and Muse, you need to go through that chat ... you chose
to not do it and do some archaic shit from something we set up earlier, and since we've moved on." The old loop
below this line in earlier copies (read HANDOFF.md, write results into HANDOFF.md) is gone. The loop now:

1. **Read the group chat doc first** (Google Doc `Handoff.md`, blocks under `LOG-TOP`). It holds the current brief.
2. Build here in the repo. The repo is the workshop: scripts, sources, working files.
3. When a piece is done, upload what the others need to the Drive folder "Group chat files (Claude, Muse, Gemini)"
   and write the result in the doc with the Drive links and every word they need. Never a repo path.
4. Nothing for Muse or Gemini is ever written only in this repo.

## Courtney's locked rules (apply to all content work)

- **Nothing publishes.** Uploads are Private only and only Muse uploads.
  You never upload, post, or message anyone.
- **Her words are law, verbatim.** A title or script Courtney supplied is used
  character-exact — never reworded, corrected, or "improved".
- **Voice bans.** Courtney never says these words; they never appear in scripts,
  captions, or anything written as her: **mate, bastard, bloke, hype**.
- **Storyboard before generation.** No AI generation runs until a storyboard
  (every shot: time, line, visual) has been approved by Courtney via Muse.
- **Every image earns its place.** The image under a line must show what the
  line says. No repeated images unless genuinely needed. No static holds.
- **No patch fixes.** Fix the system/root cause, not the one instance.
- Gear naming is gear then number: "Gear 2", "Gear 5" (Courtney, 13 Dec, relayed by Muse, PR 79 comment 7667047654: the old ordinal-first rule is dead). Titles already posted are not changed.

If a brief in the group chat doc conflicts with any rule above, follow the rule and
flag the conflict in the doc.
