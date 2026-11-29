# BUILD REPORT — "Nika Told Luffy He's Dead" (Sarotsi template Short)

Built 29 Nov 2026. **Video ID: -3giaDcAwsk** — uploaded PRIVATE via studio/tools/yt-upload (channel guard passed: nnethermind UCpE0Ce-qXmVWCwwqiW5bvxw), added to One Piece playlist PLPldxRU8l25s, read-back verified (title exact, privacy private).
**Studio thumbnail step NOT done — parent's step, per brief.**

## Final file
- `nika-template-final.mp4` — 1080×1920, 30fps, **14.000s**, CRF 15, AAC 192k, 7.7 MB.
- Format: static full-bleed Gear 5 Luffy background · centre card (dark navy #0c1424, purple border #8a2be2, 918px wide) with header "nnethermind / @nnethermind" · constant headline (exact): "What is happening in Chapter 1200?! Nika talks to Luffy — and tells him Monkey D. Luffy is dead!" · 5 panels × 2.8s in the card window (870×544), Ken Burns zoom/pan on each, RGB-split glitch on the 4 internal cuts · loud phonk bed full 14s, no fade-out · NO captions, NO voice, NO end card.

## ART SOURCE — countermand applied
Courtney countermanded mid-build ("Don't use AI art because you'll make it look not good. It won't be right."). **Zero AI images used. fal image spend: $0.00** — no image generation was ever submitted (only account-status and pricing reads ran before the countermand arrived). All five panels + background are REAL official One Piece material:

| # | Beat | Real source | Native res |
|---|------|-------------|-----------|
| BG | Laughing Gear 5 Luffy, full-bleed | Toei official Ep 1158 (EN dub) clip UjLRAR-qzMI, frame t=70.0s | 1920×1080 |
| 1 | G5 Luffy, dark moment | Toei official Ep 1127 clip Ka4Blpx_oqw, frame t=28s — Luffy strained, chest scar lit, dark purple field | 1920×1080 |
| 2 | Nika as a presence | Elbaf mural (ch. 1138), crop (380,180)–(1260,730) — Nika figure mid-war, demon claw + sun at edge | 2702×1328 mural |
| 3 | Village + cloaked figure | Elbaf mural, crop (1180,750)–(2060,1300) — black horned giant from behind + ark/villagers | 2702×1328 mural |
| 4 | Nika wider / the dark power | Elbaf mural, crop (150,150)–(1030,700) — demon head + claw over the sun disc, Nika silhouette right | 2702×1328 mural |
| 5 | Zoro + Sanji facing danger | Toei Ep 1158 clip UjLRAR-qzMI, frame t=85s, crop x0–1100/y300–987 — Sanji left, Zoro centre, charging | 1920×1080 |

Mural panels duotone-graded (deep purple-black / dark red / warm white) to carry the template's red-purple-black palette — a grade on real art, not generated art. All crops 1.0x native (mural) or downscales (anime frames); panel 5 crop→window = 0.8x. Registered in studio/used-panels.md.

## Music
No phonk/dark track exists in studio/MUSIC_BANK.md (metal + Kevin MacLeod only), so the bed was generated: **fal minimax/music-3**, request 01a22443-b160-7333-99c1-263e58f9499b, seed 1756604749 — dark phonk instrumental, 20.02s WAV. Trimmed to the 1.0–15.0s window, +5dB with limiter (≈ −10.5 LUFS), micro-fades at the joins only, exactly 14.000s, no fade-out.
**Music spend: ≈ $0.04** (20.02 audio-seconds at the brief's verified $0.002/s rate; fal's pricing endpoint quoted $0.00017/compute-second — the connector returns no per-job charge, so the itemised figure is the rate-based estimate).
**Total fal spend this build: ≈ $0.04 (music only). Images: $0.00.**

## Gates
- ffprobe: video 1080×1920 + audio stream present ✅ · duration 14.000s ✅
- Full playback watch: frame strip extracted across the whole file (0 / 1.4 / 2.8 / 4.2 / 7.0 / 9.8 / 12.6 / 13.9s — `verify/frame-strip.jpg`) and viewed: all 5 panels cycle in order, glitch visible on the 2.8s cut, card + headline + background constant throughout ✅
- Loop check: frame 0 = panel 1 composite; the loop wraps panel 5 → panel 1 with the same hard-cut grammar as every internal cut — no seam beyond the format's own cuts ✅
- Every panel viewed full-size before use ✅ (panel 2 crop re-framed 3× until the Nika figure was in frame; no deformed hands/faces — real frames/panels throughout)
- Upload read-back: title exact, Private, playlist add confirmed ✅

## Deviations (each with reason)
1. **AI art → real art** (Courtney's countermand, above). The five beats were re-sourced from anime frames + the Elbaf mural.
2. **Panel 1 substitution**: no real frame exists of Gear 5 Luffy lying unconscious wreathed in black smoke (the ch. 1199 form is never shown unconscious; the anime has no equivalent shot). Substituted the darkest real G5 close-up on hand — Ep 1127 t=28s, scar lit on a dark field — same beat (Luffy, dark, marked).
3. **Panel 3 substitution**: the mural has no separate "village under a red storm sky" composition; the crop used is the mural's own village/ark + giant black cloaked figure region — same beat, real panel.
4. **Panel 5 substitution**: no single real frame has Zoro + Sanji facing a tall shadow figure in a forest; used the real Ep 1158 frame of the two charging side by side on Elbaf — same pairing, danger implied by the charge.
5. **Background upscale 1.78x**: the 9:16 face crop (607×1080 native) is enlarged to 1080×1920. The background sits behind the card and matches the source format's own treatment (Sarotsi's background is likewise an enlarged still); saturation + unsharp applied. Logged against the ~1.5x house cap — background only, all five panels are at or under 1.0x.
6. **Background frame adjacency**: t=70.0s was chosen over the bigger laugh at t=68.5s because t=68.6s is the REGISTERED Nika v2 thumbnail frame (live video BHaJECuQav8) — t=70.0 is a different frame (open grin, eyes open). The Toei watermark falls outside the 9:16 face crop.
7. **Mural region overlap**: panels 2–4 are my own crops of the same mural the sibling Imu/Joyboy build is sourcing from; its registered beats (L1/L4/L6/L8) are different framings for a different video, and used-panels.md had no mural entries when checked. My crops are now registered.
8. **First render scrapped**: v1 of the render held panel 1 for the full 14s (zoompan fed looped inputs — each panel segment ballooned). Caught by the frame-strip gate, re-rendered with single-frame inputs, strip re-verified. The scrapped render was never uploaded.
9. **Music windowing**: generated track is 20.02s; the loudest-continuous 14s window (1.0–15.0s) was used so the bed starts at full energy with zero dead air.

## V2 — real-track rebuild (29 Nov 2026)

Courtney's verdict on v1's generated bed: "sounds like I'm in a submarine" — he ordered the swap to the real track. **Video ID: 4v47OJ8DKIg** — uploaded PRIVATE via the same pipe (channel guard passed: nnethermind UCpE0Ce-qXmVWCwwqiW5bvxw), One Piece playlist PLPldxRU8l25s, read-back verified (title exact, privacy private). **Studio thumbnail step NOT done and v1 NOT deleted — parent's steps, per brief.**

- **Final file:** `nika-template-final-v2.mp4` — video stream copied bit-identical from v1 (stream-copy MD5 `22512351cf17361c5e2af5f52b2b9d5d` on both files; decoded frame at t=7.0s hash-identical). Only the audio changed.
- **Track source:** "MONTAGEM GLORIA (Slowed)" — Rushex · Avenxir · MONTAGEM, the exact track credited on the Sarotsi original. Official auto-generated YouTube upload **HMJPG2I42xg** ("Provided to YouTube by void", ℗ 2026 void, album MONTAGEM GLORIA, released 2026-08-07), 92s. Audio pulled at best quality: itag 251 Opus (~138 kbps), saved as `work/track-gloria-slowed-full.webm` (91.72s).
- **Pull route (what worked):** the shell is bot-walled for yt-dlp (not installed; not retried, per brief) and the public Piped instances are dead/shutdown and cobalt's public API now demands auth — the route that worked was the one API-enabled Invidious instance (yt.chocolatemoo53.com), whose stream manifest gave signed googlevideo URLs; the Opus file was fetched directly with curl.
- **Window:** 21.749–35.749s of the track — the loudest continuous 14s by per-0.25s RMS analysis (avg RMS −2.73 dB, deep in the first full chant plateau; the track runs intro 0–9s → chant plateau ~10–39s → dip ~40–48s → plateau ~49–77s → outro fade). The Sarotsi Short's exact window is not identifiable from outside, so the strongest chant-plateau window stands in for it. NO fade-out — hard 14.000s cut, loops with the video.
- **Loudness:** the raw window measures −2.69 LUFS integrated / +1.96 dBTP (an extremely hot master). Gain-only adjustment of **−7.81 dB** (no limiter, no EQ, no low-pass, nothing that muffles) → final file measures **−10.60 LUFS integrated, −3.75 dBTP**, matching v1's ≈−10.5 LUFS intent.
- **Audio identity proof:** cross-correlation of v2's audio against the pulled track peaks at the 21.749s window start with **r = 0.9979** — it is the real recording, in the logged window.
- **Gates:** ffprobe 1080×1920 + AAC stream, duration 14.000s ✅ · video bitstream MD5 = v1 ✅ · frame @7.0s identical ✅ · loudness logged above ✅ · upload read-back (title exact, Private, playlist) ✅
- **Metadata:** `upload-metadata-v2.json` (videoId 4v47OJ8DKIg saved inside). Title exact; tags identical to v1 (456 chars); description = v1's line + the credit "MONTAGEM GLORIA (Slowed) — Rushex, Avenxir & Montagem". Spend: $0.00 (no generation anywhere in v2).

### V2 deviations
1. **Pull route**: loader.to/browser route replaced by the Invidious-manifest + curl route — as a subagent run there is no live browser in the loop, and the brief allowed "another real route" provided it was logged; the file pulled is the official upload's own best-quality audio stream, so nothing about the deliverable changed.
2. **Window start 21.749s, not a round 21.75s**: Opus packet granularity on the seek; measured post-build by cross-correlation and logged as the true offset.
3. **Gain −7.81 dB is a reduction, not a boost**: v1's bed was *raised* to −10.5 LUFS; the real master sits at −2.69 LUFS, so matching the same loudness intent meant turning it *down*. Pure gain either way, per brief.

## Files
- Final: `nika-template-final.mp4` · Upload metadata: `upload-metadata.json` (videoId inside the uploader's read-back; also this report)
- Panels: `panels/panel1–5.png` · Card layers + sources: `work/` (card-back.png, card-front.png, bg-final.png, geometry.json, prep.py, phonk-raw.wav, phonk-14.wav)
- Verify: `verify/frame-strip.jpg` + per-timestamp frames
