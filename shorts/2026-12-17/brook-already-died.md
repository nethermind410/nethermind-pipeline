# Brook Already Died (One Piece), single claim, 6pm Thu 17 Dec 2026

Replaces the Kaido package for this slot (Kaido was a repeat: "Kaido Can't Die. He Tried." went up on 4 Dec, GUzWVlrcbAQ).

FONT: **Rye** (One Piece franchise font, `shorts-template/fonts/Rye.ttf`, OFL, commercial use allowed). The 11 Dec
Admirals set used Bangers on his pick. If Bangers is now his One Piece font, Muse swaps it and nothing else changes.

WRITING STANDARD: written narrative (his ruling 13 Dec, PR 79 7667127211). Draft gate run line by line (his ruling
14 Dec, PR 79 7696678005, section 0). Voice per `shorts/VOICE.md`.

**Why this topic:** a Straw Hat everyone knows has already died once, and the details are stranger than most viewers
remember: poison took his crew, his soul came back and got lost in the fog, finding his own body took a year, and
only the afro survived. Then the turn: a whale has been waiting on a song for fifty years. One plain claim, a
funny middle and a sad close.

**DONE.md check (done first, 14 Dec):** `grep -i -E 'brook|laboon' shorts/DONE.md` returns nothing. Neither subject
is on the list. Across the rest of the repo, Brook only appears as a picture note in the 15 Dec Laugh Tale package
(Brook singing Binks' Sake) and as a rejected picture in the 11 Dec Krillin package, never as a subject.
**Not checked:** the channel's own upload list since DONE.md was last refreshed on 10 Dec. The vidIQ upload-list call
costs credits, and that spend wasn't approved here.

**Wording notes:** the death is the manga's (poison, ch.488). It is said flat, with no joke on the crew dying. The
jokes are the afro and the hair aside. "Revive-Revive Fruit" is the VIZ/Funimation name. Laboon's head-smashing is
said as the wiki says it: scars from slamming into Reverse Mountain over the years of waiting. The close asks a
question and says nothing about whether they have met yet.

**Format:** single claim, narrated Short, 102 words, about 51 s at his clone pace (~120 wpm), 25 beats, a cut about
every 2 s, every picture moving.

**Font / Music / Thumbnail:** Rye. Music: a pool track whose file is in the Drive Music bank (`pool-<name>.mp3`),
not the track used on the slot before. Warm and a bit sad, rising under lines 9 to 11. Thumbnail / first frame: beat 1
picture (Brook's skull with violin, giopunkart), text "BROOK ALREADY DIED" in Rye, white fill and black stroke, in the
LOWER band.

---

## 0. DRAFT GATE, 14 Dec (Courtney's ruling, PR 79 comment 7696678005). THIS SCRIPT WINS.

| # | Line | Beats |
|---|---|---|
| 1 | Brook already died, and Luffy signed him up anyway. | 1, 2 |
| 2 | Poison killed the rest of his crew, Brook last. | 3, 4 |
| 3 | Dying, they recorded one final song for a whale. | 5, 6 |
| 4 | The Revive-Revive Fruit sent his soul back into fog. | 7, 8 |
| 5 | Finding his own body took a year. | 9 |
| 6 | By then it was bones, except the afro. Strong roots. | 10, 11, 12 |
| 7 | I'm alive and losing my fucking hair. | 13 |
| 8 | Next, fifty years alone on a ghost ship, the song inside his skull. | 14, 15, 16 |
| 9 | Laboon spent them smashing his head into Reverse Mountain, waiting. | 17, 18 |
| 10 | He still owes Laboon that song. | 19, 20 |
| 11 | A dead man keeping a promise to a whale. Who cries first? Comments. | 21, 22, 23, 24, 25 |

**What failed and was re-cut:**
- The first draft had 126 words. It was cut to 102.
- "Last" appeared twice ("Brook last", "one last song"). The second is now "one final song".
- "Still" appeared twice. The hair aside lost it.
- "Then" opened two lines. The later one is now "Next,".
- Line 10 first read "Playing him that song is still Brook's dream". That was the same gerund-subject shape as line 5,
  and it merged the dream (reunite) with the promise (play the dial). It now says only what the source says: the
  promise is to play the song to him.
- "Florian Triangle" was cut for length. It is shown on screen by the fog and ghost-ship beats.

**Gate line by line:**
1. **Written narrative, not a fact list. PASS.**
   - The story runs in order: the claim, how he died, what the crew left behind, how he came back, what he came back
     as, the joke, fifty years, the whale on the other end, the debt, the close.
   - Every line moves the story forward. No line is a free-standing fact.
2. **No repeated constructions. PASS.**
   - Openers: Brook / Poison / Dying / The / Finding / By / I'm / Next / Laboon / He / A, eleven different.
   - Shapes: claim plus twist, cause plus tag, participle clause, subject-verb-destination, gerund subject, time phrase
     plus fragment, first-person aside, fragment list, subject-spent-doing, debt statement, twist plus question.
   - No two lines share a shape. No list of names appears.
3. **Read aloud at pace. PASS.**
   - At ~120 wpm it runs 51 s.
   - The longest lines (8 and 11) are 13 words each. Both have natural breath points at the commas and full stops.
   - "Strong roots." is the half-second beat.
4. **His voice, a take, a side. PASS.**
   - The take: the funniest skeleton in the crew is a dead man with an unpaid debt to a whale.
   - Line 7 is the one aside about himself.
   - Line 10 picks the side ("owes").
5. **Hook is the strongest claim, flat, line one. PASS.** "Brook already died, and Luffy signed him up anyway." There
   is no question, no flourish and no swear in the first 3 s.
6. **Every line names something the picture shows. PASS.**
   - Each beat's picture is chosen for its noun (section 2).
   - Partial matches are named: beat 8 shows grey mist that reads as fog, and beat 3 shows the crew's grave, not the
     poison fight.
7. **Banned sweep. PASS.**
   - None of these appear (checked by grep on the final text): mate, bastard, bloke, hype, here's the catch, stay with
     me, plant my flag, sit with that, ladder.
   - No em dashes. One "fucking". Australian spelling.

---

## 1. Hook

- **On screen, first second:** "BROOK ALREADY DIED" in Rye, LOWER band, over beat 1 (Brook's skull and violin).
- **Spoken, first 3 s, no swearing:** "Brook already died, and Luffy signed him up anyway."
- **Proof:**
  - Brook page: "he died and was resurrected through the power of the Yomi Yomi no Mi."
  - Chapter 442: "Luffy asks Brook to join his crew, which Brook replies "yes" to." (section 5, line 1)

---

## 2. Beat table

**How the pictures were checked:**
- Every picture was downloaded and measured today with PIL (`python3 -I`).
- Every URL answered HTTP 200.
- Every picture was looked at on a 10% gridded preview.
- Every picture has a short side of at least 1080.
- A 9:16 cut is H x 9/16 wide. "Window" is the horizontal slice (in % of width) the cut must sit in, chosen so that
  every watermark and signature stays in frame.

**Source order used:**
- Fan art first: Safebooru originals with the artist named on the post (Pixiv, X, ArtStation, DeviantArt, Tumblr).
- For Pixiv sources, the artist and the AI flag (`aiType`) were read from the Pixiv API.
- Official anime stills from the One Piece wiki are used only where no fan art fits.

**Fell back to official anime stills (7 beats), and why:**
- **Beat 2 (Luffy asking Brook to join).** The only fan pieces with both Luffy and Brook either carry a signature that a
  9:16 cut on Luffy would drop (5188865 @S_wakk1), or are not Luffy at all (5432726, 3758057).
- **Beat 3 (the crew).** The one fan piece of the Rumbar crew (6287103 @O10matoP) sits on a flat white border. The
  grave still shows the crew's death.
- **Beat 6 (the whale).** The fan pieces with Laboon either carry a watermark on the far edge from the whale (4617386
  @MYGIORNI), or carry a "No Reuploading" mark, which rules them out (6838027).
- **Beat 7 (the soul).** Every fan soul piece at 1080 or more sits on flat white (5293453 @osuntin_illust, 4951116
  @keysandcrosses, 5300976). The wiki still is the exact moment.
- **Beat 15 (the ghost ship).** The one fan ship piece at 1080 or more (4546176, Mado Jellal) has its title and
  credit across the middle, which a 9:16 cut would drop.
- **Beat 18 (Reverse Mountain).** No fan art of Laboon at the Twin Capes or Reverse Mountain at 1080 or more. The one
  lonely-Laboon piece (134299) has its signature on the opposite edge from the whale.
- **Beat 24 (Brook crying).** No fan art of Brook crying at 1080 or more.

**Fan art: 18 of 25 beats.**

**Beat by beat:**

| # | Spoken piece | On-screen text | Picture A (direct full-size URL) | Size | What it shows / credit | Focus A (x,y %) | Window | Band | Punch word | Spare (B) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Brook already died, | BROOK ALREADY DIED | https://safebooru.org/images/2816/4130fc4a1165b50e726e625d951c12f48453ada2.jpg | 2059x2912 | Skull Brook with violin, music staff behind. giopunkart (deviantart.com/giopunkart/art/Brook-Il-solo-ossa-432865326); signature bottom right ~80,93 | 38,22 | 20–100 | LOWER 60–66% | DIED | 4991557 @artsbykk31 https://safebooru.org/images/4619/e72f7ec402a241c0fe039449a8caf19c3d69355d.jpg 1638x2048 (black flat side edges, signature and handle on opposite edges: a risk) |
| 2 | and Luffy signed him up anyway. | LUFFY SIGNED HIM UP | FALLBACK https://static.wikia.nocookie.net/onepiece/images/b/bf/Luffy_Asks_Brook_to_Join_Again.PNG | 1440x1080 | Luffy lying on the piano, asking Brook to join (official anime still) | Luffy 55,28 / Brook 68,50 | 33–75 | LOWER 60–66% | LUFFY | 5188865 @S_wakk1 https://safebooru.org/images/1536/27585dce9ddf87f2e2e70b0ef99ad4984f24012e.jpg 2800x2100 (window 58–100 keeps the signature but drops Luffy) |
| 3 | Poison killed the rest of his crew, | POISON KILLED HIS CREW | FALLBACK https://static.wikia.nocookie.net/onepiece/images/9/9f/Rumbar_Pirates_Grave.png | 1440x1080 | Brook at the Rumbar Pirates' grave (official anime still). Partial match: the grave, not the fight | grave 50,45 / Brook 65,60 | 35–77 | TOP 12–20% (pick_band) | POISON | none |
| 4 | Brook last. | BROOK LAST | https://safebooru.org/images/4162/5b8ae65bef2639f0bbaf28a47f7c1659941f6fd5.jpg | 1920x1080 | Brook's skull in profile, purple dusk. @Flag869870446 (x.com/Flag869870446/status/2066210687018483913) | 75,45 | 60–92 | TOP 12–20% | LAST | 6287037 @37_BLUE_STN https://safebooru.org/images/4131/bfc89639ee5bb5f6e8c7805ee5fb9e61f6dbb634.png 2546x3885 (flat black top: a risk) |
| 5 | Dying, they recorded one final song | ONE FINAL SONG | https://safebooru.org/images/1058/1c3fb9dc4c65a834a38332621c045d6b056b350d.jpg | 2048x1598 | The Rumbar band playing by candlelight on their ship, Brook in the top hat. awfulowafalo / WAFALO (twitter.com/awfulowafalo/status/1844397019353448852); logo bottom right ~95,93 | 58,28 | 56–100 | LOWER 58–66% | SONG | 3966883 (used at 23) |
| 6 | for a whale. | FOR A WHALE | FALLBACK https://static.wikia.nocookie.net/onepiece/images/2/23/Brook_Watching_over_Laboon.png | 1918x1080 | Young Laboon beside the Rumbar ship (official anime still) | Laboon 70,40 | 55–87 | LOWER 60–66% | WHALE | none |
| 7 | The Revive-Revive Fruit sent his soul back | HIS SOUL CAME BACK | FALLBACK https://static.wikia.nocookie.net/onepiece/images/8/8b/Brook%27s_Soul_Finding_His_Body.png | 1919x1080 | Brook's soul returning to his skeleton (official anime still, ep 380) | 33,35 | 22–54 | LOWER 60–66% | SOUL | none |
| 8 | into fog. | INTO FOG | https://safebooru.org/images/3869/91442b26f37c1e2198bc4d2b7436e51d63c8899d.jpg | 2048x1536 | Brook kneeling in grey mist. Aklir @AklirKiefer (twitter.com/AklirKiefer/status/1974374035376255071); "Day IV Aklir" signed ~75–88,10–25. Partial match: mist that reads as fog | 90,55 | 58–100 | TOP 30–38% | FOG | none |
| 9 | Finding his own body took a year. | A YEAR TO FIND HIS BODY | https://safebooru.org/images/1026/40f61c7de70c4155e31677f766ce597fe71ef0e8.jpg | 1200x1800 | Brook as a bare skeleton among smoke. daonepiece (daonepiece.tumblr.com/post/652645703233961984); tumblr mark bottom left | 45,15 | 0–84 | LOWER 58–66% | YEAR | none |
| 10 | By then it was bones, | BONES | https://safebooru.org/images/1026/fb9ffbf6fc28de3f160e215a21151a2f1bff8787.jpg | 1536x2048 | Monochrome Brook, ribcage open, violin. @Kith_0121 (twitter.com/Kith_0121/status/1773773270720053572) | 60,20 | 25–100 | LOWER 60–66% | BONES | none |
| 11 | except the afro. | EXCEPT THE AFRO | https://safebooru.org/images/794/24097311a7d06ebf38d42a75e4ca33dc68392cc2.jpg | 1775x2048 | Brook's huge afro with a tiny crown. @41waysU (twitter.com/41waysU/status/1962416135477026864) | 35,40 | 5–70 | LOWER 60–66% | AFRO | none |
| 12 | Strong roots. | STRONG ROOTS | https://safebooru.org/images/3922/9002063bfd0a07f14f9146b18c82fbdf79069514.jpg | 2716x3314 | Brook with his afro and cane on purple, smoke. @STAS_LI (x.com/stas_li/status/1870517008368042165); handle bottom right. Top edge is flat purple (edge sd 0.0): `source_gate` may refuse | 55,22 | 31–100 | LOWER 60–66% | ROOTS | 6941393 (used at 21); 4950459 vimart https://safebooru.org/images/4619/e99a3970a81dab6b1490d2b894e2f35e8cbc059d.jpg 2000x2500 |
| 13 | I'm alive and losing my fucking hair. | I'M LOSING MY HAIR | https://safebooru.org/images/4187/93bb4727affb7acacea5519a7d94b5aab9725f5b.jpg | 1080x1080 | Brook laughing, mouth wide, afro. Sergi Romero @SergiRomero (x.com/SergiRomero/status/1907556732055732604); "SR" mark bottom centre | 50,30 | 22–78 | LOWER 60–66% | HAIR | none |
| 14 | Next, fifty years alone | 50 YEARS ALONE | https://safebooru.org/images/4619/54701f655f31075e5faf13eab4dbf638c6db64d7.jpg | 1710x1932 | Brook alone, sepia sea, music notes. @torapunch (twitter.com/torapunch/status/716284523009314816) | 85,40 | 36–100 | LOWER 62–66% | ALONE | none |
| 15 | on a ghost ship, | ON A GHOST SHIP | FALLBACK https://static.wikia.nocookie.net/onepiece/images/6/69/Brook%27s_Ship_Before_Revelation.png | 1899x2460 | Brook's ghost ship in the Florian Triangle fog (official anime still) | ship 50,40 | 13–86 | LOWER 58–66% | GHOST SHIP | none |
| 16 | the song inside his skull. | THE SONG IN HIS SKULL | https://safebooru.org/images/4619/fcdf9362b41ea6bd24449eab74893059bc0b3a53.png | 2110x2842 | Skull Brook playing violin, blue light. jokar-xiii (deviantart.com/jokar-xiii/art/Brook-Soul-Violin-419503770); signature ~65,92 | 45,35 | 10–86 | LOWER 60–66% | SKULL | none |
| 17 | Laboon spent them smashing his head | SMASHING HIS HEAD | https://safebooru.org/images/4619/abffc2574f353ab71de0df6d64ae5df20f457b21.jpg | 2048x1430 | Laboon's scarred head, ink. bluechanas (bluechanas.tumblr.com/post/714815840740163584) | 20,30 | 0–39 | LOWER 55–66% | HEAD | wiki https://static.wikia.nocookie.net/onepiece/images/0/0d/Laboon_manga.png 1550x1103 (manga colour, scarred head) |
| 18 | into Reverse Mountain, waiting. | STILL WAITING | FALLBACK https://static.wikia.nocookie.net/onepiece/images/d/d4/Rumbar_Pirates_and_Laboon_Party.png | 1920x1080 | Laboon below the Twin Capes cliffs with the Rumbar crew (official anime still) | 27,65 | 18–50 | TOP 12–22% | WAITING | none |
| 19 | He still owes Laboon | HE OWES LABOON | https://safebooru.org/images/269/7b09820dd527ec573b8d89ae4327a93b0b005a65.jpg | 2400x3600 | Brook playing violin under Laboon. @artfromtina (twitter.com/artfromtina/status/1334189459370364928); handle ~85,45 | 32,47 | 16–100 | LOWER 62–66% | OWES | none |
| 20 | that song. | THAT SONG | https://safebooru.org/images/539/a96b622b350333998526c002648dda4c58ea3d44.jpg | 1963x1883 | Brook at the piano, hair flying. @Kith_0121 (twitter.com/Kith_0121/status/1969439643918860420) | 70,15 | 46–100 | LOWER 60–66% | SONG | none |
| 21 | A dead man | A DEAD MAN | https://safebooru.org/images/837/8644eb048b34f1f2b9e1f6a75e95b746a9684cbd.jpg | 1200x1650 | Grinning skeleton Brook, pink coat. @AMYKEM1 (x.com/AMYKEM1/status/1245734015321210881); "Happy Birthday / 4.3 Brook" lettering top right and bottom right (kept) | 45,30 | 23–100 | LOWER 60–66% | DEAD | none |
| 22 | keeping a promise | KEEPING A PROMISE | https://safebooru.org/images/4427/c6ddb18bb80e6047e747cd4abe5733933e6d30bd.jpg | 1458x1458 | Brook playing violin, sea behind. mygiorni (Pixiv 84412465, aiType 0 = 2020, unflagged); "@MYGIORNI" mark left edge ~3,45 | 20,20 | 0–56 | LOWER 60–66% | PROMISE | none |
| 23 | to a whale. | TO A WHALE | https://safebooru.org/images/3797/e8bbec9434a01c6ee04ca9257ce760791db6dcc3.jpg | 1500x2267 | Laboon rising in the middle, the Rumbar crew's ghosts around him, Brook singing above, piano below. @ke02152 (twitter.com/ke02152/status/1510548468200214529); "HAPPY BIRTHDAY 2022/4/3" lettering mid-frame (kept) | 50,52 | 8–93 | LOWER 62–66% or pick_band | WHALE | none |
| 24 | Who cries first? | WHO CRIES FIRST? | FALLBACK https://static.wikia.nocookie.net/onepiece/images/b/bf/Brook_Cries.png | 1919x1080 | Brook sobbing, hands over his face (official anime still, ep 378). Side edges are dark (edge sd ~8): check against `source_gate` | 50,40 | 34–66 | TOP 12–20% (pick_band) | CRIES | none |
| 25 | Comments. | COMMENTS | https://safebooru.org/images/4438/b330d03f8e7ccb86b39be94972b4df693228658d.jpg | 3508x5343 | Brook playing violin in crashing waves, crown. mygiorni (Pixiv 107519096, aiType 1) | 40,20 | 0–86 | LOWER 60–66% | COMMENTS | none |

**Source pages:**
- Each Safebooru post is at `https://safebooru.org/index.php?page=post&s=view&id=<id>`. Post ids by beat: 1 5209185,
  4 6884056, 5 6256409, 8 6134669, 9 5311250, 10 5309249, 11 6053149, 12 7203772, 13 7342168, 14 4836493,
  16 4987827, 17 5113310, 19 5739793, 20 6101770, 21 6941393, 22 4617386, 23 3966883, 25 4628721.
- Wiki stills are from the One Piece wiki file pages of the same names.

**Text placement:** every band sits more than 260 px from the focus face. Where a frame holds two subjects or busy
art (beats 2, 3, 23, 24), the renderer's `pick_band` has the final say. Text never goes on a face.

**Rejected after viewing:**
- 5293453, 4951116, 5300976: flat white background.
- 6287103 and 3758057: flat border. 3758057 is also human Brook with Yorki, not Luffy.
- 5432726: the afro boxer is not clearly Luffy, and the lettering would clash.
- 5188865: the signature edge drops Luffy.
- 6838027: "No Reuploading" mark.
- 6708992: looks painted-photoreal and the whale is not Laboon. Possible AI, not used.
- 4953876: only a Reddit source.
- 4610151: Nightmare Before Christmas crossover.
- 7119245: its "no AI training" mark and signature sit on the opposite edge from the skeleton.
- 134299: signature and whale sit on opposite edges.
- 4546176: title and credit across the middle.
- 6286931: middle finger.
- 6204920: flat black right edge.

---

## 3. Full script (read aloud)

```text
Brook already died, and Luffy signed him up anyway.
Poison killed the rest of his crew, Brook last.
Dying, they recorded one final song for a whale.
The Revive-Revive Fruit sent his soul back into fog.
Finding his own body took a year.
By then it was bones, except the afro. Strong roots.
I'm alive and losing my fucking hair.
Next, fifty years alone on a ghost ship, the song inside his skull.
Laboon spent them smashing his head into Reverse Mountain, waiting.
He still owes Laboon that song.
A dead man keeping a promise to a whale. Who cries first? Comments.
```

102 words (wc). Words per line: 9, 9, 9, 9, 7, 10, 7, 13, 10, 6, 13.

**Against the standard:**
- The claim is flat in line 1.
- The proof runs in order (lines 2 to 6): how he died, how he came back, what came back.
- The reframe is in line 3: the song for a whale, planted early.
- The stakes rise from line 8 to 10: fifty years for him, fifty years for the whale, and the debt still open.
- The close restates the hook ("A dead man") and ends on a comment question.

**Voice checks:**
- One "fucking": line 7. It is not in the first 3 s, not on screen, not in the titles.
- One aside about himself: line 7, "I'm".
- The wink is "Strong roots."
- No "because", no "which makes".
- Line 2 is read flat.

---

## 4. Titles, hashtags, description, pinned comment, swipe caption

**Titles (pick one):**
1. Brook Already Died #shorts #onepiece #anime
2. Only Brook's Afro Survived His Death #shorts #onepiece #anime
3. Brook Spent A Year Looking For His Own Body #shorts #onepiece #anime

**Description:**
Brook already died. Poison took his crew, his soul came back into the fog, finding his own body took a year, and only
the afro survived. Fifty years later he still owes Laboon a song.

Facts: One Piece chapters 442, 443, 486 to 488 (One Piece wiki).

Art credits: giopunkart, @Flag869870446, awfulowafalo (WAFALO), Aklir @AklirKiefer, daonepiece, @Kith_0121, @41waysU,
@STAS_LI, Sergi Romero @SergiRomero, @torapunch, jokar-xiii, bluechanas, @artfromtina, @AMYKEM1, mygiorni, @ke02152.
Anime stills: Toei Animation. One Piece by Eiichiro Oda.

#onepiece #brook #anime #manga #shorts

**Pinned comment:**
Brook still has the Rumbar Pirates' last song in his skull, and Laboon's still waiting at Reverse Mountain. Who cries
first when they meet? Subscribe. One new claim every day.

**Swipe caption (TikTok / Instagram):**
Brook already died. Poison took his crew, his soul got lost in the fog, finding his body took a year and only the afro
survived. He still owes Laboon a song. Who cries first? #onepiece #brook #laboon #anime #manga

**Swipe post (5 slides, 1080x1920 and 1080x1350, Rye):**
1. BROOK ALREADY DIED (beat 1 picture)
2. POISON KILLED HIS CREW. HE DIED LAST. (beat 4)
3. HIS SOUL CAME BACK. FINDING HIS BODY TOOK A YEAR. (beat 9)
4. ONLY THE AFRO SURVIVED. STRONG ROOTS. (beat 11)
5. HE STILL OWES LABOON THAT SONG. (beat 19)

---

## 5. Fact gate, facts cut, and gaps

Every page below was opened today (14 Dec 2026) through the One Piece wiki API (raw wikitext).

| Line | Claim | Source opened | Quote that proves it |
|---|---|---|---|
| 1 | already died | https://onepiece.fandom.com/wiki/Brook | "he died and was resurrected through the power of the Yomi Yomi no Mi." |
| 1 | Luffy signed him up | https://onepiece.fandom.com/wiki/Chapter_442 | "Luffy asks Brook to join his crew, which Brook replies "yes" to." |
| 2 | poison killed the rest of his crew, Brook last | https://onepiece.fandom.com/wiki/Brook/History (ref ch.488) | "the enemy had tainted their weapons with poison and the Rumbar Pirates' doctor was killed... the remaining Rumbar Pirates slowly succumbed to the poison and died one after another... until only Brook was left... Brook continued playing all alone until he finally succumbed to the poison and died." |
| 3 | recorded one final song for a whale | Brook/History and https://onepiece.fandom.com/wiki/Chapter_488 | History: "play one last song that would be recorded on a Tone Dial... Brook promised his crewmates that he would take this Dial and play it for Laboon to hear." Ch.488: "they still sing the Binks' Sake song which they record on a tone dial for Laboon as their last great performance" |
| 4 | Revive-Revive Fruit; soul back into fog | https://onepiece.fandom.com/wiki/Yomi_Yomi_no_Mi | "In the VIZ manga and Funimation adaptations, it is called the Revive-Revive Fruit." and "his soul was able to return after his death, but he lost his body because of the fog." |
| 5 | a year to find his body | https://onepiece.fandom.com/wiki/Brook/History (ref ch.487) | "he had lost his body because of the fog in the area (it made it hard to find the ship) and had to search for it for one year." |
| 6 | bones, except the afro, strong roots | Brook/History | "When he finally found his body, it was just a pile of bones. Only his afro remained intact because it "had strong roots."" |
| 8 | fifty years alone | https://onepiece.fandom.com/wiki/Brook | "Brook drifted alone in the Florian Triangle for 50 years" (History: "The fifty years Brook spent stranded on the ship were very harsh and painful") |
| 8 | ghost ship | https://onepiece.fandom.com/wiki/Chapter_442 | "meet a living skeleton, Brook, on a huge ghost ship." |
| 8 | the song inside his skull | https://onepiece.fandom.com/wiki/Chapter_488 | "Brook opens the top part of his skull, and removes a tone dial... he's kept it with him all this time" |
| 9 | Laboon smashing his head into Reverse Mountain, waiting | https://onepiece.fandom.com/wiki/Laboon | "Over the years that would pass, Laboon gained many scars on his head from slamming into the Reverse Mountain." Section title: "Fifty Years of Waiting"; "so the whale still awaits their return to this day." |
| 10 | he still owes Laboon that song | Brook/History and https://onepiece.fandom.com/wiki/Brook | History: "promised his crewmates that he would take this Dial and play it for Laboon to hear." Brook page: "His dream is to reunite with his old friend, Laboon, at Reverse Mountain" |
| 11 | a promise to a whale | Brook/History (ref ch.103-104, 487) | "They promised Laboon then that they would come back for the whale after going around the world." |

**Facts cut:**
- **"The only Straw Hat who has died."** No page opened today states "only". The line says "already died", which the
  Brook page states.
- **The 10 years before Thriller Bark, the shadow theft and Ryuma:** cut for length.
- **Brook's age, 38 at the flashback (ch.487):** cut for length.
- **The new Esperia backstory (ch.1146+):** off topic.
- **Laboon stopped smashing after Luffy painted the Jolly Roger** (cover 631): not said. The line says only that he
  spent the years smashing his head, which the Laboon page states.

**Gaps and things not checked:**
- **Channel upload list:** not checked against vidIQ since DONE.md's 10 Dec refresh (the call costs credits). DONE.md
  and the repo were checked.
- **Whether Brook and Laboon have met yet:** the wiki's Laboon page ends at Egghead (ch.1113-1116) with Laboon still at
  the Twin Capes. Later chapters were not checked. The script only says he "still owes" the song, which the latest
  pages opened support, and the close is a question.
- **Line 9 nuance:** "spent them" (the fifty years). The wiki says the scars came "over the years". Laboon stopped
  after meeting Luffy, two years or so before Brook joined.
- **Fallback beats:** 7 of 25 are official anime stills (reasons above).
- **Partial noun matches:** beat 3 (grave, not the fight) and beat 8 (grey mist as fog).
- **`source_gate` risks:**
  - Beat 12 has a flat purple top (spares are named).
  - Beat 24 has dark side edges.
- **AI flag:** read only for the Pixiv sources (4617386 aiType 0, 4628721 aiType 1). The X, Tumblr and DeviantArt picks
  were judged by eye.
- **Two artists appear twice** (Kith_0121 at 10 and 20, mygiorni at 22 and 25). They are different pieces, and no
  picture is a crop of another.

---

## 6. Length

102 words at ~120 wpm comes to ~51 s. 25 beats average 2.0 s. If the voice runs long, trim "Next," from line 8 and
"anyway" from line 1 before cutting any beat.

---

## 7. PER PLATFORM (spec of 11 Dec)

**YouTube 1, slideshow Short:** 7 slides, 2.8 s each, no voice, music only.
1. BROOK ALREADY DIED (beat 1)
2. POISON KILLED HIS CREW. HE DIED LAST. (beat 4)
3. HIS SOUL CAME BACK INTO FOG (beat 8)
4. FINDING HIS BODY TOOK A YEAR (beat 9)
5. ONLY THE AFRO SURVIVED (beat 11)
6. 50 YEARS ALONE ON A GHOST SHIP (beat 14)
7. HE STILL OWES LABOON A SONG (beat 19)

**YouTube 2, narrated Short:** the full script above, 25 beats.

```text
Title: Brook Already Died #shorts #onepiece #anime
Voice: section 3 script, his clone, line 2 read flat
Captions: section 8 list
End: hold beat 25 for 1 s, no spoken subscribe
```

**YouTube 3, image post:** beat 11 picture, text "Brook died, his soul spent a year finding his body, and only the
afro survived. Strong roots." Poll: "Who cries first when Brook meets Laboon?" Brook / Laboon.

**TikTok 1, photo post:** the 7 slides of YouTube 1, plus the swipe caption (section 4).

**TikTok 2, video 15–30 s:**
- Lines 1, 4, 5, 6, 10 and 11 only (~55 words, ~28 s).
- Beats 1–2, 7–12, 19–25.
- No Subscribe.

**Instagram 1, carousel 1080x1350, 11 slides:**
- One slide per line. The picture is the line's first beat, re-cut to 4:5 around the same focus.
- Caption: the swipe caption.
- Hashtags (5): #onepiece #brook #laboon #anime #manga.

**Instagram 2, Reel:**
- The YouTube 2 video.
- Keep text out of the top 14%, the bottom 35% and the side 6% safe zones.
- TOP band lines at 12–14% move down to 15%.
- The LOWER band already sits above 65%.

---

## 8. CRAFT (copy spec of 11 Dec)

**Text treatment:** ALL CAPS, Rye, white fill, black stroke.

**Emphasis (neon yellow #FFE600):** DIED, LUFFY, POISON, LAST, SONG, WHALE, SOUL, FOG, YEAR, BONES, AFRO, ROOTS,
HAIR, ALONE, GHOST SHIP, SKULL, HEAD, WAITING, OWES, DEAD, PROMISE, CRIES.

**Narrated captions (one per beat):**
1. BROOK ALREADY DIED
2. AND LUFFY SIGNED HIM UP ANYWAY
3. POISON KILLED THE REST OF HIS CREW
4. BROOK LAST
5. DYING, THEY RECORDED ONE FINAL SONG
6. FOR A WHALE
7. THE REVIVE-REVIVE FRUIT SENT HIS SOUL BACK
8. INTO FOG
9. FINDING HIS OWN BODY TOOK A YEAR
10. BY THEN IT WAS BONES
11. EXCEPT THE AFRO
12. STRONG ROOTS
13. I'M ALIVE AND LOSING MY F***ING HAIR
14. NEXT, FIFTY YEARS ALONE
15. ON A GHOST SHIP
16. THE SONG INSIDE HIS SKULL
17. LABOON SPENT THEM SMASHING HIS HEAD
18. INTO REVERSE MOUNTAIN, WAITING
19. HE STILL OWES LABOON
20. THAT SONG
21. A DEAD MAN
22. KEEPING A PROMISE
23. TO A WHALE
24. WHO CRIES FIRST?
25. COMMENTS.

**First frame:** beat 1, Brook's skull and violin, with "BROOK ALREADY DIED" in the LOWER band.

**Movement:**

| # | Line | Picture | Dwell | Move | Caption | Noun check |
|---|---|---|---|---|---|---|
| 1 | already died | skull with violin | 2.0 | slow push in | BROOK ALREADY DIED | yes |
| 2 | Luffy signed him up | Luffy on the piano | 2.2 | pan left to right, Luffy to Brook | AND LUFFY SIGNED HIM UP ANYWAY | yes |
| 3 | poison, crew | Rumbar grave | 2.0 | slow push, no shake | POISON KILLED THE REST OF HIS CREW | partial |
| 4 | Brook last | skull profile | 1.4 | slow drift | BROOK LAST | yes |
| 5 | final song | band by candlelight | 2.0 | slow push | DYING, THEY RECORDED ONE FINAL SONG | yes |
| 6 | whale | young Laboon | 1.4 | push in on Laboon | FOR A WHALE | yes |
| 7 | soul back | soul to skeleton | 2.2 | push in | THE REVIVE-REVIVE FRUIT SENT HIS SOUL BACK | yes |
| 8 | fog | grey mist | 1.4 | drift right | INTO FOG | partial |
| 9 | a year | bare skeleton | 2.2 | tilt down | FINDING HIS OWN BODY TOOK A YEAR | yes |
| 10 | bones | ribcage | 1.6 | push in | BY THEN IT WAS BONES | yes |
| 11 | afro | huge afro | 1.6 | pull out, afro fills | EXCEPT THE AFRO | yes |
| 12 | strong roots | afro and smoke | 1.2 | snap zoom | STRONG ROOTS | yes |
| 13 | hair | laughing Brook | 2.0 | wobble | I'M ALIVE AND LOSING MY F***ING HAIR | yes |
| 14 | fifty years alone | lone Brook, sea | 2.0 | very slow push | NEXT, FIFTY YEARS ALONE | yes |
| 15 | ghost ship | ship in fog | 1.6 | rise up the hull | ON A GHOST SHIP | yes |
| 16 | song in his skull | skull and violin | 2.0 | push to skull | THE SONG INSIDE HIS SKULL | yes |
| 17 | smashing his head | scarred Laboon | 2.0 | shake on "smashing" | LABOON SPENT THEM SMASHING HIS HEAD | yes |
| 18 | Reverse Mountain | Laboon below the cliffs | 2.2 | tilt up the cliff | INTO REVERSE MOUNTAIN, WAITING | yes |
| 19 | owes Laboon | Brook under Laboon | 1.8 | tilt up to Laboon | HE STILL OWES LABOON | yes |
| 20 | that song | Brook at piano | 1.4 | slow push | THAT SONG | yes |
| 21 | dead man | grinning skeleton | 1.2 | push in | A DEAD MAN | yes |
| 22 | promise | Brook playing violin | 1.4 | drift left | KEEPING A PROMISE | yes |
| 23 | whale | Laboon and crew ghosts | 1.6 | pull out | TO A WHALE | yes |
| 24 | cries | Brook sobbing | 1.6 | slow push | WHO CRIES FIRST? | yes |
| 25 | comments | violin in the waves | 1.2 | hold-push | COMMENTS | yes |

**Narrated structure:**
- The hook is line 1 (0–3 s).
- The open loop is the song for a whale, planted in line 3 at about 15%. It pays off at line 10 (about 85%), and the
  40–50% beat is the afro turn.
- It ends on the open question.
- No spoken subscribe (it is in the pinned comment).
- The loop back to the hook is made with the words ("A dead man"), never by showing beat 1 again.

**Slideshow dwell:** 2.8 s a slide. **Poll:** "Who cries first when Brook meets Laboon?" Brook / Laboon.
