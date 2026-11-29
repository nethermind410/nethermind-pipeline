#!/usr/bin/env python3
"""Prep all stills for the Nika template Short: panels, background, card layers."""
import json
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter

W = "/home/hatch/workspace/goals/monetising-my-youtube-channel-nnethermind/studio/output/2026-11-29-nika-template"
WORK = W + "/work"
PANELS = W + "/panels"
IMU = "/home/hatch/workspace/goals/monetising-my-youtube-channel-nnethermind/studio/output/2026-11-29-imu-joyboy/assets/panel-mural-full.png"
FONTS = "/home/hatch/workspace/goals/monetising-my-youtube-channel-nnethermind/studio/assets/brand/fonts"

PW, PH = 1740, 1088  # panels prepared at 2x of the 870x544 window

def fit_panel(img, box=None):
    """Crop box (l,t,r,b) if given, then centre-crop to 16:10 and resize to PWxPH."""
    if box:
        img = img.crop(box)
    tw, th = img.size
    target = 16 / 10
    if tw / th > target:
        nw = int(th * target)
        x = (tw - nw) // 2
        img = img.crop((x, 0, x + nw, th))
    else:
        nh = int(tw / target)
        y = (th - nh) // 2
        img = img.crop((0, y, tw, y + nh))
    return img.resize((PW, PH), Image.LANCZOS)

def grade(img):
    """Dark red/purple duotone so the B&W mural matches the template palette."""
    g = ImageOps.grayscale(img)
    g = ImageOps.autocontrast(g, cutoff=1)
    return ImageOps.colorize(g, black="#150722", mid="#8a2432", white="#f4e8d8")

# ---- Panel 1: Gear 5 Luffy, dark close-up, chest scar glowing (Ep 1127, t=28s, 1920x1080)
p1 = Image.open(WORK + "/p1-beaten.png")
fit_panel(p1, (300, 40, 1620, 865)).save(PANELS + "/panel1.png")

# ---- Panels 2-4: Elbaf mural crops (2702x1328), duotone graded
mural = Image.open(IMU).convert("RGB")
print("mural size:", mural.size)
grade(fit_panel(mural, (1350, 60, 2230, 610))).save(PANELS + "/panel2.png")   # black beast over the tree
grade(fit_panel(mural, (1180, 750, 2060, 1300))).save(PANELS + "/panel3.png")  # tree + ark + cloaked figure
grade(fit_panel(mural, (150, 150, 1030, 700))).save(PANELS + "/panel4.png")    # demon + sun, wider

# ---- Panel 5: Zoro + Sanji charging (Ep 1158 dub, t=85s, 1920x1080)
p5 = Image.open(WORK + "/p5-group.png")
fit_panel(p5, (0, 300, 1100, 987)).save(PANELS + "/panel5.png")

# ---- Background: laughing/grinning Gear 5 (Ep 1158 dub, t=70s), 9:16 crop on the face
bg = Image.open(WORK + "/bg-70.png")
bgc = bg.crop((660, 0, 1267, 1080)).resize((1080, 1920), Image.LANCZOS)
bgc = ImageEnhance.Color(bgc).enhance(1.18)
bgc = ImageEnhance.Contrast(bgc).enhance(1.05)
bgc = bgc.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
bgc.save(WORK + "/bg-final.png")

# ---- Card geometry
CW = 918                      # card width (85% of 1080)
CX = (1080 - CW) // 2         # 81
PAD = 24
PANEL_W, PANEL_H = CW - 2 * PAD, 544   # 870 x 544
HEAD_X = CX + 34
TEXT_W = CW - 68

anton56 = ImageFont.truetype(FONTS + "/Anton-Regular.ttf", 56)
anton66 = ImageFont.truetype(FONTS + "/Anton-Regular.ttf", 66)
dejavu30 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)

HEADLINE = "What is happening in Chapter 1200?! Nika talks to Luffy \u2014 and tells him Monkey D. Luffy is dead!"

def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
lines = wrap(tmp, HEADLINE, anton66, TEXT_W)
LH = 80
headline_h = LH * len(lines)
HEADER_H = 108
card_h = PAD + HEADER_H + 14 + headline_h + 22 + PANEL_H + PAD
CY = (1920 - card_h) // 2
panel_x, panel_y = CX + PAD, CY + PAD + HEADER_H + 14 + headline_h + 22

geom = {"card": [CX, CY, CX + CW, CY + card_h], "panel": [panel_x, panel_y, PANEL_W, PANEL_H],
        "headline_lines": lines}
json.dump(geom, open(WORK + "/geometry.json", "w"), indent=1)
print(json.dumps(geom, indent=1))

# ---- Card back: bg + filled card with black panel window
back = bgc.copy()
d = ImageDraw.Draw(back)
d.rounded_rectangle([CX, CY, CX + CW, CY + card_h], radius=28, fill="#0c1424")
d.rounded_rectangle([panel_x, panel_y, panel_x + PANEL_W, panel_y + PANEL_H], radius=10, fill="black")
back.save(WORK + "/card-back.png")

# ---- Card front: transparent; border + header + headline only
front = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
d = ImageDraw.Draw(front)
d.rounded_rectangle([CX, CY, CX + CW, CY + card_h], radius=28, outline="#8a2be2", width=6)
# header: avatar block + names
ax, ay = CX + PAD + 4, CY + PAD + 6
d.rounded_rectangle([ax, ay, ax + 64, ay + 64], radius=32, fill="#8a2be2")
d.text((ax + 32, ay + 32), "N", font=anton56, fill="white", anchor="mm")
d.text((ax + 82, ay - 4), "nnethermind", font=anton56, fill="white")
d.text((ax + 84, ay + 62), "@nnethermind", font=dejavu30, fill="#9fb4d8")
# headline
hy = CY + PAD + HEADER_H + 14
for ln in lines:
    d.text((HEAD_X, hy), ln, font=anton66, fill="white")
    hy += LH
front.save(WORK + "/card-front.png")
print("card layers done")
