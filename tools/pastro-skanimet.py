#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Përgatit miniaturën e galerisë nga një faqe e skanuar/fotografuar e librit (opsional).

    python3 tools/pastro-skanimet.py faqja.jpg --emrat ii-04 --dalja libri/GD/thumb
    python3 tools/pastro-skanimet.py --pdf libri.pdf --emrat i-01 i-02 … --dalja libri/GD/thumb   # kërkon `pdfimages`

Për çdo faqe:
  1. gjen kornizën drejtkëndëshe të fletës dhe e drejton faqen (korrigjim perspektive);
  2. heq hijen dhe ngjyrën e letrës – vijat mbeten të zeza, letra e bardhë;
  3. mbulon me të bardhë tabelën e emrit/indeksit në këndin e poshtëm të djathtë (të dhëna personale)
     – zona e kërkimit jepet me --blloku LARTËSIA GJERËSIA (pjesë e faqes, p.sh. 0.14 0.62);
  4. veçon vizatimin nga teksti i formulimit (kur dallohet si bllok më vete), pret margjinat dhe ruan
     <dalja>/<emri>.jpg – miniaturën 480 px që përdor galeria (fusha "miniatura" e katalogut).
Opsione: --rrotullo 90|180|270, --pa-ndarje (miniatura nga faqja e plotë), --emrat (emrat e skedarëve).
Kërkon: pip install opencv-python numpy
Shiko gjithmonë rezultatin me sy (tabela me të dhëna personale duhet të jetë hequr) para se ta vendosësh në repozitor.
"""
import argparse, os, subprocess, sys, tempfile, glob

try:
    import cv2, numpy as np
except ImportError:
    sys.exit('Duhet: pip install opencv-python numpy')

def gjej_kornizen(gray):
    H, W = gray.shape
    th = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 61, 10)
    th = cv2.morphologyEx(th, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7)))
    cnts, _ = cv2.findContours(th, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    best = None
    for c in cnts:
        a = cv2.contourArea(c)
        if a < 0.3 * W * H: continue
        ap = cv2.approxPolyDP(c, 0.02 * cv2.arcLength(c, True), True)
        if len(ap) == 4 and (best is None or a > best[0]): best = (a, ap.reshape(4, 2).astype(float))
    if best is None: return None
    pts = best[1]; s = pts.sum(1); d = np.diff(pts, axis=1).ravel()
    tl, br, tr, bl = pts[np.argmin(s)], pts[np.argmax(s)], pts[np.argmin(d)], pts[np.argmax(d)]
    w = (np.linalg.norm(tr - tl) + np.linalg.norm(br - bl)) / 2; h = (np.linalg.norm(bl - tl) + np.linalg.norm(br - tr)) / 2
    return np.array([tl, tr, br, bl], dtype=np.float32), int(w), int(h)

def drejto(gray):
    k = gjej_kornizen(gray)
    if not k: return gray
    quad, w, h = k
    M = cv2.getPerspectiveTransform(quad, np.array([[0, 0], [w, 0], [w, h], [0, h]], dtype=np.float32))
    return cv2.warpPerspective(gray, M, (w, h), flags=cv2.INTER_CUBIC, borderValue=255)[6:-6, 6:-6]

def pastro(gray):
    bg = cv2.GaussianBlur(gray, (0, 0), 30)
    norm = cv2.divide(gray, bg, scale=255)
    lut = np.clip((np.arange(256).astype(np.float32) - 120) * (255.0 / 128), 0, 255).astype(np.uint8)
    return cv2.LUT(norm, lut)

def maska(g): return (g < 150).astype(np.uint8)

def hiq_skajet(g, band=90, frac=0.2, pad=12):
    m = maska(g); H, W = m.shape; rf = m.sum(1) / W; cf = m.sum(0) / H
    top = max([y + 1 for y in range(min(band, H)) if rf[y] > frac] or [0])
    bot = min([y for y in range(H - 1, max(H - band, 0), -1) if rf[y] > frac] or [H])
    left = max([x + 1 for x in range(min(band, W)) if cf[x] > frac] or [0])
    right = min([x for x in range(W - 1, max(W - band, 0), -1) if cf[x] > frac] or [W])
    return g[top + pad:bot - pad, left + pad:right - pad]

def hiq_bllokun(g, lart=0.14, gjere=0.62):
    """mbulon me të bardhë tabelën e titullit në këndin e poshtëm të djathtë"""
    H, W = g.shape; m = maska(g); y0 = int(H * (1 - lart)); x0 = int(W * (1 - gjere))
    reg = m[y0:, x0:]; rows = np.where(reg.sum(1) / reg.shape[1] > 0.35)[0]
    if not len(rows): return g, None
    top = y0 + rows[0]; sub = m[top:, x0:]; cols = np.where(sub.sum(0) / max(1, sub.shape[0]) > 0.5)[0]
    left = x0 + cols[0] if len(cols) else x0
    g[top - 6:, left - 6:] = 255
    return g, (int(left), int(top))

def prit(g, pad=28):
    m = maska(g); r = np.where(m.sum(1) > 3)[0]; c = np.where(m.sum(0) > 3)[0]
    if not len(r): return g
    return g[max(0, r[0] - pad):min(g.shape[0], r[-1] + pad), max(0, c[0] - pad):min(g.shape[1], c[-1] + pad)]

def nda_figuren(g, top_frac=0.42):
    """kthen vizatimin pa bllokun e tekstit sipër tij (boshllëku më i gjatë në 42 % e sipërme)"""
    H, W = g.shape; m = maska(g); mx = int(W * 0.03)
    empty = m[:, mx:W - mx].sum(1) < 2; nz = np.where(~empty)[0]
    if not len(nz): return g
    lim = int(H * top_frac); runs = []; i = nz[0]
    while i < lim:
        if empty[i]:
            j = i
            while j < lim and empty[j]: j += 1
            runs.append((j - i, i, j)); i = j
        else: i += 1
    if not runs: return g
    L, a, b = max(runs)
    return g[b - 14:, :] if L >= int(0.012 * H) else g

def ruaj(path, g, maxw, q=82):
    H, W = g.shape; s = min(1.0, maxw / max(W, H))
    if s < 1: g = cv2.resize(g, (int(W * s), int(H * s)), interpolation=cv2.INTER_AREA)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    cv2.imwrite(path, g, [cv2.IMWRITE_JPEG_QUALITY, q, cv2.IMWRITE_JPEG_PROGRESSIVE, 1])

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('faqet', nargs='*', help='skedarë imazhesh (jpg/png) në rendin e dëshiruar')
    ap.add_argument('--pdf', help='PDF i skanuar; nxirren imazhet e të gjitha faqeve me pdfimages')
    ap.add_argument('--dalja', required=True, help='dosja e miniaturave, p.sh. libri/GD/thumb')
    ap.add_argument('--emrat', nargs='*', default=[], help='emrat e skedarëve të daljes, p.sh. i-01 i-02 …')
    ap.add_argument('--rrotullo', type=int, default=0, choices=[0, 90, 180, 270], help='rrotullimi në drejtim të akrepave')
    ap.add_argument('--blloku', nargs=2, type=float, default=[0.14, 0.62], metavar=('LART', 'GJERE'), help='zona e tabelës së titullit (pjesë e faqes)')
    ap.add_argument('--pa-ndarje', action='store_true', help='mos e nda tekstin nga vizatimi (miniatura nga faqja e plotë)')
    a = ap.parse_args()
    faqet = list(a.faqet)
    if a.pdf:
        tmp = tempfile.mkdtemp()
        subprocess.run(['pdfimages', '-png', a.pdf, os.path.join(tmp, 'f')], check=True)
        faqet += sorted(glob.glob(os.path.join(tmp, 'f-*.png')))
    if not faqet: ap.error('jep skedarë imazhesh ose --pdf')
    for i, f in enumerate(faqet):
        emri = a.emrat[i] if i < len(a.emrat) else f'faqe-{i + 1:02d}'
        img = cv2.imread(f)
        if img is None: print('nuk lexohet:', f); continue
        if a.rrotullo: img = cv2.rotate(img, {90: cv2.ROTATE_90_CLOCKWISE, 180: cv2.ROTATE_180, 270: cv2.ROTATE_90_COUNTERCLOCKWISE}[a.rrotullo])
        g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        g = hiq_skajet(pastro(drejto(g)))
        g, blloku = hiq_bllokun(g, *a.blloku)
        g = prit(g)
        fig = prit(g if a.pa_ndarje else nda_figuren(g))
        ruaj(os.path.join(a.dalja, emri + '.jpg'), fig, 480, 78)
        print(f'{emri}: miniatura nga vizatimi {fig.shape[1]}×{fig.shape[0]}, blloku i titullit {"hequr" if blloku else "NUK u gjet – kontrollo me sy"}')

if __name__ == '__main__':
    main()
