---
name: daily-briefing
description: Nnethermind's morning brief. Use when he says "daily briefing", "what's next", "how's the channel going", or a morning run starts. Gives the numbers, what is stuck and one next task.
---

# Daily briefing

1. Run `python3 packaging/studio.py brief`.
2. If the numbers are more than 3 days old, refresh them (15 credits):
   - Channel ID is in `knowledge/brand.json`. Window: the last 34 days.
   - Save each vidIQ answer unchanged in `knowledge/raw/`. `packaging/studio.py` lists the exact calls at the top.
   - Page `vidiq_user_videos` until the uploads cover the window, and join the pages into one `videos` list.
   - `knowledge/raw/` is never committed: this repo is public. Add new public uploads to `shorts/DONE.md`.
   - Write the time to `pulled.txt`, run `python3 packaging/studio.py score --titles`, then run the brief again.
3. Read the newest comments on PR 79 and the newest blocks in the group chat doc. Anything stuck there beats the script's pick.
4. Look at what went out yesterday. Flag a missed slot, two copies of one video, or 5 or more uploads inside 45 minutes.
5. If a finding changed, update `knowledge/WHAT-WORKS.md`.

Reply in under 120 words, plain, for a phone: views and subs, best and worst post, what is stuck, then **one** task.
Say what was not checked. Never post, upload, delete, spend or change a schedule from here.
