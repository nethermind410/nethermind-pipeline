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
  "focus": [x, y]            REQUIRED: the face of the character the line names. The 9:16 cut and the punch-in centre on it.
  Words are placed by the picture, not the config: each line goes in the top or lower band, whichever is emptiest on
  every frame it sits over (pick_band), so text never covers the character (Courtney, 6 Dec).
  Every picture passes source_gate first: no picture twice (same file or a re-crop), short side 1080+, no picture
  saved on a flat border. Every plate gets the two-tone halftone print (halftone).
  "file2", "box2", "fb2", "focus2": a second picture for shot two (the thing the punchline names). Default: punch in.
"music" must be at least 17.6 s long. Writes <slug>.mp4 (17.6 s), slides/ (cover + five) and check.jpg, like build.py.
"""
import json, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageStat
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import Face, ACCENTS, fact_gate, strip

W, H, FPS = 1080, 1920, 30
HOOK_F = 48                       # 1.6 s hook: the headline over the background
FACT_F = 96                       # 3.2 s a line: two shots of 1.6 s (wide, then punch in on the face / the punchline)
PUNCH = 0.58                      # the punchline phrase lands 58% into the line (just after the cut to shot two)
SAFE, ICONS = 120, 230            # words stay 120 px from the sides and clear of the right-hand icon column
TOP_Y, BOT_Y = 300, 1470          # text top (top placement) / text bottom (bottom placement): inside the 4:5 crop
MAX_UP = 1.8                      # a picture is never shown more than 1.8x its real size (a 1080p frame cut to 9:16 is 1.78x)
MIN_SIDE = 1080                   # Courtney, 6 Dec: "the images picked need to be better quality". Short side under 1080: refused
BAND_H = 560                      # height of the block the words can take in a band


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
    cut = img.crop((l, t, l + w, t + h)); cut.face_y = (cy - t) / h * H   # where the face lands in the frame
    return cut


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


def _dhash(img, n=16):
    g = img.convert("L").resize((n + 1, n), Image.LANCZOS); px = list(g.getdata())
    return [px[r * (n + 1) + c] > px[r * (n + 1) + c + 1] for r in range(n) for c in range(n)]


def _padded(img):
    """True when the picture was saved sitting on a flat border (white, black or any one colour): a boxed or
    letterboxed picture, which is never full-bleed (Courtney, 6 Dec: "no clipping them down")."""
    g = img.convert("L"); w, h = g.size
    def flat(box):
        st = ImageStat.Stat(g.crop(box)); return st.stddev[0] < 4
    bw, bh = max(2, w // 25), max(2, h // 25)
    sides = [flat((0, 0, w, bh)), flat((0, h - bh, w, h)), flat((0, 0, bw, h)), flat((w - bw, 0, w, h))]
    return (sides[0] and sides[1]) or (sides[2] and sides[3])


def source_gate(cfg, src):
    """Every picture in a set is its own picture, big and unpadded. Courtney, 6 Dec: "I said no reusing images, no
    clipping them down ... source better images". Refuses the build with the list of what to replace."""
    used = [("background", cfg["background"]["file"])]
    for i, p in enumerate(cfg["panels"], 1):
        used.append((f"panel {i}", p["file"]))
        if p.get("file2"):
            used.append((f"panel {i} shot two", p["file2"]))
    bad, seen = [], {}
    for who, f in used:
        if f in seen:
            bad.append(f"{who}: {f} is already used by {seen[f]} (no picture twice)"); continue
        seen[f] = who
        img = Image.open(os.path.join(src, f)).convert("RGB")
        if min(img.size) < MIN_SIDE:
            bad.append(f"{who}: {f} is {img.size[0]}x{img.size[1]}; short side must be {MIN_SIDE}+ (find the full-size official picture)")
        if _padded(img):
            bad.append(f"{who}: {f} sits on a flat border (boxed or letterboxed); use the picture itself, full size")
    hashes = [(who, f, _dhash(Image.open(os.path.join(src, f)))) for f, who in seen.items()]
    for a in range(len(hashes)):
        for b in range(a + 1, len(hashes)):
            d = sum(x != y for x, y in zip(hashes[a][2], hashes[b][2]))
            if d < 40:
                bad.append(f"{hashes[b][0]}: {hashes[b][1]} is the same picture as {hashes[a][0]} ({hashes[a][1]}), "
                           f"re-cropped or resaved (no picture twice)")
    if bad:
        sys.exit("SOURCE GATE FAILED:\n- " + "\n- ".join(bad))


def detail(frame, y0, y1):
    """How much of the picture lives in rows y0..y1 (edges and contrast): faces and characters score high, sky,
    walls and flat colour score low."""
    band = frame.crop((SAFE, max(0, y0), W - SAFE, min(H, y1))).convert("L")
    e = ImageStat.Stat(band.filter(ImageFilter.FIND_EDGES)).mean[0]
    return e + ImageStat.Stat(band).stddev[0] * 0.25


def pick_band(frames, rows, face_y=None):
    """Courtney, 6 Dec: "if the subtitles cover the image ... move the subtitles up or down ... We can't be blocking
    the images." Slides the block of words down the frame from TOP_Y to BOT_Y and takes the spot whose busiest strip
    is emptiest on every frame the line sits over, so the words land on sky, wall or shadow, never on the character.
    Returns the y of the first row."""
    h = max(rows, 1); best, by = None, TOP_Y
    for y in range(TOP_Y, BOT_Y - h + 1, 40):
        if face_y is not None and y - 260 < face_y < y + h + 260:
            continue                                     # never on the face, whatever the picture around it looks like
        worst = 0
        for f in frames:
            for x in range(SAFE, W - SAFE - ICONS, 120):     # strips across the line: a face in one strip counts
                band = f.crop((x, y, x + 120, y + h)).convert("L")
                e = ImageStat.Stat(band.filter(ImageFilter.FIND_EDGES)).mean[0] + ImageStat.Stat(band).stddev[0] * 0.25
                worst = max(worst, e)
        if best is None or worst < best:
            best, by = worst, y
    if best is None:                                     # the face fills the frame: words go to the end furthest from it
        by = TOP_Y if face_y > H / 2 else BOT_Y - h
    return by


def halftone(img, acc):
    """Two-tone comic print on the picture itself (Standard 4; Courtney, 6 Dec: "the two-tone with the dots"):
    the shadows become ink dots sized by how dark they are, the highlights take a light wash of the set's colour.
    Done once per plate, so the dots move with the picture."""
    step = 15
    g = img.convert("L"); w, h = g.size
    small = g.resize((max(1, w // step), max(1, h // step)), Image.BILINEAR)
    dots = Image.new("L", (w, h), 255); d = ImageDraw.Draw(dots)
    sp = small.load()
    for yy in range(small.size[1]):
        for xx in range(small.size[0]):
            v = sp[xx, yy]
            if v < 150:
                r = (150 - v) / 150 * step * 0.55
                cx, cy = xx * step + step / 2 + (step / 2 if yy % 2 else 0), yy * step + step / 2
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=0)
    ink = Image.composite(Image.new("RGB", (w, h), (12, 8, 16)), img, dots.point(lambda v: 255 - v))
    out = Image.blend(img, ink, 0.6)
    tint = Image.new("RGB", (w, h), acc)
    hi = g.point(lambda v: max(0, v - 170) * 2)       # only the brightest areas take the colour
    return Image.composite(Image.blend(out, tint, 0.18), out, hi)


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
        if isinstance(where, int):
            top = where
        else:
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
    source_gate(cfg, src)
    for i, p in enumerate(cfg["panels"], 1):            # the cut is centred on the named character, never on a guess
        if not p.get("focus"):
            sys.exit(f"panel {i} ({p['file']}) has no \"focus\": give the x, y of {p['fact'].split()[0]}'s face in the picture "
                     "(a centre cut showed the wrong character on the Haki Short)")
        if p.get("file2") and not p.get("focus2"):
            sys.exit(f"panel {i} shot two has no \"focus2\"")
    report, plates, punch, faces = [], [], [], []
    for i, p in enumerate(cfg["panels"], 1):
        big, up, focus, cut = plate(os.path.join(src, p["file"]), p); faces.append(cut.face_y)
        report.append({"panel": i, "file": p["file"], "cut": list(cut.size), "shown_at": round(up, 2)})
        if up > MAX_UP:
            sys.exit(f"panel {i} ({p['file']}) would be shown {up:.2f}x its size (limit {MAX_UP}x): find a bigger real picture")
        plates.append(halftone(big, acc))
        # the punch-in shot: a tighter 9:16 cut around the focus (the face), from the same source
        if p.get("file2"):                           # shot two is the thing the punchline names
            q = {"box": p.get("box2"), "fb": p.get("fb2"), "focus": p.get("focus2")}
            b2, up2, _, _ = plate(os.path.join(src, p["file2"]), q)
            if up2 > MAX_UP:
                sys.exit(f"panel {i} file2 ({p['file2']}) would be shown {up2:.2f}x (limit {MAX_UP}x)")
            punch.append(halftone(b2, acc)); report[-1]["file2_at"] = round(up2, 2); continue
        img = Image.open(os.path.join(src, p["file"])).convert("RGB")
        fb = p.get("fb") or [0, 0, *img.size]
        tight = [max(fb[0], focus[0] - cut.size[0] * 0.42), max(fb[1], focus[1] - cut.size[1] * 0.42),
                 min(fb[2], focus[0] + cut.size[0] * 0.42), min(fb[3], focus[1] + cut.size[1] * 0.42)]
        tc = cover(img, [round(v) for v in tight], focus)
        tup = H / tc.size[1]
        if tup > MAX_UP * 1.25:                      # too small to punch in sharply: reuse the wide plate, framed tighter
            punch.append(None)
        else:
            punch.append(halftone(tc.resize((round(W * 1.15), round(H * 1.15)), Image.LANCZOS), acc))
        report[-1]["punch_at"] = round(tup, 2)
    b = cfg["background"]
    bgbig, bgup, _, _ = plate(os.path.join(src, b["file"]), {"box": b["box"], "fb": b["box"]})
    bgbig = halftone(bgbig, acc)
    report.append({"background": b["file"], "shown_at": round(bgup, 2)})
    if bgup > MAX_UP:
        sys.exit(f"background would be shown {bgup:.2f}x (limit {MAX_UP}x): find a bigger real picture")

    tex, ps = texture(cfg["slug"]), particles(cfg["slug"])
    def placed(text, size, maxw, frames, upper=False, face_y=None):
        """Lay the words out, then put them in whichever band leaves the picture clear, judged on every frame the
        line sits over (the wide shot and the punch-in). Never dead centre, never over the character."""
        probe = Words(text, font, size, acc, maxw, "bottom", upper=upper)
        where = pick_band(frames, probe.lh * len(probe.lines), face_y)
        return Words(text, font, size, acc, maxw, where, upper=upper), where
    hook, hw = placed(cfg["headline"], 132, W - SAFE - ICONS + 60, [shot(bgbig, 0, 1, "wide")], upper=True)
    report.append({"hook_text": hw})
    lines = []
    for i, (p, big, tight, fy) in enumerate(zip(cfg["panels"], plates, punch, faces), 1):
        fr = [shot(big, 0, 1, "wide"), shot(tight, 0, 1, "wide") if tight else shot(big, 0, 1, "punch")]
        ln, where = placed(p["fact"], 78, W - SAFE - ICONS, fr, face_y=fy)
        lines.append(ln); report[i - 1]["text"] = where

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
