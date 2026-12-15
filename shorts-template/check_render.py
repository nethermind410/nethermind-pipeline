#!/usr/bin/env python3
"""The check every finished Short passes before it posts (Courtney, 6 Dec: "what are we doing to make sure that's going
to stay consistent now? What's the check?").

    python3 shorts-template/check_render.py <render.mp4> [--beat 1.6]

Pulls one frame from the middle of every beat (a handful of stills, no re-render).

MACHINE CHECKS (fail the Short on their own; tested on 6 Dec against the posted Ninku Short and 131 clean frames):
  1. the video is not 1080 x 1920;
  2. two different lines show the same picture (or a re-crop of it).

EYE CHECKS (Claude, on the beat sheet this writes, every beat, before the slot). Tested 6 Dec: automatic box and
halftone detectors got 2 to 52 of 131 clean frames wrong, so these are judged by eye, never skipped:
  3. the words sit clear of every face and of the character the line names;
  4. the picture fills the frame: no box, no white or black bars, no small picture on a blurred copy of itself;
  5. the picture is sharp at phone size, not soft or blocky;
  6. the two-tone halftone dots show.
The result goes in the group chat as one line per beat (PASS or the fault) before the slot. Nothing posts without it.
"""
import json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image


def frames(mp4, beat):
    info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                      "stream=width,height:format=duration", "-of", "json", mp4],
                                     capture_output=True, text=True, check=True).stdout)
    w, h = info["streams"][0]["width"], info["streams"][0]["height"]; dur = float(info["format"]["duration"])
    tmp = tempfile.mkdtemp(); out = []
    t = beat / 2
    while t < dur - 0.1:
        p = os.path.join(tmp, f"b{len(out):02d}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", mp4, "-frames:v", "1", p], check=True)
        out.append((t, Image.open(p).convert("RGB")))
        t += beat
    return (w, h), out


def dhash(img, n=16):
    g = np.asarray(img.convert("L").resize((n + 1, n)), dtype=np.int16)
    return (g[:, 1:] > g[:, :-1]).ravel()


def main():
    mp4 = sys.argv[1]; beat = float(sys.argv[sys.argv.index("--beat") + 1]) if "--beat" in sys.argv else 1.6
    (w, h), fr = frames(mp4, beat)
    fails = []
    if (w, h) != (1080, 1920):
        fails.append(f"video is {w}x{h}, must be 1080x1920")
    hashes = [dhash(im) for _, im in fr]
    # the two shots of one line share a picture by design (wide, then punch-in): compare beats two or more apart
    for a in range(len(hashes)):
        for b in range(a + 2, len(hashes)):
            if int((hashes[a] != hashes[b]).sum()) < 30:
                fails.append(f"beats {a + 1} and {b + 1} ({fr[a][0]:.1f}s, {fr[b][0]:.1f}s): the same picture used twice")
    sheet = Image.new("RGB", (270 * len(fr) + 10 * (len(fr) - 1), 480), "white")
    for i, (_, im) in enumerate(fr):
        sheet.paste(im.resize((270, 480)), (i * 280, 0))
    out = os.path.splitext(mp4)[0] + "-beats.jpg"; sheet.save(out, quality=85)
    print(("MACHINE CHECK FAIL\n- " + "\n- ".join(fails)) if fails else f"MACHINE CHECK PASS ({len(fr)} beats)")
    print(f"EYE CHECK NEXT, every beat on {out}: words clear of every face; full frame, no box or bars; sharp; dots show")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
