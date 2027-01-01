#!/usr/bin/env python3
"""Cinematic Shorts from tall fan art. Usage: cine.py PREP_DIR OUT.mp4 [--shots 0,3] [--voice x.mp3]
Each picture has a depth map (NAME_d.png), so near and far move apart as the camera moves. Fire ripples, water carries
light, and every shot has one camera move with a reason. SHOTS is the script, the storyboard and the timing."""
import os, subprocess, sys
import cv2, numpy as np
import multiprocessing as mp
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../shorts-template"))
from build import Face
W, H, FPS = 1080, 1920, 24; GOLD = "#ffcc33"; SR = 48000
# secs, picture, camera [(time, centre x, centre y, share of width)], mood, words [(from, to, y, text, gold words)], extras
SHOTS = [
 (4.2, "shark", [(0, .46, .5, .99), (1, .42, .5, .80)], "sea", [(.10, .50, 215, "There's a Devil Fruit", 2), (.50, 1, 215, "in a shark's fridge.", 1)], dict(wake=.22)),
 (4.2, "4472973", [(0, .47, .49, .36), (.25, .47, .49, .36), (1, .5, .43, .86)], "glow", [(.04, 1, 1165, "One bite turned this idiot into rubber.", 1)], dict(depth=.05)),
 (3.0, "7143008", [(0, .59, .5, .79), (1, .59, .56, .72)], "glow", [(.04, 1, 215, "The rest of it's just disgusting fruit.", 2)], dict(depth=.06)),
 (4.4, "4205367", [(0, .47, .29, .50), (.38, .47, .29, .46), (.62, .49, .5, .93), (1, .49, .5, .97)], "fire", [(.03, .36, 1320, "Go back for seconds", 1), (.40, 1, 1190, "and they say your whole body explodes.", 1)], dict(hit=.42)),
 (3.4, "5576405", [(0, .61, .40, .36), (.45, .61, .40, .33), (.62, .5, .5, .90), (1, .5, .5, .93)], "quake", [(.06, 1, 1350, "Nobody told Blackbeard.", 1)], dict(hit=.47)),
 (4.4, "6263857", [(0, .5, .5, .79), (1, .43, .60, .47)], "fire", [(.04, .38, 205, "And when you die,", 1), (.40, 1, 205, "the power just fucks off", 2)], dict(out=.9)),
 (2.4, "6126222", [(0, .5, .74, .40), (1, .5, .69, .55)], "sea2", [(.10, 1, 850, "into another fruit.", 2)], dict(wake=.12, white=1)),
 (6.0, "6346218", [(0, .45, .27, .42), (.36, .45, .26, .45), (.68, .47, .54, .52), (1, .5, .5, .94)], "fire", [(.08, .34, 1340, "Ace died.", 2), (.46, .86, 1340, "Now that fire's Sabo's.", 1)], dict(depth=.05)),
 (8.6, "fridge", [(0, .55, .5, .99), (.42, .50, .5, .92), (.68, .42, .405, .46), (1, .42, .405, .42)], "fridge",
  [(.05, .44, 215, "So that shark's sitting on somebody's next superpower.", 2), (.47, .68, 1390, "And it's in the fridge.", 1), (.74, 1, 1390, "I've got half an onion in mine.", 2)], dict(on=.46, wake=.1)),
]
ease = lambda t: t * t * (3 - 2 * t)

def load(P, name):
    a = cv2.imread(f"{P}/{name}.png"); d = cv2.imread(f"{P}/{name}_d.png", 0).astype("f4") / 255; h, w = a.shape[:2]
    if name in ("shark", "fridge"):   # Oda's panels are wider than a phone: carry the sea on above and below, never cut the shark
        nh = round(w * 16 / 9 * 1.02); top = (nh - h) // 2; c = np.zeros((nh, w, 3), "f4"); y = np.linspace(0, 1, nh)[:, None, None]
        c[:] = (1 - y) * np.array([190, 150, 60]) + y * np.array([110, 50, 8]); m = np.ones((h, 1, 1), "f4"); f = 330
        m[:f, 0, 0] = m[::-1][:f, 0, 0] = ease(np.linspace(0, 1, f)); c[top:top + h] = c[top:top + h] * (1 - m) + a * m; a = c.astype("u1")
        d = cv2.resize(d, (256, 256)); k = round(256 * (nh - h) / 2 / h); d = cv2.copyMakeBorder(d, k, k, 0, 0, cv2.BORDER_REPLICATE); d = cv2.GaussianBlur(d, (0, 0), 6)
    b, g, r = [x.astype("f4") for x in cv2.split(cv2.resize(a, (270, 480), interpolation=cv2.INTER_AREA))]
    fire = np.clip((r - b - 70) / 90, 0, 1) * np.clip((r - 140) / 70, 0, 1)
    return [a, cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)], cv2.resize(d, (270, 480)), cv2.GaussianBlur(fire, (0, 0), 3)

def cam(keys, t):
    for (a, *p), (b, *q) in zip(keys, keys[1:]):
        if t <= b: k = ease((t - a) / (b - a)); return [x + (y - x) * k for x, y in zip(p, q)]
    return list(keys[-1][1:])

class Dust:
    """Embers, drifting sea specks and bubbles, in three depths so the near ones are big and soft."""
    def __init__(s, kind, n, seed):
        r = np.random.default_rng(seed); s.k = kind; s.p = r.random((n, 2)); s.z = r.random(n) ** 2; s.ph = r.random(n) * 6.28; s.v = .5 + r.random(n)
    def draw(s, t, boost=0):
        b = np.zeros((480, 270, 3), "f4"); up = {"fire": .16, "sea": .025, "bub": .13}[s.k]
        for (x, y), z, ph, v in zip(s.p, s.z, s.ph, s.v):
            yy = (y - t * up * v * (1 + 2 * z) - boost * v * .5) % 1.1; xx = (x + .03 * np.sin(t * 1.3 * v + ph) + boost * (x - .5) * v) % 1
            rad = {"fire": .5 + 2.6 * z, "sea": .5 + 3.2 * z, "bub": 1.5 + 6 * z}[s.k]; a = (.9 if s.k == "fire" else .35) * (.55 + .45 * np.sin(t * 7 * v + ph)) * (1 - .6 * z)
            col = {"fire": (40, 130, 255), "sea": (230, 220, 170), "bub": (255, 235, 190)}[s.k]
            cv2.circle(b, (int(xx * 270 * 8), int(yy * 480 * 8)), int(rad * 8), [c * a for c in col], 1 if s.k == "bub" else -1, cv2.LINE_AA, 3)
        return cv2.resize(cv2.GaussianBlur(b, (0, 0), 1.1), (W, H), interpolation=cv2.INTER_CUBIC)

def rays(t):
    y, x = np.mgrid[0:120, 0:68].astype("f4"); ang = (x - 24 - 3 * np.sin(t * .2)) / (y + 26)
    s = sum(np.sin(ang * f + t * v + p) for f, v, p in ((9, .35, 0), (17, -.5, 2), (31, .6, 4))) / 3
    g = np.clip(s, 0, 1) ** 1.3 * np.clip(1 - y / 105, 0, 1); return cv2.resize(cv2.GaussianBlur(g, (0, 0), 1.6), (W, H), interpolation=cv2.INTER_CUBIC)[..., None] * np.array([235, 205, 120], "f4")

def words(text, y, gold):
    f = Face("Rye.ttf", 70); lines, cur = [], []
    for w in text.split():
        if cur and f.length(" ".join(cur + [w])) > 760: lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur)
    if len(lines) == 2:   # even the two lines out, so no word is left on its own
        ws = text.split(); lines = min(([ws[:c], ws[c:]] for c in range(1, len(ws))), key=lambda q: max(f.length(" ".join(l)) for l in q))
    n = sum(map(len, lines)); i = 0; A, B = Image.new("RGBA", (W, H)), Image.new("RGBA", (W, H)); da, db = ImageDraw.Draw(A), ImageDraw.Draw(B)
    for r, ln in enumerate(lines):
        x = (W - f.length(" ".join(ln))) / 2
        for w in ln:
            f.draw(db, (x, y + r * 84 + 4), w, fill=(0, 0, 0, 255), stroke_width=12, stroke_fill=(0, 0, 0, 255))
            f.draw(da, (x, y + r * 84), w, fill=GOLD if i >= n - gold else "white", stroke_width=4, stroke_fill="#120a04"); x += f.length(w + " "); i += 1
    B = B.filter(ImageFilter.GaussianBlur(16)); B.alpha_composite(A); q = np.asarray(B).astype("f4"); return q[..., 2::-1], q[..., 3:] / 255

def shot(job):
    i, P, tmp, draft = job; cv2.setNumThreads(1); secs, name, keys, mood, says, ex = SHOTS[i]; pyr, dep, fire = load(P, name); n = round(secs * FPS); ih, iw = pyr[0].shape[:2]
    rng = np.random.default_rng(i); txt = [(a, b, *words(s, y, g)) for a, b, y, s, g in says]; lit = mood in ("fire", "quake")
    dust = {"fire": [Dust("fire", 90, i)], "quake": [Dust("fire", 50, i)], "sea": [Dust("sea", 110, i), Dust("bub", 16, i)], "sea2": [Dust("sea", 60, i), Dust("bub", 12, i)], "fridge": [Dust("sea", 110, i), Dust("bub", 10, i)], "glow": [Dust("sea", 40, i)]}[mood]
    v, u = np.mgrid[0:480, 0:270].astype("f4"); u = (u + .5) / 270; v = (v + .5) / 480; vig = 1 - .62 * np.clip(((u - .5) ** 2 * 1.5 + (v - .5) ** 2 * 1.15) * 2.1, 0, 1); vig = cv2.resize(vig, (W, H))[..., None]
    grain = rng.normal(0, 5.5, (H + 64, W + 64, 1)).astype("f4"); stills = []
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", f"{tmp}/{i:02}.mp4"], stdin=subprocess.PIPE)
    marks = [round(n * f) for f in (.2, .55, .88)]
    for k in (marks if draft else range(n)):
        t = k / n; T = k / FPS; cx, cy, s = cam(keys, t); since = (t - ex["hit"]) * secs if "hit" in ex else -1; kick = np.exp(-since * 3.2) if since >= 0 else 0
        cw = s * iw; ch = cw * 16 / 9
        if ch > ih: ch = ih; cw = ch * 9 / 16
        pad = .012 * cw; l = np.clip(cx * iw - cw / 2, pad, iw - cw - pad) if cw + 2 * pad < iw else (iw - cw) / 2; tp = np.clip(cy * ih - ch / 2, 0, ih - ch)
        l += kick * 26 * np.sin(T * 71) * cw / W + 3 * np.sin(T * .9) * cw / W; tp += kick * 30 * np.sin(T * 83 + 1) * cw / W + 3 * np.sin(T * .7 + 1) * cw / W
        X, Y = l + u * cw, tp + v * ch; g = lambda m: cv2.remap(m, (X / iw * 270 - .5).astype("f4"), (Y / ih * 480 - .5).astype("f4"), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        d = g(dep) - .45; amp = ex.get("depth", .045); sway = np.sin((t - .5) * 2.6)
        X = X - d * amp * sway * cw - d * amp * 1.3 * (t - .5) * (u - .5) * 2 * cw; Y = Y - d * amp * .9 * (t - .5) * (v - .5) * 2 * ch
        if lit:
            m = g(fire); X = X + m * cw * .0075 * (np.sin(v * 38 + T * 9) + .6 * np.sin(v * 71 + u * 30 + T * 14)); Y = Y + m * cw * .009 * np.sin(u * 33 + v * 22 + T * 11)
        if mood in ("sea", "fridge", "sea2"): X = X + cw * .0022 * np.sin(v * 16 + T * 1.7); Y = Y + cw * .0018 * np.sin(u * 13 + T * 1.3)
        lv = 1 if cw > 1.7 * W else 0; q = 2 ** lv
        X, Y = X.astype("f4"), Y.astype("f4"); im = cv2.remap(pyr[lv], cv2.resize(X, (W, H)) / q, cv2.resize(Y, (W, H)) / q, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype("f4")
        if mood == "sea":
            spot = np.exp(-(((u - .50) / .46) ** 2 + ((v - .56) / .27) ** 2)); L = .10 + .98 * spot * (.93 + .07 * np.sin(T * 2.1)); im = im * cv2.resize(L.astype("f4"), (W, H))[..., None] * np.array([1.0, .93, .84], "f4") + rays(T) * .34
        if mood == "fridge":
            on = t - ex["on"]; p = 0 if on < 0 else 1.0 if on > .05 else (.9 if int(on * secs * 16) % 2 else .15)    # the light stutters, then holds
            fx, fy = (.415 * iw - l) / cw, (.398 * ih - tp) / ch; r2 = ((u - fx) * W) ** 2 + ((v - fy) * H) ** 2; R = .30 * iw / cw * W
            amb = .30 + .12 * np.exp(-(((u - .45) / .5) ** 2 + ((v - .47) / .24) ** 2)); G = np.exp(-r2 / R ** 2) * p
            L = np.stack([amb * 1.0 + G * .72, amb * .84 + G * .86, amb * .66 + G * 1.02], -1); im = im * cv2.resize(L.astype("f4"), (W, H)) + cv2.resize((np.exp(-r2 / (R * .8) ** 2) * p).astype("f4"), (W, H))[..., None] * np.array([26, 62, 88], "f4") + rays(T) * .20
        if mood == "sea2": im = im * .86 + rays(T) * .22
        if lit: im *= 1 + .05 * np.sin(T * 17) * np.sin(T * 7.3) + .03 * np.sin(T * 29)
        for q_ in dust: im += q_.draw(T, max(0, since) * .55 * (1 if kick else 0) if since >= 0 else 0)
        sm = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA); hi = np.clip(sm - 165, 0, 255); im += cv2.resize(cv2.GaussianBlur(hi, (0, 0), 9), (W, H)) * .55
        im = np.clip(im / 255, 0, 1); im = im * .86 + .14 * im * im * (3 - 2 * im) * 1.0; lum = im.mean(2, keepdims=True); im = (im + (1 - lum) ** 3 * np.array([.022, .010, -.006], "f4")) * vig * 255
        if "wake" in ex: im *= .38 + .62 * ease(min(1, t / ex["wake"])) if not ex.get("white") else 1
        if kick: im += 210 * np.exp(-since * 11)
        if ex.get("white"): im += 255 * (1 - ease(min(1, t / ex["wake"])))
        if "out" in ex and t > ex["out"]: im += 255 * ease((t - ex["out"]) / (1 - ex["out"]))
        if not ex.get("white") and "wake" not in ex: im *= min(1, (k + 1) / 4)
        gx, gy = rng.integers(0, 64, 2); im += grain[gy:gy + H, gx:gx + W]
        for a, b, rgb, al in txt:
            if a <= t < b: f = min(1, (t - a) * secs / .22, (b - t) * secs / .12 if b < 1 else 1); al2 = al * f; im = im * (1 - al2) + rgb * al2
        out = np.clip(im, 0, 255).astype("u1"); ff.stdin.write(out.tobytes())
        if k in marks: stills.append(cv2.resize(out, (360, 640), interpolation=cv2.INTER_AREA))
    ff.stdin.close(); assert ff.wait() == 0; return i, stills

def sound(path):
    """A sound bed made from scratch: deep water, a low drone that builds, fire, hits on the big cuts, a fridge hum."""
    tot = sum(s[0] for s in SHOTS); N = int(tot * SR); r = np.random.default_rng(5); mix = np.zeros((N, 2)); st = np.cumsum([0] + [s[0] for s in SHOTS]); tt = np.arange(N) / SR
    def band(x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); F *= np.clip((f - lo) / (lo * .3 + 1), 0, 1) * np.clip((hi * 1.3 - f) / (hi * .3), 0, 1); y = np.fft.irfft(F, len(x)); return y / (np.abs(y).max() + 1e-9)
    def add(x, at, g, pan=0): i = int(at * SR); x = x[:max(0, N - i)]; mix[i:i + len(x), 0] += x * g * (1 - pan); mix[i:i + len(x), 1] += x * g * (1 + pan)
    def env(pts): return np.interp(tt, *zip(*pts))
    joke = st[8] + .72 * SHOTS[8][0]; lamp = st[8] + SHOTS[8][5]["on"] * SHOTS[8][0]
    sea = env([(0, 0), (1.5, 1), (st[1] - .1, 1), (st[1] + .3, .15), (st[6] - .1, .1), (st[6], .8), (st[7], .1), (st[8], .9), (joke, .8), (joke + .3, .35), (tot, .35)])
    for p in (-.5, .5): add(band(r.normal(size=N), 30, 260) * sea, 0, .20, p)
    build_ = env([(0, .0), (2, .5), (st[3], .7), (st[4], 1), (st[5], .75), (st[7], .85), (st[8], .7), (joke - .05, .8), (joke, 0), (tot, 0)])
    for f, g in ((36.7, .5), (55, .35), (73.4, .28), (110.3, .12), (174.6, .05), (220.5, .04)): add(np.sin(2 * np.pi * f * tt + .6 * np.sin(tt * .7 + f)) * (1 + .25 * np.sin(tt * (.5 + f / 200))) * build_, 0, .30 * g, .3 * np.sin(f))
    fl = env([(0, 0), (st[3] - .05, 0), (st[3] + .2, .7), (st[3] + 1.8, 1), (st[4], .5), (st[5], .6), (st[6] - .05, .9), (st[6], 0), (st[7], .7), (st[8] - .2, .6), (st[8], 0), (tot, 0)])
    add(band(r.normal(size=N), 90, 900) * fl * (.75 + .25 * band(r.normal(size=N), 1, 6)), 0, .22); cr = np.zeros(N); cr[r.integers(0, N, int(tot * 16))] = r.random(int(tot * 16)); add(band(np.convolve(cr, np.exp(-np.arange(900) / 160) * r.normal(size=900), "same"), 900, 7000) * fl, 0, .30, .2)
    def boom(at, g): n = int(2.2 * SR); x = np.arange(n) / SR; add(np.tanh(2.2 * np.sin(2 * np.pi * (38 * x + 9 * (1 - np.exp(-x * 9)))) * np.exp(-x * 2.3)) + .5 * band(r.normal(size=n), 60, 1800) * np.exp(-x * 7), at, g)
    def rise(end, L, g): n = int(L * SR); x = np.linspace(0, 1, n); add(band(r.normal(size=n), 300, 5000) * x ** 3, end - L, g)
    for i in (3, 4): h = st[i] + SHOTS[i][5]["hit"] * SHOTS[i][0]; boom(h, .62); rise(h, .9, .26)
    boom(st[1] + .25 * SHOTS[1][0], .30); rise(st[6], 1.1, .34); boom(st[7] + .02, .26); rise(st[1], .7, .14)
    for at in np.concatenate([r.uniform(.3, st[1], 9), r.uniform(st[6], st[7], 7), r.uniform(st[8], joke, 9)]): L = r.uniform(.04, .1); x = np.arange(int(L * SR)) / SR; f0 = r.uniform(300, 800); add(np.sin(2 * np.pi * (f0 * x + f0 * 4 * x * x)) * np.sin(np.pi * x / L), at, .05, r.uniform(-.6, .6))
    hum = (tt > lamp) * np.minimum(1, (tt - lamp) * 6).clip(0); add((np.sin(2 * np.pi * 50 * tt) + .6 * np.sin(2 * np.pi * 100 * tt) + .25 * np.sin(2 * np.pi * 150 * tt)) * hum, 0, .075)
    for dt in (0, .10, .22): x = np.arange(1400) / SR; add(r.normal(size=1400) * np.exp(-x * 400), lamp + dt, .30)
    mix = np.tanh(mix * 1.25); mix *= .84 / np.abs(mix).max(); mix[-int(.15 * SR):] *= np.linspace(1, 0, int(.15 * SR))[:, None]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", path], input=(mix * 32767).astype("<i2").tobytes(), check=True)

if __name__ == "__main__":
    a = sys.argv; P, OUT = a[1:3]; tmp = OUT + ".parts"; os.makedirs(tmp, exist_ok=True); pick = [int(x) for x in a[a.index("--shots") + 1].split(",")] if "--shots" in a else range(len(SHOTS))
    with mp.get_context("spawn").Pool(4) as pool: res = sorted(pool.imap_unordered(shot, [(i, P, tmp, "--draft" in a) for i in sorted(pick, key=lambda i: -SHOTS[i][0])]), key=lambda x: x[0])
    for i, s in res: cv2.imwrite(f"{tmp}/{i:02}.jpg", np.hstack(s))
    if "--draft" not in a and all(os.path.exists(f"{tmp}/{i:02}.mp4") for i in range(len(SHOTS))):
        open(f"{tmp}/l.txt", "w").writelines(f"file '{i:02}.mp4'\n" for i in range(len(SHOTS))); sound(f"{tmp}/bed.wav")
        snd = ["-i", f"{tmp}/bed.wav"] + (["-i", a[a.index("--voice") + 1], "-filter_complex", "[1:a]volume=.45[b];[b][2:a]amix=2:duration=first:normalize=0[o]", "-map", "0:v", "-map", "[o]"] if "--voice" in a else [])
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", f"{tmp}/l.txt", *snd, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], check=True); print(OUT, sum(s[0] for s in SHOTS), "s")
