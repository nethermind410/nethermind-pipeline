#!/usr/bin/env python3
"""Short assembler: builds a 1080x1920 Short from a shot list. RUNS ON GITHUB ACTIONS, never in a Claude session.

  python3 tools/short_assemble.py <folder> <out.mp4>

Reads <folder>/short.json. Every shot has a start and end time on the voice track and one or more stills ("img", or
"imgs" for several) or a video clip ("clip", with "clip_start" in seconds).

The look follows results/COMPETITORS.md (28 Nov 2026), what the 20 channels ahead of us share:
- THE PICTURE NEVER STOPS. A shot's time is shared between its stills, and any still on screen longer than about
  1.4 seconds is cut into punch-ins: a hard jump to a tighter or wider crop, each one drifting. Nothing holds still.
- THE PICTURE FILLS THE SCREEN. Every still is cropped edge to edge around its focus point. No surround.
- CAPTIONS: one or two words at a time, big capitals with a thick black outline, in the middle of the screen, one
  key word in colour, each one popping in. Made from the shot's spoken words ("say"), timed across its speech window
  ("speech": [start, end]). A shot can name its key words in "key"; otherwise numbers and names are picked.
- A small channel mark sits on every frame ("mark" in short.json).

Also laid on top: the opening question ("hook") and a stamp for a shot that has one ("stamp"). The voice is the
audio; "music" is mixed under it and dipped while he speaks.

No generation and no network. Prints one JSON line: {"ok":true,"seconds":S,"shots":N,"pictures":P,"out":"..."}"""
import json, math, os, re, subprocess, sys, tempfile

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
KEY, WHITE, BLACK, BLUE = (255, 230, 0), (255, 255, 255), (0, 0, 0), (0x2E, 0x6B, 0xFF)
CAP_Y, CAP_PX, VIEW_SECS = 1130, 138, 1.4
try:
    import imageio_ffmpeg
    FF = imageio_ffmpeg.get_ffmpeg_exe()
except Exception:
    FF = 'ffmpeg'


def label(font, text, px, fill, stroke, max_w=W - 120, box=False, outline=BLACK):
    """One block of centred text, wrapped to max_w, as an RGBA image."""
    f = ImageFont.truetype(font, px); words = text.split(); lines = []; cur = ''
    probe = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    for w in words:
        t = (cur + ' ' + w).strip()
        if probe.textlength(t, font=f) <= max_w or not cur: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    lh = int(px * 1.12); pad = stroke + 28
    tw = int(max(probe.textlength(l, font=f) for l in lines)) + pad * 2; th = lh * len(lines) + pad * 2
    im = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if box: d.rounded_rectangle((0, 0, tw - 1, th - 1), radius=28, fill=(0, 0, 0, 215))
    for i, l in enumerate(lines):
        d.text((tw // 2, pad + i * lh + lh // 2), l, font=f, fill=fill, anchor='mm', stroke_width=stroke, stroke_fill=outline)
    return im


def caption(font, words, key):
    """A caption of one or two words on one line: white capitals, thick black outline, the key word in colour."""
    px = CAP_PX; probe = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    while True:
        f = ImageFont.truetype(font, px); sp = probe.textlength(' ', font=f); ws = [probe.textlength(w, font=f) for w in words]
        if sum(ws) + sp * (len(words) - 1) <= W - 110 or px <= 70: break
        px -= 6
    stroke = max(10, px // 9); pad = stroke + 22; tw = int(sum(ws) + sp * (len(words) - 1)) + pad * 2; th = int(px * 1.2) + pad * 2
    im = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = pad
    for w, wl in zip(words, ws):
        d.text((x, th // 2), w, font=f, fill=KEY if w == key else WHITE, anchor='lm', stroke_width=stroke, stroke_fill=BLACK); x += wl + sp
    return im


def pick_key(words, named):
    """The word to colour: one the shot named, else a number, else the longest word of five letters or more."""
    bare = [re.sub(r'[^A-Z0-9%]', '', w) for w in words]
    for w, b in zip(words, bare):
        if b in named: return w
    for w, b in zip(words, bare):
        if re.search(r'\d', b): return w
    w, b = max(zip(words, bare), key=lambda t: len(t[1]))
    return w if len(b) >= 5 else None


def chunks(say, a, b):
    """Split the spoken line into captions of one or two words, timed by letter count across [a, b]."""
    words = [re.sub(r'["“”]', '', w).upper() for w in say.split()]; groups = []; cur = []
    for w in words:
        cur.append(w)
        if len(cur) == 2 or len(w) >= 9 or re.search(r'[.,?!]$', w): groups.append(cur); cur = []
    if cur: groups.append(cur)
    total = sum(len(' '.join(g)) for g in groups) or 1; out = []; t = a
    for g in groups:
        d = (b - a) * len(' '.join(g)) / total; out.append((t, t + d, [re.sub(r'[,]$', '', w) for w in g])); t += d
    return out


def plan_views(s):
    """Share a shot's time between its stills, then cut each still's time into punch-ins. Returns (t0, t1, img, x, y, z0, z1)."""
    imgs = s.get('imgs') or [{'img': s['img'], 'x': s.get('x', [0.5, 0.5]), 'y': s.get('y', [0.5, 0.5])}]
    imgs = [i if isinstance(i, dict) else {'img': i} for i in imgs]; d = (s['end'] - s['start']) / len(imgs); out = []
    for k, im in enumerate(imgs):
        x = im.get('x', [0.5, 0.5]); y = im.get('y', [0.5, 0.5]); n = max(1, math.ceil(d / VIEW_SECS - 0.15)); t0 = s['start'] + k * d
        for j in range(n):
            p = j / (n - 1) if n > 1 else 0.0; tight = (j + k) % 2 == 1
            z = 1.30 if tight else 1.02
            out.append((t0 + j * d / n, t0 + (j + 1) * d / n, im['img'], x[0] + (x[1] - x[0]) * p, y[0] + (y[1] - y[0]) * p + (-0.06 if tight else 0), z, z + 0.07))
    return out


def still_frame(im, fx, fy, z):
    """The 1080x1920 view of a still: cropped edge to edge around a focus point at zoom z."""
    iw, ih = im.size; k = 1 / (max(W / iw, H / ih) * z); ww, wh = W * k, H * k
    x0 = min(max(fx * iw - ww / 2, 0), iw - ww); y0 = min(max(fy * ih - wh / 2, 0), ih - wh)
    return im.transform((W, H), Image.AFFINE, (k, 0, x0, 0, k, y0), resample=Image.BICUBIC)


def clip_frames(root, s, fps, tmp, i):
    """Cut a clip to its shot, fill the frame around its focus point, and return the frame files in order."""
    d = s['end'] - s['start']; out = os.path.join(tmp, f'clip{i}'); os.makedirs(out)
    fx = s.get('x', [0.5, 0.5])[0]
    vf = f"fps={fps},scale=-2:{H}:flags=lanczos,crop={W}:{H}:(iw-{W})*{fx}:0"
    subprocess.check_call([FF, '-y', '-loglevel', 'error', '-ss', str(s.get('clip_start', 0)), '-t', f'{d + 0.2:.3f}', '-i', os.path.join(root, s['clip']),
                           '-an', '-vf', vf, '-q:v', '2', os.path.join(out, '%05d.jpg')])
    return sorted(os.path.join(out, f) for f in os.listdir(out))


def paste_pop(fr, im, cx, cy, age, fps):
    """Paste a caption centred on (cx, cy), popping in over its first few frames."""
    f = age * fps; sc = 0.78 + 0.30 * (f / 3) if f < 3 else (1.08 - 0.08 * ((f - 3) / 3) if f < 6 else 1.0)
    if abs(sc - 1.0) > 0.005: im = im.resize((max(2, int(im.width * sc)), max(2, int(im.height * sc))), Image.BILINEAR)
    fr.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)


def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if len(a) != 2: raise SystemExit(__doc__)
    root, out = a; sp = json.load(open(os.path.join(root, 'short.json'))); shots = sp['shots']; fps = sp.get('fps', 30)
    font = os.path.join(root, sp.get('font', '../fonts/Anton-Regular.ttf')); total = shots[-1]['end']
    views = []; seen = []
    for i, s in enumerate(shots):
        if i and abs(s['start'] - shots[i - 1]['end']) > 1e-6: raise SystemExit(f'shot {i + 1} does not start where shot {i} ends')
        if s.get('clip'): continue
        if not (s.get('img') or s.get('imgs')): raise SystemExit(f'shot {i + 1} has no picture')
        v = plan_views(s); views += v; seen += sorted({x[2] for x in v})
    if len(seen) != len(set(seen)): raise SystemExit('a picture is used in two shots')
    tmp = tempfile.mkdtemp(); caps = []
    for s in shots:
        if not s.get('say'): continue
        named = {re.sub(r'[^A-Z0-9%]', '', k.upper()) for k in s.get('key', [])}
        for t0, t1, words in chunks(s['say'], *s.get('speech', [s['start'], s['end']])):
            caps.append((t0, t1, caption(font, words, pick_key(words, named))))
    hook = label(font, sp['hook']['text'], 92, KEY, 6, max_w=W - 200, box=True) if sp.get('hook') else None
    stamps = {i: label(font, s['stamp'], 104, WHITE, 11, outline=BLUE) for i, s in enumerate(shots) if s.get('stamp')}
    mark = label(font, sp['mark'], 40, (255, 255, 255, 150), 3) if sp.get('mark') else None
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True); silent = os.path.join(tmp, 'v.mp4')
    enc = subprocess.Popen([FF, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    n = round(total * fps); cur = -1; frames = None; cache = {}
    for f in range(n):
        t = f / fps; i = next(k for k, s in enumerate(shots) if t < s['end'] or k == len(shots) - 1); s = shots[i]
        if i != cur:
            cur = i; frames = clip_frames(root, s, fps, tmp, i) if s.get('clip') else None; cache = {}
        if frames:
            fr = Image.open(frames[min(int((t - s['start']) * fps), len(frames) - 1)]).convert('RGB')
        else:
            v = next((x for x in views if x[0] <= t < x[1]), None) or [x for x in views if x[0] <= t][-1]
            if v[2] not in cache: cache[v[2]] = Image.open(os.path.join(root, v[2])).convert('RGB')
            p = min(max((t - v[0]) / (v[1] - v[0]), 0), 1)
            fr = still_frame(cache[v[2]], v[3], v[4], v[5] + (v[6] - v[5]) * p)
        hooked = hook and t < sp['hook'].get('until', 3)
        if hooked: fr.paste(hook, ((W - hook.width) // 2, 110), hook)
        if i in stamps and t - s['start'] > 0.15:
            st = stamps[i]; fr.paste(st, ((W - st.width) // 2, 400 if hooked else 240), st)
        if mark: fr.paste(mark, ((W - mark.width) // 2, 1560), mark)
        for t0, t1, c in caps:
            if t0 <= t < t1: paste_pop(fr, c, W / 2, CAP_Y, t - t0, fps); break
        enc.stdin.write(fr.tobytes())
    enc.stdin.close()
    if enc.wait() != 0: raise SystemExit('the picture encode failed')
    voice = os.path.join(root, sp['voice']); music = os.path.join(root, sp['music']) if sp.get('music') else None
    cmd = [FF, '-y', '-loglevel', 'error', '-i', silent, '-i', voice]
    if music and os.path.exists(music):
        cmd += ['-stream_loop', '-1', '-i', music, '-filter_complex',
                f'[1:a]aresample=48000,apad,atrim=duration={total:.3f},asplit[vo][key];[2:a]aresample=48000,volume={sp.get("music_db", -24)}dB,'
                f'atrim=duration={total:.3f},afade=t=in:d=0.4,afade=t=out:st={total - 1.5:.3f}:d=1.5[m];'
                f'[m][key]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=350[md];[vo][md]amix=inputs=2:normalize=0:duration=first[a]',
                '-map', '0:v', '-map', '[a]']
    else:
        cmd += ['-filter_complex', f'[1:a]aresample=48000,apad,atrim=duration={total:.3f}[a]', '-map', '0:v', '-map', '[a]']
    subprocess.check_call(cmd + ['-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    print(json.dumps({'ok': True, 'seconds': round(total, 2), 'shots': len(shots), 'pictures': len(set(seen)), 'views': len(views),
                      'seconds_per_view': round(total / max(len(views), 1), 2), 'clips': sum(1 for s in shots if s.get('clip')), 'out': os.path.abspath(out)}))


if __name__ == '__main__':
    main()
