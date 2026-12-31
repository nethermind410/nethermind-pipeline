#!/usr/bin/env python3
"""Build one template Short from a config file. Muse's Nika recipe (parts/prep.py + parts/RUN.md) made reusable.

    python3 shorts-template/build.py <config.json> [--prep-only]

The config names the headline, the background, five panels and where the source pictures are. Everything the build
makes goes in the config's own folder: panels/, work/, and <slug>.mp4. See parts/RUN.md for the recipe and gates.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ANTON = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CW, PNW, PNH = 840, 792, 496      # card and panel window. The card sits 120 px in from each side: tall phones crop about 100 px off each side of a 9:16 Short (his screenshot, 3 Dec: text "cut off screen")
PW, PH = 2 * PNW, 2 * PNH         # panels are prepared at 2x the window
FPS, SEG = 30, 84              # 84 frames a panel = 2.8 s; five panels = 14.000 s
MOVES = ["in", "out", "right", "in", "left"]
# Each franchise gets its own card colour so sets stop looking the same (his words 4 Dec: "I don't want things to stay
# static and the same"). A config "accent" overrides it.
ACCENTS = {"Rye.ttf": "#e0a41b", "NinjaNaruto.ttf": "#ff7a1a", "SaiyanSans.ttf": "#2f8cff", "GrenzeGotisch-ExtraBold.ttf": "#8fd3ff", "ShipporiMinchoB1.ttf": "#d2283c", "PermanentMarker.ttf": "#6a5cff"}
HOOK = 27                         # frames the hook card shows at the start and again at the end (0.9 s): payoff in
                                  # frame 1, and the last frame matches the first so the Short loops (M11 lever 4)


def moves(slug):
    """A different camera order for every set, fixed for a given slug so rebuilds match."""
    k = sum(map(ord, slug)) % 5
    return MOVES[k:] + MOVES[:k]


def fit_panel(img, box=None):
    if box:
        img = img.crop(tuple(box))
    tw, th = img.size
    if tw / th > 1.6:
        nw = int(th * 1.6); x = (tw - nw) // 2; img = img.crop((x, 0, x + nw, th))
    else:
        nh = int(tw / 1.6); y = (th - nh) // 2; img = img.crop((0, y, tw, y + nh))
    return img, img.resize((PW, PH), Image.LANCZOS)


def grade(img):
    g = ImageOps.autocontrast(ImageOps.grayscale(img), cutoff=1)
    return ImageOps.colorize(g, black="#150722", mid="#8a2432", white="#f4e8d8")


def cel(img):
    """Make a real photo sit beside anime frames: smoothed flat colour and soft inked edges, like a painted anime
    background. It is a filter on the real photo; nothing is generated. Needs opencv-python-headless."""
    import cv2, numpy as np
    bgr = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)
    h, w = bgr.shape[:2]
    small = cv2.resize(bgr, (w // 2, h // 2), interpolation=cv2.INTER_AREA)
    for _ in range(7):
        small = cv2.bilateralFilter(small, 9, 60, 9)
    col = cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC)
    lab = cv2.cvtColor(col, cv2.COLOR_BGR2LAB).astype(np.float32)
    lab[..., 0] = np.round(lab[..., 0] / 22) * 22
    col = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    hsv = cv2.cvtColor(col, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.35, 0, 255)
    col = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    grey = cv2.medianBlur(cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY), 7)
    edge = cv2.adaptiveThreshold(grey, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 7)
    edge = cv2.GaussianBlur(cv2.morphologyEx(edge, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)), (3, 3), 0)
    out = (col.astype(np.float32) * (0.25 + 0.75 * edge[..., None] / 255)).astype(np.uint8)
    return Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))


class Face:
    """A franchise display font at one size (config "font": a file in fonts/). Characters the font lacks are set in Anton."""
    def __init__(self, name, size):
        self.f = ImageFont.truetype(os.path.join(HERE, "fonts", name) if name else ANTON, size)
        self.fb = ImageFont.truetype(ANTON, size); self.has = {}

    def runs(self, text):
        out = []
        for ch in text:
            if ch not in self.has:
                self.has[ch] = ch == " " or self.f.getmask(ch).getbbox() is not None
            f = self.f if self.has[ch] else self.fb
            if out and out[-1][0] is f:
                out[-1][1] += ch
            else:
                out.append([f, ch])
        return out

    def length(self, text):
        return sum(f.getlength(t) for f, t in self.runs(text))

    def draw(self, d, xy, text, anchor="la", **kw):
        runs = self.runs(text)
        if len(runs) == 1:
            return d.text(xy, text, font=runs[0][0], anchor=anchor, **kw)
        asc, desc = self.f.getmetrics(); x, y = xy
        x -= {"l": 0, "m": 0.5, "r": 1}[anchor[0]] * self.length(text)
        y += {"a": asc, "m": (asc - desc) / 2, "s": 0}[anchor[1]]
        for f, t in runs:
            d.text((x, y), t, font=f, anchor="ls", **kw); x += f.getlength(t)


def wrap(draw, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if (font.length(t) if isinstance(font, Face) else draw.textlength(t, font=font)) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    return lines + ([cur] if cur else [])


def prep(cfg, root):
    src = os.path.join(root, cfg.get("sources", "sources"))
    work, panels = os.path.join(root, "work"), os.path.join(root, "panels")
    os.makedirs(work, exist_ok=True); os.makedirs(panels, exist_ok=True)
    report = []
    for i, p in enumerate(cfg["panels"], 1):
        raw = Image.open(os.path.join(src, p["file"])).convert("RGB")
        crop, out = fit_panel(raw, p.get("box"))
        up = PNW / crop.size[0]                      # enlargement at the size it is shown
        if p.get("style") == "cel":
            out = cel(out)
        elif p.get("grade", True):
            out = grade(out)
        out.save(os.path.join(panels, f"panel{i}.png"))
        report.append({"panel": i, "file": p["file"], "crop": list(crop.size), "shown_at": round(up, 2)})
        if up > 1.5:
            raise SystemExit(f"panel {i} would be enlarged {up:.2f}x (limit 1.5x): pick a bigger crop or source")
    b = cfg["background"]
    # Keep the picture's true shape: trim the box to 9:16 around its centre, never stretch it (a 900x918 box was
    # being squashed into the frame, 4 Dec).
    x0, y0, x1, y1 = b["box"]
    if (x1 - x0) * 16 > (y1 - y0) * 9:
        w = round((y1 - y0) * 9 / 16); cx = (x0 + x1) / 2; x0 = round(cx - w / 2); x1 = x0 + w
    else:
        h = round((x1 - x0) * 16 / 9); cy = (y0 + y1) / 2; y0 = round(cy - h / 2); y1 = y0 + h
    bg = Image.open(os.path.join(src, b["file"])).convert("RGB").crop((x0, y0, x1, y1))
    bgup = 1080 / bg.size[0]
    bg = bg.resize((1080, 1920), Image.LANCZOS)
    # The background must be a picture you can name at a glance, sitting behind the card. Boosting colour and
    # sharpening a blown-up strip made it loud mush (his words 4 Dec: "The background picture is atrocious"), and
    # blurring it hid it ("I can't even see what the image is"). So: no blur, no boost, a light dim so the card
    # leads, and the crop is chosen so the character's face sits in the open space above or below the card.
    bg = ImageEnhance.Brightness(bg).enhance(0.8)

    CX = (1080 - CW) // 2; PAD = 24
    ACC = cfg.get("accent") or ACCENTS.get(cfg.get("font"), "#8a2be2")
    a56, a66 = ImageFont.truetype(ANTON, 56), Face(cfg.get("font"), 66)   # a66: the fact line, in the franchise font
    d30 = ImageFont.truetype(DEJAVU, 30)
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    slides = cfg.get("slides", False)          # slides: one fact a panel under a small constant kicker
    LH, HEADER = 80, 108
    if slides:
        a40 = Face(cfg.get("font"), 40)
        facts = [wrap(tmp, p["fact"], a66, CW - 68) for p in cfg["panels"]]
        nlines = max(len(f) for f in facts); KICK = 58
        lines = facts[0]
    else:
        lines = wrap(tmp, cfg["headline"], a66, CW - 68); nlines = len(lines); KICK = 0
    card_h = PAD + HEADER + 14 + KICK + LH * nlines + 22 + PNH + PAD
    banner = cfg.get("banner")                 # a series name shown big above the card, on every slide and frame
    CY = (1920 - card_h) // 2 + (80 if banner else 0)
    px, py = CX + PAD, CY + PAD + HEADER + 14 + KICK + LH * nlines + 22

    back = bg.copy(); d = ImageDraw.Draw(back)
    d.rounded_rectangle([CX, CY, CX + CW, CY + card_h], radius=28, fill="#0c1424")
    d.rounded_rectangle([px, py, px + PNW, py + PNH], radius=10, fill="black")
    if banner:                                 # sits at y 300 to CY, so it survives the 4:5 crop (285 to 1635)
        shade = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); sd = ImageDraw.Draw(shade)
        for y in range(240, CY):
            sd.line([(0, y), (1080, y)], fill=(8, 6, 20, int(170 * min(1, (y - 240) / 70))))
        back = Image.alpha_composite(back.convert("RGBA"), shade).convert("RGB"); d = ImageDraw.Draw(back)
        size = 150
        while d.textlength(banner["main"], font=ImageFont.truetype(ANTON, size)) > 960:
            size -= 4
        big, small = ImageFont.truetype(ANTON, size), ImageFont.truetype(ANTON, 46)
        base = CY - 26
        d.text((540, base), banner["main"], font=big, fill="white", anchor="ms", stroke_width=8, stroke_fill=ACC)
        if banner.get("top"):
            d.text((540, base - size - 4), banner["top"], font=small, fill="#d9c2ff", anchor="ms", stroke_width=4, stroke_fill="#0c1424")
    back.save(os.path.join(work, "card-back.png"))

    # The hook card: the headline huge over the picture, inside the safe margins, low so the face above stays clear.
    # Shown for the first and last 0.9 s of the video and as the cover slide of the swipe post.
    hook = bg.copy().convert("RGBA"); shade = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); sd = ImageDraw.Draw(shade)
    for y in range(900, 1920):
        sd.line([(0, y), (1080, y)], fill=(5, 5, 12, int(215 * min(1, (y - 900) / 260))))
    hook = Image.alpha_composite(hook, shade); hd = ImageDraw.Draw(hook)
    size = 150
    while True:
        hf = Face(cfg.get("font"), size); hl = wrap(hd, cfg["headline"], hf, 840)
        if len(hl) <= 3 and max(hf.length(x) for x in hl) <= 840:
            break
        size -= 6
    y = 1500 - len(hl) * size * 1.05
    for ln in hl:
        hf.draw(hd, (540, y), ln, anchor="ma", fill="white", stroke_width=max(4, size // 18), stroke_fill=ACC); y += size * 1.05
    hook.convert("RGB").save(os.path.join(work, "hook.png"))

    def front_layer(text_lines, kicker=None):
        front = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(front)
        # card-coloured corners over the panel window, so the moving panel keeps the window's rounded corners
        corner = Image.new("L", (PNW, PNH), 255); ImageDraw.Draw(corner).rounded_rectangle([0, 0, PNW - 1, PNH - 1], radius=10, fill=0)
        front.paste(Image.new("RGBA", (PNW, PNH), (12, 20, 36, 255)), (px, py), corner)
        d.rounded_rectangle([CX, CY, CX + CW, CY + card_h], radius=28, outline=ACC, width=6)
        ax, ay = CX + PAD + 4, CY + PAD + 6
        d.rounded_rectangle([ax, ay, ax + 64, ay + 64], radius=32, fill=ACC)
        d.text((ax + 32, ay + 32), "N", font=a56, fill="white", anchor="mm")
        d.text((ax + 82, ay - 4), "nnethermind", font=a56, fill="white")
        d.text((ax + 84, ay + 62), "@nnethermind", font=d30, fill="#9fb4d8")
        hy = CY + PAD + HEADER + 14
        if kicker:
            a40.draw(d, (CX + 34, hy), kicker[0], fill=ACC)
            a40.draw(d, (CX + CW - 34, hy), kicker[1], anchor="ra", fill="#9fb4d8")
            hy += KICK
        for ln in text_lines:
            a66.draw(d, (CX + 34, hy), ln, fill="white"); hy += LH
        return front

    if slides:
        n = len(cfg["panels"])
        for i, f in enumerate(facts, 1):
            front_layer(f, (cfg["headline"], f"{i}/{n}")).save(os.path.join(work, f"card-front{i}.png"))
        front_layer(facts[0], (cfg["headline"], f"1/{n}")).save(os.path.join(work, "card-front.png"))
    else:
        front_layer(lines).save(os.path.join(work, "card-front.png"))
    geom = {"card": [CX, CY, CX + CW, CY + card_h], "panel": [px, py, PNW, PNH], "headline_lines": lines, "slides": bool(slides),
            "panels": report, "background_enlarged": round(bgup, 2)}
    json.dump(geom, open(os.path.join(work, "geometry.json"), "w"), indent=1)
    return geom


def move(kind):
    last = SEG - 1
    if kind == "in":
        z = f"1+0.15*on/{last}"; x = "iw/2-(iw/zoom/2)"; y = "ih/2-(ih/zoom/2)"
    elif kind == "out":
        z = f"1.15-0.15*on/{last}"; x = "iw/2-(iw/zoom/2)"; y = "ih/2-(ih/zoom/2)"
    else:
        z = "1.12"; y = "ih/2-(ih/zoom/2)"
        t = f"on/{last}" if kind == "right" else f"(1-on/{last})"
        x = f"(iw-iw/zoom)*{t}"
    return f"zoompan=z='{z}':x='{x}':y='{y}':d={SEG}:s={PNW}x{PNH}:fps={FPS}"


def render(cfg, root, geom):
    work, panels = os.path.join(root, "work"), os.path.join(root, "panels")
    out = os.path.join(root, cfg["slug"] + ".mp4")
    px, py = geom["panel"][0], geom["panel"][1]
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for i in range(1, 6):
        cmd += ["-i", os.path.join(panels, f"panel{i}.png")]           # single frames, never looped
    slides = geom.get("slides")
    fronts = [f"card-front{i}.png" for i in range(1, 6)] if slides else ["card-front.png"]
    cmd += ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(work, "card-back.png")]
    for f in fronts:
        cmd += ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(work, f)]
    cmd += ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(work, "hook.png")]
    hk = 6 + len(fronts)
    music = cfg.get("music")
    if music:
        cmd += ["-i", os.path.join(root, music)]
    fc = []
    for i in range(5):
        glitch = ",rgbashift=rh=10:bh=-10:enable='lt(n,3)'" if i else ""  # 0.1 s after each of the 4 cuts
        fc.append(f"[{i}:v]{move(moves(cfg['slug'])[i])},setsar=1{glitch}[s{i}]")
    fc.append("".join(f"[s{i}]" for i in range(5)) + "concat=n=5:v=1:a=0[pan]")
    fc.append(f"[5:v][pan]overlay={px}:{py}:shortest=1[b]")
    seg = SEG / FPS
    if slides:                                                            # each fact shows only while its panel does
        prev = "b"
        for i in range(5):
            nxt = "v0" if i == 4 else f"f{i}"
            fc.append(f"[{prev}][{6 + i}:v]overlay=0:0:shortest=1:enable='between(t,{i * seg:.3f},{(i + 1) * seg - 0.001:.3f})'[{nxt}]")
            prev = nxt
        last = "v0"
    else:
        fc.append("[b][6:v]overlay=0:0:shortest=1[v0]"); last = "v0"
    end = 5 * SEG / FPS
    fc.append(f"[{last}][{hk}:v]overlay=0:0:shortest=1:enable='lt(t,{HOOK / FPS:.3f})+gte(t,{end - HOOK / FPS:.3f})',format=yuv420p[v]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[v]"]
    if music:
        cmd += ["-map", f"{hk + 1}:a", "-c:a", "copy"]            # stream copy, never re-encode
    cmd += ["-frames:v", str(5 * SEG), "-r", str(FPS), "-c:v", "libx264", "-crf", "15", "-preset", "medium",
            "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    return out


def stills(cfg, root, geom):
    """One still a slide (1080x1920), for the swipe versions: YouTube image post, TikTok, Instagram."""
    work, panels, out = os.path.join(root, "work"), os.path.join(root, "panels"), os.path.join(root, "slides")
    os.makedirs(out, exist_ok=True)
    px, py, pw, ph = geom["panel"]
    for i in range(1, 6):
        im = Image.open(os.path.join(work, "card-back.png")).convert("RGBA")
        im.paste(Image.open(os.path.join(panels, f"panel{i}.png")).convert("RGBA").resize((pw, ph), Image.LANCZOS), (px, py))
        im.alpha_composite(Image.open(os.path.join(work, f"card-front{i}.png" if geom.get("slides") else "card-front.png")))
        im.convert("RGB").save(os.path.join(out, f"slide{i}.jpg"), quality=93)
    Image.open(os.path.join(work, "hook.png")).convert("RGB").save(os.path.join(out, "slide0-cover.jpg"), quality=93)
    return out


def strip(root):
    """check.jpg: all five slides side by side at phone size. Claude opens it and judges it before anything is handed
    over (his words 4 Dec: "Dont give me shit and try to pass it on as good"). The SHEET's "Looked at" line records it."""
    names = ["slide0-cover.jpg"] + [f"slide{i}.jpg" for i in range(1, 6)]
    ims = [Image.open(os.path.join(root, "slides", n)).resize((432, 768)) for n in names]
    out = Image.new("RGB", (432 * len(ims), 768))
    for k, im in enumerate(ims):
        out.paste(im, (432 * k, 0))
    path = os.path.join(root, "check.jpg"); out.save(path, quality=88)
    return path


def fact_gate(cfg):
    """Courtney, 4 Dec: "make sure you're being thorough and correct." No line is built unless it carries the page
    it came from ("source", an opened URL) and the words on that page that prove it ("quote")."""
    bad = [i for i, p in enumerate(cfg["panels"], 1)
           if not str(p.get("source", "")).startswith("http") or len(str(p.get("quote", "")).strip()) < 15]
    if bad:
        sys.exit(f"FACT GATE: line(s) {bad} have no opened source URL and quote. Check the fact, then add both.")


if __name__ == "__main__":
    cfgp = os.path.abspath(sys.argv[1]); root = os.path.dirname(cfgp); cfg = json.load(open(cfgp))
    fact_gate(cfg)
    g = prep(cfg, root); print(json.dumps(g, indent=1))
    if "--prep-only" not in sys.argv:
        print(render(cfg, root, g))
        if g.get("slides"):
            print(stills(cfg, root, g))
            print(strip(root))
