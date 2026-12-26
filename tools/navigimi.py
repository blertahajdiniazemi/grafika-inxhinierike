#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Shiriti i navigimit brenda animacioneve: «← Kthehu te ballina», «← Paraprake: …», «Në vijim: … →».

    python3 tools/navigimi.py              # e vendos navigimin në çdo animacion sipas data/katalogu.json
    python3 tools/navigimi.py --kontrollo  # vetëm kontrollon që navigimi të përputhet me katalogun

Ndryshon VETËM elementin <nav class="nav-anim" …>…</nav> të animacionit (një rresht). Asgjë tjetër në
fajll – vizatimet 2D/3D, hapat, tekstet, kontrollet, ngjyrat, stilet – nuk preket.

 - «← Kthehu te ballina» çon te ../index.html#<ID>: ballina hapet te kartela e po asaj detyre.
 - «← Paraprake» dhe «Në vijim →» çojnë te animacioni i mëparshëm / i radhës brenda të njëjtit grup të
   galerisë (Vizatimi Teknik; Gjeometria Deskriptive), sipas rendit në data/katalogu.json. Detyra e parë e
   grupit nuk ka «Paraprake», e fundit nuk ka «Në vijim».
Ekzekutoje pas shtimit të një animacioni të ri në katalog, që të përditësohen edhe fqinjët e tij.
Animacioni i ri duhet ta ketë elementin <nav class="nav-anim" aria-label="Navigimi"></nav> në vendin ku
do të shfaqet navigimi, si animacionet ekzistuese (bashkë me stilin e tij, <style id="nav-css">).
"""
import html, json, os, re, sys

RRENJA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAV = re.compile(r'<nav class="nav-anim"[^>]*>.*?</nav>', re.S)

def esc(s):
    return html.escape(str(s), quote=True)

def id_i(d):
    return os.path.splitext(os.path.basename(d['animacioni']))[0]

def emertimi(d, pa_emra):
    """Teksti që del mbi butonat: «III.4 – Trupi makinerik»; te grupi me "pa_emra": true (Gjeometria Deskriptive) vetëm «VII.2»."""
    return d["numri"] if pa_emra or not d["emri"] else f'{d["numri"]} – {d["emri"]}'

def navigimi(d, para, pas, pa_emra=False):
    s = f'<nav class="nav-anim" aria-label="Navigimi"><a class="kthehu" href="../index.html#{esc(id_i(d))}">← Kthehu te ballina</a>'
    fqinjet = ''
    if para:
        fqinjet += (f'<a class="paraprak" href="{esc(os.path.basename(para["animacioni"]))}" title="Detyra paraprake: {esc(emertimi(para, pa_emra))}">'
                    f'← Paraprake: {esc(para["numri"])}</a>')
    if pas:
        fqinjet += (f'<a class="tjetri" href="{esc(os.path.basename(pas["animacioni"]))}" title="Detyra në vijim: {esc(emertimi(pas, pa_emra))}">'
                    f'Në vijim: {esc(pas["numri"])} →</a>')
    if fqinjet:   # «Paraprake» dhe «Në vijim» qëndrojnë bashkë, djathtas (edhe kur shiriti thyhet në telefon)
        s += f'<span class="fqinjet" style="margin-left:auto;display:flex;flex-wrap:wrap;justify-content:flex-end;gap:8px">{fqinjet}</span>'
    return s + '</nav>'

def te_pritshme():
    kat = json.load(open(os.path.join(RRENJA, 'data', 'katalogu.json'), encoding='utf-8'))
    dalja = {}
    for k in kat['kategorite']:
        grupi = [d for nj in k['njesite'] for d in nj['detyrat']]
        for i, d in enumerate(grupi):
            para = grupi[i - 1] if i > 0 else None
            pas = grupi[i + 1] if i + 1 < len(grupi) else None
            dalja[d['animacioni']] = navigimi(d, para, pas, k.get('pa_emra'))
    return dalja

def main():
    vetem_kontroll = '--kontrollo' in sys.argv
    gabime, ndryshuar = [], 0
    for rel, nav in te_pritshme().items():
        path = os.path.join(RRENJA, rel)
        if not os.path.exists(path): gabime.append(f'{rel}: mungon'); continue
        with open(path, encoding='utf-8', newline='') as f: s = f.read()      # newline='': rreshtat mbeten siç janë (LF/CRLF)
        gjetur = NAV.findall(s)
        if len(gjetur) != 1:
            gabime.append(f'{rel}: pritej saktësisht një <nav class="nav-anim">, u gjetën {len(gjetur)}'); continue
        if gjetur[0] == nav: continue
        if vetem_kontroll: gabime.append(f'{rel}: navigimi nuk përputhet me katalogun (ekzekuto: python3 tools/navigimi.py)'); continue
        s2 = s.replace(gjetur[0], nav, 1)
        assert NAV.sub('', s2) == NAV.sub('', s)          # jashtë elementit <nav> asgjë nuk ndryshon
        with open(path, 'w', encoding='utf-8', newline='') as f: f.write(s2)  # edhe në Windows: asnjë ndryshim i fundeve të rreshtave
        ndryshuar += 1
    for g in gabime: print('GABIM:', g)
    if vetem_kontroll: print('Navigimi i animacioneve: ' + ('në rregull.' if not gabime else f'{len(gabime)} gabime.'))
    else: print(f'Navigimi u përditësua në {ndryshuar} animacione.' + (f' {len(gabime)} gabime.' if gabime else ''))
    sys.exit(1 if gabime else 0)

if __name__ == '__main__':
    main()
