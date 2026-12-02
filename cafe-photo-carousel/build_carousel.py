#!/usr/bin/env python3
"""Render a style-A ("quiet photo dump") cafe carousel from a JSON plan.

Usage: python3 build_carousel.py plan.json
plan.json:
{
  "out": "out/slideshow-<slug>",          # folder for slide-NN.jpg + contact.jpg
  "font": "fonts/TikTokSans-SemiBold.ttf", # TikTok Sans 600 (Google Fonts, OFL)
  "size": [1080, 1920],                    # TikTok 9:16; use [1080, 1440] for IG 3:4
  "grade": "warm-film",                    # or "none"
  "slides": [
    {"src": "photos/a.jpg", "xf": 0.55, "text": "coffee shop cozy di bandung", "y": "auto", "y_range": [0.36, 0.55]},
    {"src": "clips/b.mov", "t": [5.5, 8.5], "pin": "nama cafe"},       # sharpest frame in 5.5-8.5 s
    {"src": "photos/c.jpg", "blur": [[0, 410, 985, 1770]]}            # blur boxes in SOURCE pixels
  ]
}
Per slide: src (photo or video), t (video window, picks the sharpest frame at 10 fps), xf (0..1 horizontal
crop anchor), yf (0..1 vertical anchor, default 0.5), text OR pin (pin adds a red location marker),
y ("auto" = darkest calm band in y_range, or a fraction of height), size (font px, default 36),
blur (boxes [x0,y0,x1,y1] in source pixels, e.g. a laptop screen or a document).
"""
import sys, os, json, subprocess, tempfile, glob
import numpy as np
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter

def grade_warm_film(im):
    a = np.asarray(im.convert('RGB')).astype(np.float32)/255
    lum = a @ [0.299, 0.587, 0.114]
    a = lum[..., None] + (a - lum[..., None])*0.74                       # -26% saturation
    m = np.clip((a[..., 1] - np.maximum(a[..., 0], a[..., 2]))*6, 0, 1)[..., None]
    a = a*(1 - m*0.4) + lum[..., None]*m*0.4                              # mute greens
    a = 0.86*a + 0.07                                                     # lift blacks, soften whites
    a[..., 0] *= 1.08; a[..., 2] *= 0.89                                  # warm
    a += np.clip(1 - lum*2, 0, 1)[..., None]*np.array([-0.015, 0.012, 0.035])  # teal shadows
    a -= np.clip(lum*2 - 1.2, 0, 1)[..., None]*0.06                       # tame blown highlights
    a = np.clip(a + np.random.default_rng(1).normal(0, 0.012, a.shape[:2])[..., None], 0, 1)  # grain
    return Image.fromarray((a*255).astype(np.uint8))

def sharpest_frame(path, t0, t1):
    tmp = tempfile.mkdtemp()
    subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-to', str(t1), '-i', path, '-vf', 'fps=10',
                    '-q:v', '2', f'{tmp}/f_%03d.jpg'], check=True)
    best = None
    for f in sorted(glob.glob(f'{tmp}/f_*.jpg')):
        g = np.asarray(Image.open(f).convert('L')).astype(np.float32)
        s = (-4*g[1:-1,1:-1] + g[:-2,1:-1] + g[2:,1:-1] + g[1:-1,:-2] + g[1:-1,2:]).var()
        if best is None or s > best[0]: best = (s, f)
    return Image.open(best[1]).convert('RGB'), best[1]

def load(s):
    if s['src'].lower().endswith(('.mov', '.mp4', '.m4v')):
        t = s.get('t', [0, 3]); im, f = sharpest_frame(s['src'], *t); s['_frame'] = f; return im
    return ImageOps.exif_transpose(Image.open(s['src'])).convert('RGB')

def fit(im, W, H, xf=0.5, yf=0.5):
    w, h = im.size; r = W/H
    if w/h > r: cw = int(h*r); x0 = int((w-cw)*xf); im = im.crop((x0, 0, x0+cw, h))
    else: ch = int(w/r); y0 = int((h-ch)*yf); im = im.crop((0, y0, w, y0+ch))
    return im.resize((W, H), Image.LANCZOS)

def best_y(im, W, H, tw, lo, hi):
    a = np.asarray(im.convert('L')).astype(np.float32)
    x0, x1 = max(0, int(W/2 - tw/2 - 20)), min(W, int(W/2 + tw/2 + 20)); best = None
    for yf in np.arange(lo, hi, 0.01):
        y = int(H*yf); band = a[y-30:y+30, x0:x1]; score = band.mean() + 0.5*band.std()
        if best is None or score < best[0]: best = (score, float(yf))
    return best[1]

def draw_text(im, s, font, W, H):
    txt = s.get('text') or s.get('pin'); pin = 'pin' in s; size = s.get('size', 36)
    f = ImageFont.truetype(font, size); tw = f.getlength(txt) + (size if pin else 0)
    y = s.get('y', 'auto')
    if y == 'auto': y = best_y(im, W, H, tw, *s.get('y_range', [0.32, 0.62]))
    s['_y'] = round(y, 3)
    im = im.convert('RGBA'); lay = Image.new('RGBA', im.size); d = ImageDraw.Draw(lay)
    yy = int(H*y); x = int(W/2 - tw/2)
    if pin:
        r = int(size*0.35); cx = x + r; cy = yy - int(size*0.12)
        d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=(226, 43, 43))
        d.polygon([(cx-r*0.7, cy+r*0.5), (cx+r*0.7, cy+r*0.5), (cx, cy+r*1.9)], fill=(226, 43, 43))
        d.ellipse((cx-r*0.35, cy-r*0.35, cx+r*0.35, cy+r*0.35), fill='white'); x += size
    d.text((x, yy), txt, font=f, fill='white', anchor='lm')
    a = lay.split()[3]
    for blur, k in ((10, 0.55), (3, 0.6)):                                 # soft two-layer shadow
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v*k)))
        im.alpha_composite(sh)
    im.alpha_composite(lay); return im.convert('RGB')

def main():
    plan = json.load(open(sys.argv[1])); base = os.path.dirname(os.path.abspath(sys.argv[1]))
    os.chdir(base); W, H = plan.get('size', [1080, 1920]); out = plan['out']; os.makedirs(out, exist_ok=True)
    done = []
    for i, s in enumerate(plan['slides'], 1):
        im = load(s)
        for b in s.get('blur', []): im.paste(im.crop(tuple(b)).filter(ImageFilter.GaussianBlur(28)), tuple(b[:2]))
        im = fit(im, W, H, s.get('xf', 0.5), s.get('yf', 0.5))
        if plan.get('grade', 'warm-film') == 'warm-film': im = grade_warm_film(im)
        if s.get('text') or s.get('pin'): im = draw_text(im, s, plan['font'], W, H)
        im.save(f'{out}/slide-{i:02d}.jpg', quality=92); done.append(im)
        print(i, s['src'], s.get('_frame', ''), 'y=' + str(s.get('_y', '')))
    tw, th = 270, int(270*H/W)
    cs = Image.new('RGB', (len(done)*(tw+10)+10, th+20), '#111')
    for i, im in enumerate(done): cs.paste(im.resize((tw, th)), (10 + i*(tw+10), 10))
    cs.save(f'{out}/contact.jpg', quality=90)

if __name__ == '__main__':
    main()
