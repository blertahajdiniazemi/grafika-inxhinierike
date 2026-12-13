#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kontrolli statik i webfaqes (pa shfletues, vetëm biblioteka standarde, Python 3.8+):

    python3 tools/kontrollo.py

 - çdo lidhje relative (href/src) në çdo fajll HTML – ballina, animacionet, ridrejtimet – duhet të çojë te
   një skedar ekzistues, me shkronjat e sakta (GitHub Pages i dallon shkronjat e mëdha/vogla); kur lidhja ka
   #emër (p.sh. ../index.html#GI-III-05), ai element duhet të ekzistojë në faqen e synuar;
 - nuk lejohen shtigje absolute lokale (file://, C:\\, /Users/...) ose shtigje që fillojnë me "/";
 - çdo detyrë e katalogut duhet ta ketë animacionin dhe miniaturën;
 - çdo kartelë e galerisë së ballinës duhet të çojë DREJTPËRDREJT te animacioni i detyrës, në rendin e
   katalogut, dhe ballina nuk duhet të ngulisë animacione (iframe).
Kthen kodin 1 nëse gjen gabime.
"""
import os, re, sys, json, urllib.parse

RRENJA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RRENJA)

HTML = []
for dp, dn, fn in os.walk('.'):
    dn[:] = [d for d in dn if not d.startswith('.') and d not in ('node_modules', 'tools')]
    for f in fn:
        if f.endswith('.html'): HTML.append(os.path.normpath(os.path.join(dp, f)))
HTML.sort()

ATTR = re.compile(r'''(?:href|src|poster|action)\s*=\s*["']([^"']+)["']''', re.I)
gabime, paralajmerime = [], []
nga_ballina = set()
_ids = {}

def ekziston_me_shkronja(path):
    """True nëse skedari ekziston edhe me madhësinë e saktë të shkronjave (si në Linux/GitHub Pages)."""
    if not os.path.exists(path): return False
    d, f = os.path.split(path)
    try: return f in os.listdir(d or '.')
    except OSError: return False

def ids(path):
    if path not in _ids:
        _ids[path] = set(re.findall(r'\sid="([^"]+)"', open(path, encoding='utf-8', errors='replace').read()))
    return _ids[path]

for faqja in HTML:
    s = open(faqja, encoding='utf-8', errors='replace').read()
    baza = os.path.dirname(faqja)
    for m in ATTR.finditer(s):
        u = m.group(1).strip()
        if not u or u.startswith(('#', 'mailto:', 'tel:', 'data:', 'javascript:', 'about:')): continue
        if re.match(r'^[a-z]+:', u):
            if u.startswith('file:') or re.match(r'^[A-Za-z]:\\\\', u): gabime.append(f'{faqja}: shteg lokal absolut {u}')
            continue
        if u.startswith('/'):
            gabime.append(f'{faqja}: shteg absolut nga rrënja "{u}" (nuk punon në nënadresë të GitHub Pages)'); continue
        pa_fragment, _, fragmenti = u.partition('#')
        p = urllib.parse.unquote(pa_fragment.split('?')[0])
        if not p: continue
        cak = os.path.normpath(os.path.join(baza, p))
        if cak.startswith('..'): gabime.append(f'{faqja}: lidhja del jashtë repozitorit: {u}'); continue
        if not ekziston_me_shkronja(cak): gabime.append(f'{faqja}: nuk ekziston {u} → {cak}'); continue
        if fragmenti and cak.endswith('.html') and urllib.parse.unquote(fragmenti) not in ids(cak):
            gabime.append(f'{faqja}: {cak} nuk ka element me id="{fragmenti}" ({u})')
        if faqja == 'index.html' and cak.startswith('animacione' + os.sep): nga_ballina.add(cak)

# katalogu
kat = None
try:
    kat = json.load(open('data/katalogu.json', encoding='utf-8'))
    for k in kat['kategorite']:
        for nj in k['njesite']:
            for d in nj['detyrat']:
                for f in ('animacioni', 'miniatura'):
                    if not d.get(f): gabime.append(f'katalogu {d.get("numri")}: mungon fusha {f}')
                    elif not ekziston_me_shkronja(d[f]): gabime.append(f'katalogu {d["numri"]}: mungon skedari {d[f]}')
except Exception as e:
    gabime.append(f'katalogu: {e}')

# ballina: lidhjet direkte të galerisë
galeria = []
try:
    ballina = open('index.html', encoding='utf-8').read()
    galeria = re.findall(r'<li id="([^"]+)"><a href="([^"]+)"><img class="mini"', ballina)
    pritet = [d['animacioni'] for k in kat['kategorite'] for nj in k['njesite'] for d in nj['detyrat']]
    if [h for _, h in galeria] != pritet:
        gabime.append(f'ballina: {len(galeria)} lidhje në galeri, por katalogu ka {len(pritet)} animacione – ose rendi/adresat nuk përputhen (ekzekuto tools/build.py)')
    for i, h in galeria:
        if not h.startswith('animacione/'): gabime.append(f'ballina: kartela nuk çon te një animacion: {h}')
        elif os.path.splitext(os.path.basename(h))[0] != i: gabime.append(f'ballina: kartela {i} çon te {h}')
    if '<iframe' in ballina: gabime.append('ballina: nuk duhet të përmbajë iframe')
except Exception as e:
    gabime.append(f'ballina: {e}')

for f in sorted(os.listdir('animacione')):
    if f.endswith('.html') and os.path.join('animacione', f) not in nga_ballina:
        paralajmerime.append(f'animacione/{f} nuk ka kartelë në galerinë e ballinës')

print(f'{len(HTML)} fajlla HTML u kontrolluan; {len(galeria)} kartela të galerisë me lidhje direkte te animacionet.')
for p in paralajmerime: print('PARALAJMËRIM:', p)
for g in gabime: print('GABIM:', g)
print('Pa gabime.' if not gabime else f'{len(gabime)} gabime.')
sys.exit(1 if gabime else 0)
