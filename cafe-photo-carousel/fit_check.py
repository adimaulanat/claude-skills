#!/usr/bin/env python3
"""Measure whether a set of cafe photos / video frames suits the "quiet photo dump" carousel (style A).

Usage: python3 fit_check.py OUT_DIR FILE [FILE ...]
  FILE = photo (.jpg/.jpeg/.png/.heic converted first) or video (.mov/.mp4; sampled at 1 fps).
Writes OUT_DIR/fit_contact.jpg (numbered thumbnails) and OUT_DIR/fit_metrics.json, prints a table.
The numbers only cover what code can see (sharpness, exposure, duplicates, count). Subject
coverage (hero shot, exterior, drink, signage) is judged by Claude from the contact sheet.
"""
import sys, os, json, subprocess, glob
import numpy as np
from PIL import Image, ImageOps, ImageDraw

def frames_from_video(path, tmp):
    os.makedirs(tmp, exist_ok=True)
    base = os.path.splitext(os.path.basename(path))[0]
    subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'fps=1', '-q:v', '2',
                    f'{tmp}/{base}_t%03d.jpg'], check=True)
    return sorted(glob.glob(f'{tmp}/{base}_t*.jpg'))

def sharpness(g):  # variance of a 3x3 Laplacian, on a 1080-wide copy
    a = g.astype(np.float32)
    lap = -4*a[1:-1,1:-1] + a[:-2,1:-1] + a[2:,1:-1] + a[1:-1,:-2] + a[1:-1,2:]
    return float(lap.var())

def dhash(im, n=8):
    g = np.asarray(im.convert('L').resize((n+1, n)), dtype=np.int16)
    return (g[:, 1:] > g[:, :-1]).flatten()

def main():
    out, files = sys.argv[1], sys.argv[2:]
    os.makedirs(out, exist_ok=True)
    items = []
    for f in files:
        if f.lower().endswith(('.mov', '.mp4', '.m4v')):
            for fr in frames_from_video(f, os.path.join(out, 'fit_frames')):
                items.append((f, fr))
        else:
            items.append((f, f))
    rows, hashes, thumbs = [], [], []
    for i, (src, p) in enumerate(items, 1):
        im = ImageOps.exif_transpose(Image.open(p)).convert('RGB')
        w, h = im.size
        small = im.resize((1080, int(1080*h/w)))
        g = np.asarray(small.convert('L'))
        hs = dhash(im)
        dup = [r['id'] for r, hh in zip(rows, hashes) if (hs != hh).sum() <= 20]
        rows.append({'id': i, 'source': os.path.basename(src), 'file': p, 'w': w, 'h': h,
                     'aspect': round(w/h, 3), 'sharp': round(sharpness(g)),
                     'mean': round(float(g.mean())), 'clip_hi': round(float((g > 245).mean())*100, 1),
                     'clip_lo': round(float((g < 10).mean())*100, 1), 'near_dup_of': dup})
        hashes.append(hs); thumbs.append(im.resize((200, int(200*h/w))))
    th = max(t.height for t in thumbs); cols = 8
    cs = Image.new('RGB', (cols*210, ((len(thumbs)+cols-1)//cols)*(th+26)), '#111'); d = ImageDraw.Draw(cs)
    for k, t in enumerate(thumbs):
        x, y = (k % cols)*210, (k//cols)*(th+26)
        cs.paste(t, (x, y+22)); d.text((x+3, y+4), f"#{k+1} {rows[k]['source'][:22]}", fill='white')
    cs.save(os.path.join(out, 'fit_contact.jpg'), quality=88)
    json.dump(rows, open(os.path.join(out, 'fit_metrics.json'), 'w'), indent=1)
    print('id  source                 aspect sharp mean hi%  lo%  dup')
    for r in rows:
        flag = ' BLUR' if r['sharp'] < 60 else ''
        flag += ' DARK' if r['mean'] < 60 else ''
        flag += ' BLOWN' if r['clip_hi'] > 25 else ''
        print(f"{r['id']:<3} {r['source'][:22]:<22} {r['aspect']:<6} {r['sharp']:<5} {r['mean']:<4} "
              f"{r['clip_hi']:<4} {r['clip_lo']:<4} {r['near_dup_of'] or ''}{flag}")
    unique = [r for r in rows if not r['near_dup_of'] and r['sharp'] >= 60]
    print(f"\nusable unique shots: {len(unique)} (style A needs >= 6)")

if __name__ == '__main__':
    main()
