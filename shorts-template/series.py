#!/usr/bin/env python3
"""Build one part of a numbered series (Shadow Rising) as five slides and a 14 s Short.

    python3 shorts-template/series.py <config.json>

Not the card template. The picture is the page: the series' official logo at the top, the part and the character's
name, the fact's own anime frame across the full width, the fact under it. The backdrop is that same frame, blurred
and darkened, so nothing on screen is a stray crop. Everything that matters sits between y 150 and y 1500, which is
also the 4:5 Instagram copy.

Config: font (optional, a file in fonts/: the franchise display font), slug, logo (file in sources/), part ("PART 4"), name ("SAKURA"), music, panels [{file, fact, box?}].
Writes slides/, slides-4x5/ and <slug>.mp4 in the config's folder.
"""
import json, os, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont
from build import DEJAVU, FPS, SEG, MOVES, Face, wrap

W, H = 1080, 1920
TOP = 240                             # the 4:5 window is TOP to TOP + 1350
BOT = TOP + 1350
FW, FH = 1080, 608                    # the frame: full width, 16:9; its y is set under the logo
RED = "#e0162b"
SAFE = 120                            # nothing with words nearer a side than this: tall phones crop about 100 px off each side
ICONS = 230                           # the fact text also stays clear of the like/comment/share column on the right


def key_logo(path, width):
    """Official logo on white -> the same logo on transparent, with a white edge so the dark reds read on a dark page."""
    im = Image.open(path).convert("RGB")
    r, g, b = im.split()
    alpha = ImageChops.invert(ImageChops.darker(ImageChops.darker(r, g), b))     # white -> 0, any ink -> up to 255
    alpha = alpha.point(lambda v: 0 if v < 24 else min(255, int((v - 24) * 1.6)))
    logo = im.copy(); logo.putalpha(alpha)
    logo = logo.crop(alpha.getbbox())
    h = round(logo.size[1] * width / logo.size[0])
    logo = logo.resize((width, h), Image.LANCZOS)
    a = logo.split()[3]
    pad = 26
    plate = Image.new("RGBA", (width + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    edge = Image.new("L", plate.size, 0); edge.paste(a, (pad, pad))
    edge = edge.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(3)).point(lambda v: 0 if v < 90 else min(255, (v - 90) * 6))
    glow = edge.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.55))
    plate.paste(Image.new("RGBA", plate.size, (0, 0, 0, 255)), (0, 6), glow)        # soft shadow
    plate.paste(Image.new("RGBA", plate.size, (255, 255, 255, 255)), (0, 0), edge)  # white edge
    solid = Image.new("RGBA", logo.size, (0, 0, 0, 0)); solid.paste(logo, (0, 0), a)
    plate.alpha_composite(solid, (pad, pad))
    return plate


def crop169(img, box=None):
    if box:
        img = img.crop(tuple(box))
    w, h = img.size
    if w / h > 16 / 9:
        nw = int(h * 16 / 9); x = (w - nw) // 2; img = img.crop((x, 0, x + nw, h))
    else:
        nh = int(w * 9 / 16); y = (h - nh) // 2; img = img.crop((0, y, w, y + nh))
    return img


def backdrop(frame):
    """The fact's own frame, covering the page, blurred and pulled down to near black with a red cast."""
    s = max(W / frame.size[0], H / frame.size[1])
    big = frame.resize((round(frame.size[0] * s), round(frame.size[1] * s)), Image.BILINEAR)
    x, y = (big.size[0] - W) // 2, (big.size[1] - H) // 2
    big = big.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(38))
    big = ImageEnhance.Brightness(ImageEnhance.Color(big).enhance(0.35)).enhance(0.20)
    big = ImageChops.screen(big, Image.new("RGB", (W, H), "#2a0309"))
    vig = Image.new("L", (W, H), 0); d = ImageDraw.Draw(vig)
    for i in range(0, 420, 6):                                  # darker toward top and bottom edges
        d.rectangle([0, i, W, i + 6], fill=int(150 * (1 - i / 420)))
        d.rectangle([0, H - i - 6, W, H - i], fill=int(190 * (1 - i / 420)))
    return Image.composite(Image.new("RGB", (W, H), "#060308"), big, vig)


def fit_text(draw, text, maxw, maxh, font=None):
    for size in range(84, 42, -2):
        f = Face(font, size); lh = int(size * 1.17)
        lines = wrap(draw, text, f, maxw)
        if len(lines) * lh <= maxh and len(lines) <= 5:
            return f, lh, lines
    raise SystemExit("fact is too long for the slide: " + text)


def page(cfg, logo, frame, fact, i, n, FY):
    """One full page as RGBA, with a clear hole where the frame goes (the video puts the moving frame under it)."""
    bg = backdrop(frame).convert("RGBA"); d = ImageDraw.Draw(bg)
    bg.alpha_composite(logo, ((W - logo.size[0]) // 2, TOP))
    d.rectangle([0, FY - 8, W, FY - 1], fill=RED); d.rectangle([0, FY + FH, W, FY + FH + 7], fill=RED)
    hole = Image.new("L", (W, H), 255); ImageDraw.Draw(hole).rectangle([0, FY, W, FY + FH - 1], fill=0)
    bg.putalpha(hole); d = ImageDraw.Draw(bg)
    part_f, name_f = Face(cfg.get("font"), 46), Face(cfg.get("font"), 64)       # tab on the frame's top edge
    pw = int(part_f.length(cfg["part"])) + 48; nw = int(name_f.length(cfg["name"])) + 56
    d.rectangle([SAFE, FY - 8, SAFE + pw, FY + 84], fill=RED)
    part_f.draw(d, (SAFE + pw / 2, FY + 38), cfg["part"], anchor="mm", fill="white")
    d.rectangle([SAFE + pw, FY - 8, SAFE + pw + nw, FY + 84], fill="#0a0508")
    name_f.draw(d, (SAFE + pw + nw / 2, FY + 38), cfg["name"], anchor="mm", fill="white")
    ty = FY + FH + 34
    f, lh, lines = fit_text(d, fact, W - SAFE - ICONS, BOT - 46 - ty, cfg.get("font"))
    for ln in lines:
        f.draw(d, (SAFE, ty), ln, fill="white", stroke_width=3, stroke_fill="#060308"); ty += lh
    dy = BOT - 22                                             # progress: five bars, this one lit
    bw, gap = 150, 16; x0 = (W - (n * bw + (n - 1) * gap)) // 2
    for k in range(n):
        d.rounded_rectangle([x0 + k * (bw + gap), dy, x0 + k * (bw + gap) + bw, dy + 8], radius=4,
                            fill=RED if k == i else (255, 255, 255, 70))
    d.text((W // 2, BOT + 38), "@nnethermind", font=ImageFont.truetype(DEJAVU, 30), fill=(255, 255, 255, 190), anchor="mm")
    return bg


def move(kind):
    last = SEG - 1
    if kind == "in":
        z = f"1+0.12*on/{last}"; x = "iw/2-(iw/zoom/2)"
    elif kind == "out":
        z = f"1.12-0.12*on/{last}"; x = "iw/2-(iw/zoom/2)"
    else:
        z = "1.10"; t = f"on/{last}" if kind == "right" else f"(1-on/{last})"; x = f"(iw-iw/zoom)*{t}"
    return f"zoompan=z='{z}':x='{x}':y='ih/2-(ih/zoom/2)':d={SEG}:s={FW}x{FH}:fps={FPS}"


def main(cfgp):
    root = os.path.dirname(cfgp); cfg = json.load(open(cfgp)); src = os.path.join(root, "sources")
    work = os.path.join(root, "work"); os.makedirs(work, exist_ok=True)
    for sub in ("slides", "slides-4x5"):
        os.makedirs(os.path.join(root, sub), exist_ok=True)
    logo = key_logo(os.path.join(src, cfg["logo"]), 540)
    FY = TOP + logo.size[1] + 14
    n = len(cfg["panels"]); assert n == 5, "five panels"
    for i, p in enumerate(cfg["panels"]):
        frame = crop169(Image.open(os.path.join(src, p["file"])).convert("RGB"), p.get("box"))
        up = FW / frame.size[0]
        if up > 1.5:
            raise SystemExit(f"panel {i + 1} would be enlarged {up:.2f}x (limit 1.5x)")
        frame.resize((FW * 2, FH * 2), Image.LANCZOS).save(os.path.join(work, f"frame{i + 1}.png"))
        pg = page(cfg, logo, frame, p["fact"], i, n, FY)
        pg.save(os.path.join(work, f"page{i + 1}.png"))
        still = Image.new("RGB", (W, H)); still.paste(frame.resize((FW, FH), Image.LANCZOS), (0, FY))
        still.paste(pg, (0, 0), pg)
        still.save(os.path.join(root, "slides", f"slide{i + 1}.jpg"), quality=93)
        still.crop((0, TOP, W, BOT)).save(os.path.join(root, "slides-4x5", f"slide{i + 1}.jpg"), quality=93)
    out = os.path.join(root, cfg["slug"] + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for i in range(1, 6):
        cmd += ["-i", os.path.join(work, f"frame{i}.png")]
    cmd += ["-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}"]
    for i in range(1, 6):
        cmd += ["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(work, f"page{i}.png")]
    if cfg.get("music"):
        cmd += ["-i", os.path.join(root, cfg["music"])]
    fc = []
    for i in range(5):
        glitch = ",rgbashift=rh=10:bh=-10:enable='lt(n,3)'" if i else ""
        fc.append(f"[{i}:v]{move(MOVES[i])},setsar=1{glitch}[s{i}]")
    fc.append("".join(f"[s{i}]" for i in range(5)) + "concat=n=5:v=1:a=0[pan]")
    fc.append(f"[5:v][pan]overlay=0:{FY}:shortest=1[b]")
    seg = SEG / FPS; prev = "b"
    for i in range(5):
        nxt = "v0" if i == 4 else f"f{i}"
        fc.append(f"[{prev}][{6 + i}:v]overlay=0:0:shortest=1:enable='between(t,{i * seg:.3f},{(i + 1) * seg - 0.001:.3f})'[{nxt}]")
        prev = nxt
    fc.append("[v0]format=yuv420p[v]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[v]"]
    if cfg.get("music"):
        cmd += ["-map", "11:a", "-c:a", "copy"]
    cmd += ["-frames:v", str(5 * SEG), "-r", str(FPS), "-c:v", "libx264", "-crf", "15", "-preset", "medium",
            "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print(out)
    silent = os.path.join(root, cfg["slug"] + "-nomusic.mp4")     # same picture, no audio: Muse lays the next pool track on it
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out, "-an", "-c:v", "copy", "-movflags", "+faststart", silent], check=True)
    print(silent)


if __name__ == "__main__":
    from build import fact_gate          # same gate as build.py: no line without an opened source and quote (4 Dec)
    fact_gate(json.load(open(sys.argv[1])))
    main(os.path.abspath(sys.argv[1]))
