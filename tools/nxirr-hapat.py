#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Numëron hapat e një ose më shumë animacioneve dhe i shfaq titujt e tyre – për fushën "hapa" në
data/katalogu.json kur shtohet një animacion i ri (numri shfaqet nën figurë në galeri, p.sh. «13 hapa»).

    python3 tools/nxirr-hapat.py animacione/GD-II-02.html [animacione/ZH-11.html ...]

Nuk ndryshon asnjë fajll. Për shumicën e motorëve kërkon Playwright
(pip install playwright && playwright install chromium), sepse hapat lexohen në shfletues. Motorët që njihen:
  - "fleta-a3"        (GI-III-*, ZH-*): kapitujt në <script id="anim-data">
  - "monge-2d-3d"     (GD-I … GD-IV):   window.__chapters
  - "nderhyrja-2d-3d" (GD-V-*):         lista cap:[…] e pamjes 3D
  - "aksonometria"    (GD-VI-01):       segmentet #segs
"""
import asyncio, json, os, re, sys

RRENJA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

JS_CHAPTERS = r'''
async () => {
  const q = s => document.querySelector(s);
  const txt = s => { const e = q(s); return e ? e.textContent.trim().replace(/\s+/g, ' ') : ''; };
  if (window.__pause) window.__pause();
  const out = [];
  for (const c of (window.__chapters || [])) {
    const caps = [], seen = new Set(); let t = c.start + 0.03, title = '', term = '', stepno = '';
    while (t < c.end - 0.01) {
      window.__seek(t); await new Promise(r => requestAnimationFrame(() => setTimeout(r, 5)));
      if (!title) { title = txt('#captitle'); term = txt('#capterm'); stepno = txt('#stepno'); }
      const ct = txt('#captext'); if (ct && !seen.has(ct)) { seen.add(ct); caps.push(ct); }
      t += 0.4;
    }
    out.push({ titulli: title, termi: term, lloji: (c.kind === '3d' || /3D$/.test(stepno)) ? '3D' : '', fillimi: Math.round(c.start * 100) / 100, tekstet: caps });
  }
  return out;
}'''
JS_SEGS = r'''
async () => {
  const q = s => document.querySelector(s);
  const txt = s => { const e = q(s); return e ? e.textContent.trim().replace(/\s+/g, ' ') : ''; };
  const out = [];
  for (const s of document.querySelectorAll('#segs button, #segs .seg')) {
    s.click(); await new Promise(r => setTimeout(r, 120));
    const tekstet = [txt('#cap-text')];
    if (q('#cap-hand') && !q('#cap-hand').hidden) tekstet.push('Me dorë: ' + txt('#cap-hand span'));
    if (q('#cap-check') && !q('#cap-check').hidden) tekstet.push('Kontroll: ' + txt('#cap-check span'));
    out.push({ titulli: txt('#cap-title'), termi: txt('#cap-phase').replace(txt('#cap-count'), '').trim().replace(/[ ·]+$/, ''), lloji: '', fillimi: null, segmenti: out.length, tekstet: tekstet.filter(Boolean) });
  }
  return out;
}'''

def nga_json(s):
    m = re.search(r'<script type="application/json" id="anim-data">(.*?)</script>', s, re.S)
    d = json.loads(m.group(1))
    chs = d.get('chapters') or d.get('story', {}).get('chapters') or []
    out, t = [], 0.0
    for c in chs:
        out.append({'titulli': c.get('title', ''), 'termi': c.get('term', ''), 'lloji': '', 'fillimi': round(t, 2), 'tekstet': [x[1] for x in c.get('caps', [])]})
        t += float(c.get('dur') or 0)
    return out

def nga_cap(s):
    i = s.rfind('M3.nis('); k = s.find('cap:[', i); depth = 0; j = k + 4
    while True:
        if s[j] == '[': depth += 1
        elif s[j] == ']':
            depth -= 1
            if depth == 0: break
        j += 1
    caps = re.findall(r"'((?:[^'\\]|\\.)*)'", s[k + 5:j])
    return [{'titulli': f'Hapi {i + 1}', 'termi': '', 'lloji': '', 'fillimi': None, 'tekstet': [c]} for i, c in enumerate(caps)]

async def nxirr(path):
    s = open(path, encoding='utf-8').read()
    emri = os.path.splitext(os.path.basename(path))[0]
    if 'id="anim-data"' in s and 'id="captitle"' not in s:
        return emri, {'motori': 'fleta-a3', 'hapat': nga_json(s)}
    if 'M3.nis(' in s:
        return emri, {'motori': 'nderhyrja-2d-3d', 'hapat': nga_cap(s)}
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1280, 'height': 900})
        await pg.goto('file://' + os.path.abspath(path), wait_until='load'); await pg.wait_for_timeout(1500)
        if 'id="segs"' in s:
            motori, hapat = 'aksonometria', await pg.evaluate(JS_SEGS)
        else:
            motori, hapat = ('fleta-a3' if 'id="anim-data"' in s else 'monge-2d-3d'), await pg.evaluate(JS_CHAPTERS)
        await b.close()
    return emri, {'motori': motori, 'hapat': hapat}

async def main(paths):
    for p in paths:
        emri, d = await nxirr(p)
        print(f'{emri}: {len(d["hapat"])} hapa (motori {d["motori"]}) → "hapa": {len(d["hapat"])}')
        for i, h in enumerate(d['hapat'], 1):
            print(f'   {i:2d}. {h["titulli"]}' + (f' – {h["termi"]}' if h.get('termi') else ''))

if __name__ == '__main__':
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    asyncio.run(main(sys.argv[1:]))
