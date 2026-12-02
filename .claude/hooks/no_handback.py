#!/usr/bin/env python3
"""Stop hook: blocks Claude from ending a turn on a message that hands the work back to Courtney.

His order, 3 Dec 2026: "How do I stop this then? ... How do I stop you lying again?" Claude's rules already say
never ask him to carry a message, repeat himself, or approve what he has said; Claude broke that the same night.
This check runs outside Claude: if the last message contains one of those shapes, the stop is refused and Claude
has to rewrite the message. It lets a question through only when it is about spend, publishing, deleting or a login.
"""
import json, re, sys

BANNED = [
    (r"\b(say|tell me|send (me|it)|reply with|let me know)\b[^.?!\n]{0,80}\band i(?:'| wi)ll\b", "asks him to say something before Claude acts"),
    (r"\bif you (know|want|have|would like|'d like)\b[^.?!\n]{0,80}\b(send|say|tell|let me know)\b", "hands the next step back to him"),
    (r"\b(your call|up to you|want me to|should i|shall i|do you want me)\b", "asks him to decide something Claude can decide"),
    (r"\b(tell|ask|message) (muse|gemini|her|him)\b[^.?!\n]{0,40}\b(in (her|his|its|their) chat|yourself)\b", "sends him to another agent's chat"),
    (r"\bit won'?t happen again\b|\bi promise\b", "answers with a promise instead of the fix and its proof"),
]
ALLOWED_QUESTION = re.compile(r"\b(spend|cost|credits?|pay|buy|delete|remove for good|publish|make (it )?public|log ?in|sign ?in|password)\b", re.I)


def last_assistant_text(path):
    text = ""
    try:
        for line in open(path, errors="ignore"):
            try:
                o = json.loads(line)
            except Exception:
                continue
            if o.get("type") != "assistant":
                continue
            c = o.get("message", {}).get("content")
            if isinstance(c, list):
                t = "\n".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
                if t.strip():
                    text = t
    except Exception:
        return ""
    return text


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    if data.get("stop_hook_active"):
        return 0                                   # never loop: one rewrite, then let it go
    text = last_assistant_text(data.get("transcript_path", ""))
    if not text:
        return 0
    hits = []
    for pat, why in BANNED:
        m = re.search(pat, text, re.I)
        if m and not ALLOWED_QUESTION.search(text[max(0, m.start() - 200):m.end() + 200]):
            hits.append(f'"{m.group(0)[:80]}": {why}')
    if not hits:
        return 0
    print(json.dumps({"decision": "block", "reason": "Rewrite the last message before stopping. It breaks the locked rules in CLAUDE.md: "
                      + "; ".join(hits) + ". Do the thing yourself or send it to Muse or Gemini in the group chat doc, then say what was done with its proof."}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
