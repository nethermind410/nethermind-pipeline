#!/usr/bin/env python3
"""Builds the shark fridge swipe: cover + five, 9:16 and 4:5. Usage: shark_fridge.py SOURCES_DIR OUT_DIR
Sources are not in the repo; the package file lists where each one comes from."""
import os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../shorts-template"))
from build import Face
SRC, OUT = sys.argv[1:3]; W = 1080; FONT = "Rye.ttf"; GOLD = "#ffcc33"
load = lambda f: Image.open(os.path.join(SRC, f)).convert("RGB")

def ink(img, k):
    """Enlarge black line art and harden the edge, so it prints as ink and not as grey fuzz."""
    g = img.convert("L").resize((img.width * k, img.height * k), Image.LANCZOS)
    return g.point(lambda v: max(0, min(255, int((v - 128) * 2.2 + 128))))

def sea(w, h, top=(70, 190, 225), bot=(10, 70, 140)):
    c = Image.new("RGB", (1, h)); [c.putpixel((0, y), tuple(int(a + (b - a) * y / h) for a, b in zip(top, bot))) for y in range(h)]
    return c.resize((w, h))

def shark184():
    im = load("shark184.png"); k = 3; g = ink(im, k)
    # the water is the dotted tone in Oda's panel: colour that, leave the shark white
    tone = im.convert("L").filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MedianFilter(9)).point(lambda v: 255 if v < 235 else 0)
    black = im.convert("L").filter(ImageFilter.MaxFilter(5)).point(lambda v: 255 if v < 90 else 0)
    m = ImageChops.subtract(tone, black).resize(g.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(2))
    base = Image.composite(sea(*g.size), Image.new("RGB", g.size, "white"), m)
    return ImageChops.multiply(base, g.convert("RGB"))

def fridge185():
    im = load("ru185.png").crop((36, 392, 780, 1216)); k = 3; g = ink(im, k)
    col = sea(*g.size, top=(95, 200, 225), bot=(20, 95, 160)); d = ImageDraw.Draw(col)
    P = lambda pts, c: d.polygon([(x * k, y * k) for x, y in pts], fill=c)
    for pts, c in PARTS: P(pts, c)
    return ImageChops.multiply(col, g.convert("RGB"))

# rough colour areas on the chapter 185 panel, in panel pixels (x, y)
CREAM, WHITE, GLOW, PINK = (255, 240, 200), (255, 255, 255), (255, 214, 90), (255, 170, 160)
PARTS = [
 ([(212, 238), (250, 200), (372, 198), (372, 182), (400, 180), (443, 206), (443, 590), (330, 596), (250, 560), (215, 500)], CREAM),
 ([(273, 220), (357, 220), (357, 353), (273, 353)], GLOW),
 ([(274, 246), (300, 242), (316, 250), (318, 270), (314, 289), (274, 289)], (190, 110, 235)),
 ([(283, 325), (300, 320), (330, 325), (350, 345), (330, 350), (280, 345)], (255, 150, 110)),
 ([(492, 300), (520, 296), (545, 300), (560, 290), (570, 330), (585, 360), (520, 390), (500, 390), (500, 345)], PINK),
 ([(376, 470), (430, 460), (445, 482), (500, 478), (550, 440), (560, 410), (590, 405), (640, 450), (650, 560), (640, 690), (600, 700),
   (585, 640), (560, 600), (545, 690), (505, 680), (500, 650), (560, 560), (575, 520), (540, 515), (445, 525), (420, 530), (378, 505)], PINK),
 ([(372, 345), (388, 337), (405, 345), (396, 382), (384, 382)], WHITE),
 ([(352, 420), (358, 392), (385, 380), (415, 382), (432, 398), (440, 430), (432, 455), (405, 470), (375, 468), (360, 448)], (230, 150, 80)),
 ([(0, 255), (60, 308), (100, 292), (150, 288), (190, 305), (212, 333), (270, 308), (245, 345), (243, 365), (218, 395), (215, 425), (190, 440),
   (207, 470), (150, 475), (130, 500), (140, 545), (200, 512), (247, 520), (195, 550), (190, 585), (210, 625), (165, 605), (155, 560), (100, 556),
   (40, 520), (10, 450), (8, 380), (0, 370)], WHITE),
]

def fit(img, H, cx, cy, zoom=1.0):
    """The largest W:H cut (divided by zoom) centred on cx, cy, given as fractions of the picture."""
    w, h = img.size; r = W / H; cw = min(w, h * r) / zoom; ch = min(h, cw / r)
    l = min(max(cx * w - cw / 2, 0), w - cw); t = min(max(cy * h - ch / 2, 0), h - ch)
    return img.resize((W, H), Image.LANCZOS, box=(l, t, l + cw, t + ch)), H / ch

def words(im, text, y, size, num=None, maxw=840, punch=None, bottom=False):
    f = Face(FONT, size); lines, cur = [], []
    for w in text.split():
        if cur and f.length(" ".join(cur + [w])) > maxw: lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur); lh = round(size * 1.14); nh = 150 if num else 0
    if bottom: y -= nh + lh * len(lines)
    n = sum(map(len, lines)); pf = n - (punch or 0); im = im.convert("RGBA")
    todo = [(120, y, str(num), GOLD, Face(FONT, 140))] if num else []; i = 0
    for r, ln in enumerate(lines):
        x = 120
        for w in ln:
            todo.append((x, y + nh + r * lh, w, GOLD if i >= pf else "white", f)); x += f.length(w + " "); i += 1
    sh = Image.new("RGBA", im.size); sd = ImageDraw.Draw(sh)
    for x, yy, w, _, ff in todo: ff.draw(sd, (x + 5, yy + 7), w, fill=(0, 0, 0, 220), stroke_width=16, stroke_fill=(0, 0, 0, 220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
    for x, yy, w, c, ff in todo: ff.draw(d, (x, yy), w, fill=c, stroke_width=9, stroke_fill="black")
    return im.convert("RGB"), (y, y + nh + lh * len(lines))

S = [  # name, picture, text, words in gold, {height: (cx, cy, zoom, y, size, from bottom)}
 ("0-cover", shark184, "THERE'S A DEVIL FRUIT IN A SHARK'S FRIDGE", 2, {1920: (.40, .5, 1, 250, 104, 0), 1350: (.42, .5, 1, 110, 92, 0)}),
 ("1", lambda: load("luffy.png"), "Only the first bite works. The rest is just disgusting fruit.", 3, {1920: (.46, .5, 1, 130, 72, 0), 1350: (.46, .5, 1, 60, 62, 0)}),
 ("2", lambda: load("teach.jpg"), "Eat a second one and they say your body explodes. Nobody's told Blackbeard.", 3, {1920: (.5, .5, 1, 1660, 72, 1), 1350: (.5, .42, 1, 1290, 66, 1)}),
 ("3", lambda: load("lassoo_f8.png"), "A bazooka ate one. Now it's a dog that sneezes cannonballs.", 3, {1920: (.5, .5, 1, 170, 72, 0), 1350: (.5, .5, 1, 60, 62, 0)}),
 ("4", lambda: load("ace.jpg"), "When the eater dies, the power moves into a normal, fully grown fruit.", 3, {1920: (.45, .5, 1, 1660, 72, 1), 1350: (.5, .4, 1, 1290, 66, 1)}),
 ("5", fridge185, "One is in a fridge on the sea floor. It belongs to a panda shark.", 2, {1920: (.33, .5, 1, 1690, 70, 1), 1350: (.4, .45, 1, 1290, 64, 1)}),
]
if __name__ == "__main__":
    for H, tag in ((1920, "916"), (1350, "4x5")):
        done = []
        for name, pic, text, punch, at in S:
            cx, cy, z, y, size, bot = at[H]; im, up = fit(pic(), H, cx, cy, z)
            im, span = words(im, text, y, size, None if name == "0-cover" else name, punch=punch, bottom=bool(bot))
            im.save(os.path.join(OUT, f"{name}-{tag}.jpg"), quality=94); done.append(im); print(tag, name, f"shown at {up:.2f}x, text {span}")
        sw, sh = 540, round(540 * H / W); c = Image.new("RGB", (sw * 3 + 20, sh * 2 + 10), "white")
        for i, im in enumerate(done): c.paste(im.resize((sw, sh)), (i % 3 * (sw + 10), i // 3 * (sh + 10)))
        c.save(os.path.join(OUT, f"check-{tag}.jpg"), quality=88)
