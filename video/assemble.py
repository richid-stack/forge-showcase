"""Frames from Kaggle -> the finished film: title drawing, captions, crossfades, credits.
usage: python assemble.py frames_dir storyboard.json drawing.png out.mp4
A shot that was cut short holds the last frame it has, so a partial render still gives a whole film."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

frames_dir, board_path, drawing_path, out = sys.argv[1:5]
BOARD = json.load(open(board_path))
W, H, FPS = 1920, 1080, BOARD["fps"]


def font(weight, size):
    for p in ("/usr/share/fonts/opentype/inter/Inter-%s.otf" % weight,
              "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if weight == "SemiBold" else "")):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def title():
    im = Image.open(drawing_path).convert("RGB").crop((690, 315, 2710, 2244))
    h = 1010
    w = round(im.width * h / im.height)
    c = Image.new("RGB", (W, H), "white")
    c.paste(im.resize((w, h), Image.LANCZOS), (W - w - 70, 35))
    d = ImageDraw.Draw(c)
    d.text((110, 420), "Meridian", font=font("SemiBold", 112), fill=(20, 22, 26))
    d.text((110, 540), "Block", font=font("SemiBold", 112), fill=(20, 22, 26))
    d.text((114, 710), "South elevation, from the building model", font=font("Regular", 30), fill=(95, 100, 108))
    return c


def credits():
    c = Image.new("RGB", (W, H), (13, 15, 18))
    d = ImageDraw.Draw(c)

    def mid(y, text, f, col):
        d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=col)
    mid(330, "Meridian Block", font("SemiBold", 96), (245, 245, 242))
    mid(470, "Educational preliminary design. Not for construction.", font("Regular", 36), (190, 193, 198))
    mid(820, "Powered by Poly Haven (CC0).  People: Microsoft Rocketbox (MIT).", font("Regular", 26), (150, 154, 160))
    mid(862, "Car: CarConcept by Eric Chadwick, © 2024 Darmstadt Graphics Group GmbH, CC BY 4.0, modified.", font("Regular", 26), (150, 154, 160))
    return c


def caption(head, sub):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    a = Image.new("L", (1, H), 0)
    for y in range(760, H):
        a.putpixel((0, y), int(170 * ((y - 760) / 320) ** 1.3))
    o.putalpha(a.resize((W, H)))
    d = ImageDraw.Draw(o)
    d.text((96, 918), head, font=font("SemiBold", 48), fill=(255, 255, 255, 255))
    d.text((98, 984), sub, font=font("Regular", 29), fill=(228, 230, 233, 255))
    return o


class Still:
    def __init__(self, image, seconds):
        self.n, self.image = round(seconds * FPS), image

    def frame(self, i):
        return self.image


class Shot:
    def __init__(self, s):
        folder = os.path.join(frames_dir, s["name"])
        have = sorted(int(f[1:5]) for f in os.listdir(folder) if f.endswith(".jpg")) if os.path.isdir(folder) else []
        self.n = max(2, round(s["seconds"] * FPS))
        self.paths = []
        last = 0
        for i in range(self.n):
            while last + 1 < len(have) and have[last + 1] <= i:
                last += 1
            self.paths.append(os.path.join(folder, "f%04d.jpg" % have[last]) if have else None)
        self.over = caption(*s["caption"])
        self.cache = ("", None)

    def frame(self, i):
        p = self.paths[i]
        if p != self.cache[0]:
            im = Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS) if p else Image.new("RGB", (W, H))
            self.cache = (p, im)
        fr = self.cache[1].copy()
        a = min(1, max(0, (i - XN) / 15), max(0, (self.n - XN - i) / 15))
        if a > 0:
            fr.paste(self.over, (0, 0), self.over.getchannel("A").point(lambda v: int(v * a)))
        return fr


XN = round(0.5 * FPS)
parts = [Still(title(), 4.0)] + [Shot(s) for s in BOARD["shots"]] + [Still(credits(), 3.5)]
start = [0]
for p in parts[:-1]:
    start.append(start[-1] + p.n - XN)
total = start[-1] + parts[-1].n

enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                        "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709,format=yuv420p", "-c:v", "libx264", "-crf", "19",
                        "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                        "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for f in range(total):
    act = [k for k in range(len(parts)) if start[k] <= f < start[k] + parts[k].n]
    fr = parts[act[0]].frame(f - start[act[0]])
    if len(act) > 1:
        k = act[1]
        fr = Image.blend(fr, parts[k].frame(f - start[k]), (f - start[k] + 1) / (XN + 1))
    enc.stdin.write(fr.tobytes())
enc.stdin.close()
if enc.wait():
    sys.exit(1)
print("film", total, "frames", round(total / FPS, 1), "s")
