#!/usr/bin/env python3
"""Clip Short: the shark's fridge. Usage: shark_short.py SOURCES_DIR OUT.mp4 up.onnx [--stills] [--voice file.mp3]
Moving clips come from fandom wikis (listed in the package). Each clip is cut to 9:16 first, then sharpened with
Real-ESRGAN's animevideov3 model. SHOTS holds the script, the timing and where the words sit."""
import os, subprocess, sys
import numpy as np, onnxruntime as ort
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); a = sys.argv; SRC, OUT, NET = a[1:4]
_v = sys.argv; sys.argv = [_v[0], SRC, "."]; sys.path.insert(0, os.path.join(HERE, "../swipes/build")); import shark_fridge as SF; sys.argv = _v
W, H, FPS = 1080, 1920, 30; net = ort.InferenceSession(NET); face = SF.Face("Rye.ttf", 82)

def up(im):
    x = np.asarray(im, "f4").transpose(2, 0, 1)[None] / 255
    return Image.fromarray((net.run(None, {"x": x})[0][0].transpose(1, 2, 0).clip(0, 1) * 255 + .5).astype("u1"))

def clip(f, first, last, cx, top=0.0, bot=1.0):
    """Frames first..last, cut to a 9:16 window centred on cx (one number, or start and end), between top and bot."""
    g = Image.open(os.path.join(SRC, f)); fr = []
    for n in range(first, last + 1):
        g.seek(n); im = g.convert("RGB"); w, h = im.size; h0, h1 = h * top, h * bot; cw = (h1 - h0) * 9 / 16
        c = cx if isinstance(cx, float) else cx[0] + (cx[1] - cx[0]) * (n - first) / max(1, last - first)
        x = min(max(c * w - cw / 2, 0), w - cw); fr.append(im.crop((round(x), round(h0), round(x + cw), round(h1))))
    done = {}
    for im in fr:
        if im.tobytes() not in done: done[im.tobytes()] = up(im)
    return [done[im.tobytes()] for im in fr]

def still(im, a, b):
    """One picture with a camera move. a and b are (centre x, centre y, share of the picture height)."""
    def at(t):
        t = t * t * (3 - 2 * t); x, y, s = (p + (q - p) * t for p, q in zip(a, b)); ch = im.height * s; cw = ch * 9 / 16
        l = min(max(x * im.width - cw / 2, 0), im.width - cw); u = min(max(y * im.height - ch / 2, 0), im.height - ch)
        return im.resize((W, H), Image.LANCZOS, box=(l, u, l + cw, u + ch))
    return at

def moving(frames, hold=0.0, push=.05):
    """Plays the frames across the shot, then holds the last one for `hold` of it, always pushing in slightly."""
    def at(t):
        im = frames[min(int(t / (1 - hold) * len(frames)), len(frames) - 1)]; z = 1 - push * t; w, h = im.width * z, im.height * z
        l, u = (im.width - w) / 2, (im.height - h) / 2
        return im.resize((W, H), Image.LANCZOS, box=(l, u, l + w, u + h))
    return at

TOP, LOW = 250, 1130
SHOTS = [  # seconds, picture, words y, [(words, share of the shot they start at)]
 (3.0, lambda: still(SF.shark184(), (.40, .5, 1), (.42, .42, .8)), TOP, [("There's a Devil Fruit", 0), ("in a shark's fridge.", .45)]),
 (2.6, lambda: moving(clip("e2d1a5cd.gif", 0, 16, .50), .1), LOW, [("One bite turned this idiot into rubber.", 0)]),
 (2.4, lambda: still(SF.load("luffy.png"), (.46, .5, 1), (.46, .55, .8)), TOP - 100, [("The rest of it's just disgusting fruit.", 0)]),
 (1.6, lambda: moving(clip("1e4df07d.gif", 29, 43, .5, .12, .74)), LOW, [("Go back for seconds", 0)]),
 (2.4, lambda: moving(clip("5d1ba038.gif", 83, 128, .5)), TOP, [("and they say your whole body explodes.", 0)]),
 (2.5, lambda: moving(clip("74ab494c.gif", 18, 68, (.42, .58)), .1), LOW, [("Nobody told Blackbeard.", .1)]),
 (4.6, lambda: still(SF.load("lassoo_f8.png").resize((2694, 2694), Image.LANCZOS), (.5, .5, 1), (.5, .5, .78)), TOP,
  [("A bazooka ate one.", 0), ("Now it's a dog with a cold,", .33), ("sneezing cannonballs.", .7)]),
 (4.0, lambda: moving(clip("created.gif", 0, 35, .52), .12), TOP, [("And when you die,", 0), ("the power just fucks off into another fruit.", .32)]),
 (1.7, lambda: moving(clip("5d1ba038.gif", 10, 34, (.60, .5))), LOW, [("Ace died.", 0)]),
 (1.0, lambda: moving(clip("3ba2bd84.gif", 66, 94, (.5, .55))), LOW, [("Now that fire's Sabo's.", 0)]),
 (2.0, lambda: still(SF.load("sabo.png"), (.42, .5, 1), (.30, .5, .92)), LOW + 170, [("Now that fire's Sabo's.", 0)]),
 (7.0, lambda: still(SF.fridge185(), (.70, .5, 1), (.30, .36, .66)), LOW + 200,
  [("So that shark's sitting on", 0), ("somebody's next superpower.", .22), ("And it's in the fridge.", .5), ("I've got half an onion in mine.", .72)]),
]

def words(text, y):
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay); lines, cur = [], []
    for w in text.split():
        if cur and face.length(" ".join(cur + [w])) > 780: lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur); sh = Image.new("RGBA", (W, H)); sd = ImageDraw.Draw(sh)
    for pen, kw in ((sd, dict(fill=(0, 0, 0, 230), stroke_width=16, stroke_fill=(0, 0, 0, 230))), (d, dict(stroke_width=9, stroke_fill="black"))):
        for i, ln in enumerate(lines):
            s = " ".join(ln); x = (W - face.length(s)) / 2 - 20
            face.draw(pen, (x, y + i * 98), s, **({"fill": SF.GOLD if i == len(lines) - 1 else "white"} | kw))
    sh = sh.filter(ImageFilter.GaussianBlur(10)); sh.alpha_composite(lay); return sh

if __name__ == "__main__":
    total = sum(s[0] for s in SHOTS); voice = a[a.index("--voice") + 1] if "--voice" in a else None; prev = []
    snd = ["-i", voice] if voice else ["-f", "lavfi", "-t", str(total), "-i", "anullsrc=r=44100:cl=stereo"]
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *snd,
        "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    for i, (secs, pic, y, says) in enumerate(SHOTS):
        at = pic(); n = round(secs * FPS); laid = [(words(t, y), s) for t, s in says]; print(i, secs, flush=True)
        for k in range(n):
            t = k / n; im = at(t).convert("RGB"); cur = [l for l, s in laid if t >= s]
            if cur: im.paste(cur[-1], (0, 0), cur[-1])
            ff.stdin.write(im.tobytes())
            if k in (n // 6, n * 5 // 6): prev.append(im.resize((270, 480)))
    ff.stdin.close(); assert ff.wait() == 0
    S = Image.new("RGB", (8 * 275, 3 * 485), "white")
    for i, im in enumerate(prev): S.paste(im, (i % 8 * 275, i // 8 * 485))
    S.save(OUT.replace(".mp4", "-check.jpg"), quality=88); print(total, "s")
