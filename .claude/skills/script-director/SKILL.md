---
name: script-director
description: Writes a Nnethermind swipe, Short or long video script with every line sourced. Use for "write the script", "make the swipe", or when a topic has his yes.
---

# Script director

Read `shorts/VOICE.md`, `knowledge/WHAT-WORKS.md` and the draft gate in `CLAUDE.md` first. A line he wrote is used exactly.

1. Facts first. Open the page for each fact and copy the words that prove it. If it is only implied, say "implied" or cut it.
   Fandom pages read cleanly through `https://<series>.fandom.com/api.php?action=parse&page=<Page>&prop=wikitext&format=json`.
2. Not proven yet: mark it `[VERIFY]`. Nothing leaves this step with one open.
3. Write to the format:
   - **Swipe:** cover plus five slides, one hard fact each with a name in it. Copy the layout of
     `shorts/swipes/shark-devil-fruit-fridge.md`. The caption asks which number they did not know.
   - **Short:** one cut, 30 to 40 seconds, his voice, told as a story. No silent slideshow version.
   - **Long:** 2 to 3 minutes, 300 to 500 words, widescreen, one argument.
4. A swipe that hits gets a Short on the same subject, and that Short links only to a long video on that subject.
5. Run `python3 packaging/studio.py check <file>` on swipes and `python3 packaging/title_check.py` on titles. Fix every FAIL.
6. Keep the package short: words, sources, one picture per beat, captions. No essay about the script.
7. Set the board row to `script`. `script_ok` becomes `yes` only when he has said yes to those words.
