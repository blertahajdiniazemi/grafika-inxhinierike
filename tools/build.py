#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gjeneratori i ballinës së webfaqes "Grafika Inxhinierike".

    python3 tools/build.py          # gjeneron index.html (galeria) dhe ridrejtimet e adresave të vjetra
    python3 tools/build.py --check  # vetëm kontrollon data/katalogu.json (nuk shkruan asgjë)

Ballina është galeria e figurave të detyrave në dy grupe – Vizatimi Teknik dhe Gjeometria Deskriptive
(detyrat e librit të dytë dhe materialet e ligjëratave) – një grup për çdo kategori të katalogut.
Çdo kartelë hap DREJTPËRDREJT animacionin origjinal (animacione/<ID>.html) – nuk ka faqe ndërmjetëse.
Burimi i vetëm i të dhënave është data/katalogu.json. Navigimi brenda animacioneve
(«← Kthehu te ballina», «← Paraprake», «Në vijim →») vendoset me tools/navigimi.py.

Ridrejtimet ("ridrejtimet" në katalog) janë faqe të vogla që i çojnë adresat e vjetra të webfaqes,
p.sh. grafika-inxhinierike/iii-01.html, drejt animacionit, që lidhjet e ruajtura më parë të mos prishen.

Python 3.8 ose më i ri, vetëm biblioteka standarde.
"""
import html, json, os, posixpath, sys

RRENJA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RRENJA)

KATALOGU = json.load(open('data/katalogu.json', encoding='utf-8'))
LENDA = KATALOGU['lenda']
KATEGORITE = KATALOGU['kategorite']
RIDREJTIMET = KATALOGU.get('ridrejtimet', {})

def esc(s):
    return html.escape(str(s if s is not None else ''), quote=True)

def id_i(d):
    """ID-ja e animacionit (p.sh. GI-III-01): edhe emri i kartelës në ballinë, ku kthehet «← Kthehu te ballina»."""
    return posixpath.splitext(posixpath.basename(d['animacioni']))[0]

def detyrat(kat):
    return [d for nj in kat['njesite'] for d in nj['detyrat']]

# --------------------------------------------------------------------------- kontrolli
def kontrollo():
    gabime, pare = [], set()
    for k in KATEGORITE:
        for f in ('id', 'emri', 'burimet', 'njesite'):
            if f not in k: gabime.append(f'kategoria {k.get("id", "?")}: mungon fusha "{f}"')
        if not isinstance(k.get('burimet', []), list): gabime.append(f'kategoria {k.get("id", "?")}: "burimet" duhet të jetë listë')
        for nj in k.get('njesite', []):
            if 'emri' not in nj: gabime.append(f'kategoria {k.get("id", "?")}: një njësi pa fushën "emri"')
            for d in nj.get('detyrat', []):
                emri = f'{k.get("id")} {d.get("numri", "?")}'
                for f in ('numri', 'emri', 'miniatura', 'animacioni', 'hapa'):
                    if f not in d: gabime.append(f'{emri}: mungon fusha "{f}"')
                if 'animacioni' in d:
                    if d['animacioni'] in pare: gabime.append(f'{emri}: animacioni {d["animacioni"]} përsëritet')
                    pare.add(d['animacioni'])
                for f in ('miniatura', 'animacioni'):
                    if d.get(f) and not os.path.exists(d[f]): gabime.append(f'{emri}: mungon skedari {d[f]}')
    for nga, te in RIDREJTIMET.items():
        if not os.path.exists(te.split('#')[0]): gabime.append(f'ridrejtimi {nga}: nuk ekziston caku {te}')
    return gabime

# --------------------------------------------------------------------------- ballina
LOGO_SVG = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="1.5" y="1.5" width="29" height="29" fill="var(--paper)" stroke="currentColor" stroke-width="2"/>'
            '<path d="M8 24 L8 8 L24 24 Z" fill="none" stroke="var(--proj)" stroke-width="2" stroke-linejoin="round"/><path d="M12 24 L12 16 L20 24" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>')

def analytics():
    gid = LENDA.get('analytics_id')
    if not gid: return ''
    return (f'<!-- Google Analytics (GA4) -->\n<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script>\n'
            '<script>\n  window.dataLayer = window.dataLayer || [];\n  function gtag(){dataLayer.push(arguments);}\n  gtag(\'js\', new Date());\n'
            f"  gtag('config', '{gid}');\n</script>\n")

def burimet():
    b = [esc(burimi) for k in KATEGORITE for burimi in k.get('burimet', [])]
    return 'Burimet: ' + ' · '.join(b) + f'. Animacionet dhe webfaqja: {esc(LENDA["autori"])}.'

def kartela(d, kat, nj):
    """E tëra kartela është lidhje DIREKTE te animacioni origjinal; id-ja = ID e animacionit.
    Kategoria me "vetem_numri": true (sot të dy grupet) shfaq nën figurë vetëm numrin e detyrës;
    po kështu çdo detyrë pa emër, me "emri": "" (VI.1–VI.10)."""
    teksti = f'<span class="numri">{esc(d["numri"])}</span>'
    if d['emri'] and not kat.get('vetem_numri'):
        teksti += (f'<span class="emri">{esc(d["emri"])}</span>'
                   f'<span class="ku">{esc(kat["emri"])} · {esc(nj["emri"])} · {d["hapa"]} hapa</span>')
    return (f'<li id="{esc(id_i(d))}"><a href="{esc(d["animacioni"])}"><img class="mini" src="{esc(d["miniatura"])}" alt="" loading="lazy">'
            f'<span class="teksti">{teksti}</span></a></li>')

def grupi(kat):
    """Një grup i galerisë për secilën kategori, me titullin e vet; çdo grup fillon në rresht të ri.
    Kategoria me "nenseksione": true (sot të dy grupet) i shfaq njësitë si nënseksione, secilën me titullin dhe rrjetën e vet."""
    def rrjeta(njesite):
        return '  <ul class="rezultatet">' + ''.join(kartela(d, kat, n) for n in njesite for d in n['detyrat']) + '</ul>\n'
    if kat.get('nenseksione'):
        permbajtja = ''.join(f'  <h3 class="nenseksioni-titulli">{esc(n["emri"])}</h3>\n{rrjeta([n])}' for n in kat['njesite'])
    else:
        permbajtja = rrjeta(kat['njesite'])
    return (f'<section class="galeria-grupi" id="grupi-{esc(kat["id"])}" data-kategoria="{esc(kat["id"])}" aria-labelledby="titulli-{esc(kat["id"])}">\n'
            f'  <h2 class="grupi-titulli" id="titulli-{esc(kat["id"])}">{esc(kat["emri"])}</h2>\n'
            f'{permbajtja}'
            '</section>\n')

def ballina():
    cipat = '<button class="cipa" type="button" data-kategoria="" aria-pressed="true">Të gjitha</button>' + ''.join(
        f'<button class="cipa" type="button" data-kategoria="{esc(k["id"])}" aria-pressed="false">{esc(k["emri"])}</button>' for k in KATEGORITE)
    return f'''<!doctype html>
<html lang="sq">
<head>
{analytics()}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ballina · {esc(LENDA['titulli'])}</title>
<meta name="description" content="{esc(LENDA['pershkrimi'])}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Barlow:wght@400;500;600&display=swap">
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body class="faqe-ballina">
<a class="kapercim" href="#permbajtja">Kalo te përmbajtja</a>
<div class="sheet"><div class="frame">
<header class="kreu">
  <a class="logo" href="index.html" aria-label="{esc(LENDA['titulli'])} – ballina">{LOGO_SVG}<span>Grafika <b>Inxhinierike</b></span></a>
  <nav class="menyja" aria-label="Navigimi kryesor"><a href="index.html" aria-current="page">Ballina</a></nav>
</header>
<main id="permbajtja">
<section class="hero">
  <h1>{esc(LENDA['titulli'])}</h1>
  <p class="nen">{esc(LENDA['nentitulli'])}</p>
</section>
<section class="galeria" id="galeria" aria-label="Galeria e detyrave dhe e animacioneve">
  <div class="cipat" role="group" aria-label="Filtro sipas kategorisë">{cipat}</div>
  <p class="vizuale-vetem" id="galeria-njoftim" aria-live="polite"></p>
{''.join(grupi(k) for k in KATEGORITE)}</section>
</main>
<footer class="stampa">
  <div class="burimi">{burimet()}</div>
</footer>
</div></div>
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''

# --------------------------------------------------------------------------- ridrejtimet
def ridrejtim(nga, te):
    dosja = posixpath.dirname(nga) or '.'
    cak, _, fragmenti = te.partition('#')
    url = posixpath.relpath(cak, dosja) + ('#' + fragmenti if fragmenti else '')
    css = posixpath.relpath('assets/css/site.css', dosja)
    return f'''<!doctype html>
<html lang="sq">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Ridrejtim · {esc(LENDA['titulli'])}</title>
<meta http-equiv="refresh" content="0; url={esc(url)}">
<link rel="stylesheet" href="{esc(css)}">
<script>location.replace({json.dumps(url)});</script>
</head>
<body><div class="sheet"><div class="frame"><p class="ridrejtimi">Kjo adresë është zhvendosur. Nëse nuk hapet automatikisht, kliko <a href="{esc(url)}">këtu</a>.</p></div></div></body>
</html>
'''

# --------------------------------------------------------------------------- shkrimi
def shkruaj(path, s):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f: f.write(s)

def main():
    gabime = kontrollo()
    for g in gabime: print('GABIM:', g)
    sa = sum(len(detyrat(k)) for k in KATEGORITE)
    if '--check' in sys.argv:
        print(f'{sa} detyra/materiale në katalog, {len(RIDREJTIMET)} ridrejtime, {len(gabime)} gabime.')
        sys.exit(1 if gabime else 0)
    shkruaj('index.html', ballina())
    for nga, te in RIDREJTIMET.items(): shkruaj(nga, ridrejtim(nga, te))
    print(f'U gjenerua index.html ({sa} kartela me lidhje direkte te animacionet) dhe {len(RIDREJTIMET)} ridrejtime.')
    if gabime: sys.exit(1)

if __name__ == '__main__':
    main()
