"""60 subs thank-you still. python3 make.py source.png 60-subs-thank-you.jpg"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
src, out = sys.argv[1], sys.argv[2]
W, H = 1080, 1350
FONT = __file__.rsplit("/posts/", 1)[0] + "/shorts-template/fonts/Anton-Regular.ttf" if "/posts/" in __file__ else "../../shorts-template/fonts/Anton-Regular.ttf"
A = lambda s: ImageFont.truetype(FONT, s)
im = Image.open(src).convert("RGB")
PH = 900                                            # picture height; shrunk, never enlarged
s = PH / im.height
pic = im.resize((round(im.width * s), PH), Image.LANCZOS)
x = round(1450 * s) - W // 2                        # Usopp, Luffy, Nami and their arms
pic = pic.crop((x, 0, x + W, PH))
g = ImageEnhance.Contrast(ImageOps.grayscale(pic)).enhance(1.25)
pic = ImageOps.colorize(g, black="#150722", mid="#8a2432", white="#f4e8d8")   # the Shorts' duotone
BG = "#0a0412"
p = Image.new("RGB", (W, H), BG)
p.paste(pic, (0, 0))
shade = Image.new("L", (W, PH))
sd = ImageDraw.Draw(shade)
for y in range(PH):
    t = max(0, (y - 520) / (PH - 520))
    sd.line([(0, y), (W, y)], fill=int(255 * t ** 1.4))
p.paste(Image.new("RGB", (W, PH), BG), (0, 0), shade)
d = ImageDraw.Draw(p)
d.text((70, 1130), "60", font=A(330), fill="#f4e8d8", anchor="ls")
d.text((480, 1010), "OF YOU.", font=A(96), fill="#f4e8d8", anchor="ls")
d.text((480, 1130), "THANK YOU.", font=A(96), fill="#b98cff", anchor="ls")
d.line([(74, 1190), (1006, 1190)], fill="#8a2be2", width=5)
d.text((74, 1272), "The X stays on.", font=A(54), fill="#f4e8d8", anchor="ls")
d.text((1006, 1272), "@nnethermind", font=A(44), fill="#9fb4d8", anchor="rs")
p.save(out, quality=95)
