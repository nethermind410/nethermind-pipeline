#!/usr/bin/env python3
"""Full-bleed template Short + swipe slides. Courtney's Short Production Standards (5 Dec 2026, pasted to Claude):

1. Full-bleed imagery: the picture fills the frame edge to edge. No boxes, no rounded containers, no shapes behind text.
   Bold, high-contrast type sits straight on the art.
2. Progressive text reveal: a line never lands as a block. It comes in phrase by phrase; the final phrase (the
   punchline) is held back until late in the beat, then holds.
3. Picture locked to the line: each line opens on the character or thing it names; the second shot punches in on the
   face (or shows "file2", the thing the punchline names) as the punchline lands.
4. Depth: halftone dots, drifting particles and a glow on the punchline. (2.5D layer separation and puppet-pin warping
   need a cut-out model this session cannot install: not done yet.)
5. Pacing: the picture cuts or shifts every 1.6 s (inside his 1.5 to 2.0 s). Five lines at that pace run 17.6 s.

    python3 shorts-template/fullbleed.py <config.json>

Same config as build.py (headline, background, five panels with fact/source/quote, font, music). Optional per panel:
  "fb":    [x0, y0, x1, y1]  the region of the source to fill the frame with (cut to 9:16 around its centre).
                              Default: the full height of the source around the centre of "box".
  "focus": [x, y]            where the second shot punches in (the face). Default: centre of "box".
  "text":  "top" | "bottom"  where the words sit, in the art's open space. Default bottom.
  "file2", "box2", "fb2", "focus2": a second picture for shot two (the thing the punchline names). Default: punch in.
"music" must be at least 17.6 s long. Writes <slug>.mp4 (17.6 s), slides/ (cover + five) and check.jpg, like build.py.
"""
import json, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import Face, ACCENTS, fact_gate, strip

W, H, FPS = 1080, 1920, 30
HOOK_F = 48                       # 1.6 s hook: the headline over the background
FACT_F = 96                       # 3.2 s a line: two shots of 1.6 s (wide, then punch in on the face / the punchline)
PUNCH = 0.58                      # the punchline phrase lands 58% into the line (just after the cut to shot two)
SAFE, ICONS = 120, 230            # words stay 120 px from the sides and clear of the right-hand icon column
TOP_Y, BOT_Y = 300, 1470          # text top (top placement) / text bottom (bottom placement): inside the 4:5 crop
MAX_UP = 2.0                      # a picture is never shown more than 2x its real size (soft, mushy art fails the look gate)


def cover(img, box, focus=None):
    """The largest 9:16 cut of img inside box, centred on focus (or the box centre)."""
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    if bw * 16 > bh * 9:
        h = bh; w = round(h * 9 / 16)
    else:
        w = bw; h = round(w * 16 / 9)
    cx, cy = focus or ((x0 + x1) / 2, (y0 + y1) / 2)
    l = min(max(round(cx - w / 2), x0), x1 - w); t = min(max(round(cy - h / 2), y0), y1 - h)
    return img.crop((l, t, l + w, t + h))


def plate(src, p):
    """The full-bleed picture for one line, at 1.15x frame size so it can move, and its enlargement."""
    img = Image.open(src).convert("RGB"); sw, sh = img.size
    b = p.get("box") or [0, 0, sw, sh]
    fb = p.get("fb") or [0, 0, sw, sh]
    focus = p.get("focus") or [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]
    cut = cover(img, fb, focus)
    up = H / cut.size[1]
    big = cut.resize((round(W * 1.15), round(H * 1.15)), Image.LANCZOS)
    return big, up, focus, cut


def texture(seed):
    """Halftone dots (comic print) for depth. Fixed for a set."""
    t = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    for y in range(0, H, 9):
        for x in range((y // 9) % 2 * 4, W, 9):
            d.ellipse([x, y, x + 2, y + 2], fill=(0, 0, 0, 34))
    return t


class Words:
    """One line of words laid out once, drawn with the first k words showing, so nothing jumps as words arrive."""
    def __init__(self, text, font, size, accent, maxw, where, upper=False):
        if upper:
            text = text.upper()
        while True:
            f = Face(font, size); lines, cur = [], []
            for w in text.split():
                if cur and f.length(" ".join(cur + [w])) > maxw:
                    lines.append(cur); cur = [w]
                else:
                    cur.append(w)
            lines.append(cur)
            if len(lines) <= 5 or size <= 54:
                break
            size -= 4
        self.f, self.lines, self.lh, self.acc = f, lines, round(size * 1.12), accent
        self.n = sum(len(l) for l in lines)
        top = TOP_Y if where == "top" else BOT_Y - self.lh * len(lines)
        self.pos = []                                   # (x, y, word) for every word, left aligned at SAFE
        for i, ln in enumerate(lines):
            x = SAFE
            for w in ln:
                self.pos.append((x, top + i * self.lh, w)); x += f.length(w + " ")
        self.stroke = max(5, size // 11)

    def phrases(self):
        """Cumulative word counts at which each phrase is complete. Phrases end at , . : ; ? ! The final phrase is
        the punchline; a line with no break holds back its last third."""
        words = [w for _, _, w in self.pos]; ends = [i + 1 for i, w in enumerate(words[:-1]) if w[-1] in ",.:;?!"]
        ends = [e for e in ends if 2 <= e <= self.n - 2] + [self.n]
        if len(ends) == 1:
            ends = [self.n - max(2, self.n // 3), self.n]
        if len(ends) > 3:                                  # at most three steps: keep the last break and the middle one
            ends = [ends[len(ends) // 2 - 1], ends[-2], ends[-1]]
        self.punch_from = ends[-2]
        return ends

    def layer(self, k, mark_last=True):
        """RGBA layer with the first k words. The punchline phrase is set in the franchise colour with a glow."""
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        for x, y, w in self.pos[:k]:                    # soft shadow under the letters (not a box)
            self.f.draw(sd, (x + 6, y + 8), w, fill=(0, 0, 0, 200), stroke_width=self.stroke + 4, stroke_fill=(0, 0, 0, 200))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
        pf = getattr(self, "punch_from", self.n - 1) if mark_last else self.n
        if k > pf:                                         # glow behind the punchline letters
            gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
            for x, y, w in self.pos[pf:k]:
                self.f.draw(gd, (x, y), w, fill=self.acc, stroke_width=self.stroke + 10, stroke_fill=self.acc)
            im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(16)))
        d = ImageDraw.Draw(im)
        for j, (x, y, w) in enumerate(self.pos[:k]):
            col = self.acc if j >= pf else "white"
            self.f.draw(d, (x, y), w, fill=col, stroke_width=self.stroke, stroke_fill="black")
        return im


def schedule(ends, frames, lead=2):
    """(frame, words showing) steps: early phrases come in through the first shot, the punchline lands at PUNCH."""
    if len(ends) == 1:
        return [(lead, ends[0])]
    early = ends[:-1]; gap = max(8, int(frames * 0.42) // len(early))
    return [(lead + i * gap, e) for i, e in enumerate(early)] + [(int(frames * PUNCH), ends[-1])]


def shown(steps, f):
    k = 0
    for at, e in steps:
        if f >= at:
            k = e
    return k


def particles(seed, n=46):
    r = random.Random(seed)
    return [(r.uniform(0, W), r.uniform(0, H), r.uniform(-0.6, 0.6), r.uniform(-3.2, -0.8), r.uniform(2, 6), r.randint(60, 170))
            for _ in range(n)]


def draw_particles(frame, ps, t, acc):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, vx, vy, s, a in ps:
        px, py = (x + vx * t) % W, (y + vy * t) % H
        d.ellipse([px - s, py - s, px + s, py + s], fill=(255, 240, 210, a))
    frame.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.4)))


def shot(big, t, n, kind):
    """One frame of a moving plate: kind 'wide' pushes in slowly, 'punch' starts tighter on the focus and drifts."""
    bw, bh = big.size
    if kind == "wide":
        z = 1.0 + 0.06 * t / n
        cx, cy = bw / 2, bh / 2
    else:
        z = 1.18 + 0.05 * t / n
        cx, cy = bw / 2, bh * 0.45
    w, h = W / z * (bw / W) / 1.15, H / z * (bh / H) / 1.15
    l = min(max(cx - w / 2, 0), bw - w); u = min(max(cy - h / 2, 0), bh - h)
    return big.resize((W, H), Image.BILINEAR, box=(l, u, l + w, u + h))


def build(cfgp):
    cfg = json.load(open(cfgp)); root = os.path.dirname(os.path.abspath(cfgp)); fact_gate(cfg)
    src = os.path.join(root, cfg.get("sources", "sources")); font = cfg.get("font")
    acc = cfg.get("accent") or ACCENTS.get(font, "#ffcc33")
    report, plates, punch = [], [], []
    for i, p in enumerate(cfg["panels"], 1):
        big, up, focus, cut = plate(os.path.join(src, p["file"]), p)
        report.append({"panel": i, "file": p["file"], "cut": list(cut.size), "shown_at": round(up, 2)})
        if up > MAX_UP:
            sys.exit(f"panel {i} ({p['file']}) would be shown {up:.2f}x its size (limit {MAX_UP}x): find a bigger real picture")
        plates.append(big)
        # the punch-in shot: a tighter 9:16 cut around the focus (the face), from the same source
        if p.get("file2"):                           # shot two is the thing the punchline names
            q = {"box": p.get("box2"), "fb": p.get("fb2"), "focus": p.get("focus2")}
            b2, up2, _, _ = plate(os.path.join(src, p["file2"]), q)
            if up2 > MAX_UP:
                sys.exit(f"panel {i} file2 ({p['file2']}) would be shown {up2:.2f}x (limit {MAX_UP}x)")
            punch.append(b2); report[-1]["file2_at"] = round(up2, 2); continue
        img = Image.open(os.path.join(src, p["file"])).convert("RGB")
        fb = p.get("fb") or [0, 0, *img.size]
        tight = [max(fb[0], focus[0] - cut.size[0] * 0.42), max(fb[1], focus[1] - cut.size[1] * 0.42),
                 min(fb[2], focus[0] + cut.size[0] * 0.42), min(fb[3], focus[1] + cut.size[1] * 0.42)]
        tc = cover(img, [round(v) for v in tight], focus)
        tup = H / tc.size[1]
        if tup > MAX_UP * 1.25:                      # too small to punch in sharply: reuse the wide plate, framed tighter
            punch.append(None)
        else:
            punch.append(tc.resize((round(W * 1.15), round(H * 1.15)), Image.LANCZOS))
        report[-1]["punch_at"] = round(tup, 2)
    b = cfg["background"]
    bgbig, bgup, _, _ = plate(os.path.join(src, b["file"]), {"box": b["box"], "fb": b["box"]})
    report.append({"background": b["file"], "shown_at": round(bgup, 2)})
    if bgup > MAX_UP:
        sys.exit(f"background would be shown {bgup:.2f}x (limit {MAX_UP}x): find a bigger real picture")

    tex, ps = texture(cfg["slug"]), particles(cfg["slug"])
    hook = Words(cfg["headline"], font, 132, acc, W - SAFE - ICONS + 60, "bottom", upper=True)
    lines = [Words(p["fact"], font, 78, acc, W - SAFE - ICONS, p.get("text", "bottom")) for p in cfg["panels"]]

    out = os.path.join(root, cfg["slug"] + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if cfg.get("music"):
        cmd += ["-i", os.path.join(root, cfg["music"]), "-map", "0:v", "-map", "1:a", "-c:a", "copy", "-shortest"]
    cmd += ["-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    def emit(base, words, k, t, flash=0):
        fr = base.convert("RGBA"); fr.alpha_composite(tex); draw_particles(fr, ps, t, acc)
        if k:
            fr.alpha_composite(words[k])
        if flash:
            fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, flash)))
        ff.stdin.write(fr.convert("RGB").tobytes())

    t = 0
    hl = {k: hook.layer(k, mark_last=False) for k in range(1, hook.n + 1)}
    he = hook.phrases(); hs = [(0, he[0])] if len(he) == 1 else [(0, he[-2]), (14, he[-1])]
    for f in range(HOOK_F):
        k = shown(hs, f)
        emit(shot(bgbig, f, HOOK_F, "wide"), hl, k, t); t += 1
    half = FACT_F // 2
    for i, (big, tight, ln) in enumerate(zip(plates, punch, lines)):
        sched = schedule(ln.phrases(), FACT_F)
        layers = {e: ln.layer(e) for _, e in sched}
        for f in range(FACT_F):
            k = shown(sched, f)
            if f < half:
                base = shot(big, f, half, "wide")
            else:
                base = shot(tight, f - half, FACT_F - half, "wide") if tight else shot(big, f - half, FACT_F - half, "punch")
            emit(base, layers, k, t, flash=90 if f == 0 else (40 if f == 1 else 0)); t += 1
    ff.stdin.close(); ff.wait()
    if ff.returncode:
        sys.exit("ffmpeg failed")

    sd = os.path.join(root, "slides"); os.makedirs(sd, exist_ok=True)
    def still(base, words, name):
        fr = base.convert("RGBA"); fr.alpha_composite(tex); draw_particles(fr, ps, 0, acc); fr.alpha_composite(words)
        fr.convert("RGB").save(os.path.join(sd, name), quality=93)
    still(shot(bgbig, 0, 1, "wide"), hook.layer(hook.n, mark_last=False), "slide0-cover.jpg")
    for i, (big, ln) in enumerate(zip(plates, lines), 1):
        still(shot(big, 0, 1, "wide"), ln.layer(ln.n), f"slide{i}.jpg")
    json.dump({"style": "fullbleed", "report": report}, open(os.path.join(root, "geometry.json"), "w"), indent=1)
    print(json.dumps(report, indent=1)); print(out); print(strip(root))


if __name__ == "__main__":
    build(sys.argv[1])
