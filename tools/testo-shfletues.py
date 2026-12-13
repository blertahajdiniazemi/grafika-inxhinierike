#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Testi me shfletues (opsional – kërkon Playwright: pip install playwright && playwright install chromium).

    python3 tools/testo-shfletues.py [URL-baza]        # p.sh. http://127.0.0.1:8000/grafika-inxhinierike/

Nëse nuk jepet URL, skripti e nis vetë një server lokal nën nënadresën /grafika-inxhinierike/
(siç publikohet në GitHub Pages) dhe kontrollon:
 - ballinën: 50 kartela; klikimi i secilës hap drejtpërdrejt animacionin përkatës (pa faqe ndërmjetëse);
   butonat e kategorive filtrojnë grupet brenda ballinës;
 - çdo animacion: ngarkohet pa gabime JavaScript; «← Kthehu te ballina» hap ballinën te kartela e vet
   (e dukshme në ekran); «← Paraprake» dhe «Në vijim →» hapin animacionin e duhur;
 - ridrejtimet e adresave të vjetra (grafika-inxhinierike/…) arrijnë te caku;
 - ballinën në 390 px (telefon), 820 px (tablet) dhe 1280 px (kompjuter): kolonat dhe pa rrjedhje horizontale.
Raporti shkruhet në tools/raporti-shfletuesit.json dhe përmbledhja në ekran.
"""
import asyncio, os, sys, json, http.server, threading, functools, socketserver, tempfile

RRENJA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NENADRESA = '/grafika-inxhinierike/'
E_JASHTME = ('googletagmanager', 'google-analytics', 'fonts.googleapis', 'fonts.gstatic', 'gtag')

def nis_serverin():
    """Server statik që e shërben repozitorin nën nënadresën /grafika-inxhinierike/."""
    tmp = tempfile.mkdtemp()
    os.symlink(RRENJA, os.path.join(tmp, 'grafika-inxhinierike'))   # në Windows kërkon të drejta për symlink; përndryshe jep URL-në e një serveri
    class Heshtur(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a, **k): pass
    class Serveri(socketserver.ThreadingTCPServer):
        daemon_threads = True
        def handle_error(self, request, client_address):   # shfletuesi e ndërpret shkarkimin kur kalon te faqja tjetër
            if not isinstance(sys.exc_info()[1], (BrokenPipeError, ConnectionResetError)): super().handle_error(request, client_address)
    srv = Serveri(('127.0.0.1', 0), functools.partial(Heshtur, directory=tmp))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}{NENADRESA}'

def katalogu():
    k = json.load(open(os.path.join(RRENJA, 'data', 'katalogu.json'), encoding='utf-8'))
    grupet = [[d for nj in kat['njesite'] for d in nj['detyrat']] for kat in k['kategorite']]
    return k, grupet

def id_i(d): return os.path.splitext(os.path.basename(d['animacioni']))[0]

async def main(baza):
    from playwright.async_api import async_playwright
    k, grupet = katalogu()
    raport = {'baza': baza, 'galeria': [], 'animacione': {}, 'ridrejtime': {}, 'responsive': {}, 'filtrat': {}}
    probleme = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        ctx = await b.new_context(viewport={'width': 1280, 'height': 900})
        pg = await ctx.new_page()
        gab = []
        def konsola(m):
            vendi = (m.location or {}).get('url', '') if hasattr(m, 'location') else ''
            if m.type == 'error' and not any(x in (m.text + vendi) for x in E_JASHTME): gab.append('console: ' + m.text)
        pg.on('console', konsola)
        pg.on('pageerror', lambda e: gab.append('js: ' + str(e)))
        pg.on('response', lambda r: gab.append(f'http {r.status}: {r.url}') if r.status >= 400 and not any(x in r.url for x in E_JASHTME) else None)

        # 1. galeria: çdo kartelë → animacioni
        await pg.goto(baza + 'index.html', wait_until='load'); await pg.wait_for_timeout(500)
        n = await pg.eval_on_selector_all('.rezultatet > li > a', 'e => e.length')
        for i in range(n):
            await pg.goto(baza + 'index.html', wait_until='load')
            a = pg.locator('.rezultatet > li > a').nth(i)
            href = await a.get_attribute('href'); gab.clear()
            await a.locator('.teksti').click(); await pg.wait_for_load_state('load'); await pg.wait_for_timeout(300)
            ok = pg.url == baza + href and not gab
            raport['galeria'].append({'kartela': i + 1, 'href': href, 'url': pg.url, 'ok': ok, 'gabime': list(gab)})
            if not ok: probleme.append(f'galeria #{i + 1}: {href} → {pg.url} {gab[:2]}')
        print(f'Galeria: {sum(x["ok"] for x in raport["galeria"])}/{n} kartela hapin drejtpërdrejt animacionin.')

        # 2. filtrat
        for kat in [''] + [x['id'] for x in k['kategorite']]:
            await pg.goto(baza + 'index.html', wait_until='load')
            await pg.click(f'.cipa[data-kategoria="{kat}"]'); await pg.wait_for_timeout(100)
            dukshme = await pg.evaluate("() => [...document.querySelectorAll('.galeria-grupi')].filter(g => !g.hidden).map(g => g.dataset.kategoria)")
            pritet = [x['id'] for x in k['kategorite']] if not kat else [kat]
            raport['filtrat'][kat or 'te-gjitha'] = dukshme
            if dukshme != pritet or not pg.url.startswith(baza + 'index.html'): probleme.append(f'filtri {kat or "Të gjitha"}: {dukshme}')
        print('Filtrat: ' + ', '.join(f'{a}→{len(v)} grup' for a, v in raport['filtrat'].items()))

        # 3. animacionet: navigimi
        for grupi in grupet:
            for i, d in enumerate(grupi):
                para = grupi[i - 1] if i > 0 else None; pas = grupi[i + 1] if i + 1 < len(grupi) else None
                id_ = id_i(d); url = baza + d['animacioni']; r = {}
                gab.clear()
                await pg.goto(url, wait_until='load'); await pg.wait_for_timeout(700)
                r['gabime_ngarkimi'] = list(gab)
                # kthimi te ballina
                await pg.click('.nav-anim a.kthehu'); await pg.wait_for_load_state('load'); await pg.wait_for_timeout(500)
                r['kthehu'] = pg.url
                r['kartela_ne_ekran'] = await pg.evaluate(f"""() => {{ const li = document.getElementById({json.dumps(id_)}); if (!li) return false;
                    const b = li.getBoundingClientRect(); return li.matches(':target') && b.top >= 0 && b.bottom <= innerHeight; }}""")
                # paraprake / në vijim
                for emri, fqinji, sel in (('paraprak', para, 'a.paraprak'), ('tjetri', pas, 'a.tjetri')):
                    await pg.goto(url, wait_until='load')
                    sa = await pg.locator('.nav-anim ' + sel).count()
                    if not fqinji: r[emri] = 'mungon (pritet)' if sa == 0 else 'GABIM: ekziston'; continue
                    if sa != 1: r[emri] = 'GABIM: mungon'; continue
                    await pg.click('.nav-anim ' + sel); await pg.wait_for_load_state('load')
                    r[emri] = pg.url
                    if pg.url != baza + fqinji['animacioni']: r[emri] = 'GABIM: ' + pg.url
                ok = (not r['gabime_ngarkimi'] and r['kthehu'] == f'{baza}index.html#{id_}' and r['kartela_ne_ekran']
                      and not str(r['paraprak']).startswith('GABIM') and not str(r['tjetri']).startswith('GABIM'))
                r['ok'] = ok; raport['animacione'][id_] = r
                if not ok: probleme.append(f'{id_}: {r}')
        print(f'Animacionet: {sum(v["ok"] for v in raport["animacione"].values())}/{len(raport["animacione"])} – «Kthehu te ballina», «Paraprake» dhe «Në vijim» në rregull.')

        # 4. ridrejtimet
        for nga, te in k.get('ridrejtimet', {}).items():
            await pg.goto(baza + nga, wait_until='load'); await pg.wait_for_timeout(400)
            ok = pg.url == baza + te
            raport['ridrejtime'][nga] = {'url': pg.url, 'ok': ok}
            if not ok: probleme.append(f'ridrejtimi {nga} → {pg.url}')
        print(f'Ridrejtimet: {sum(v["ok"] for v in raport["ridrejtime"].values())}/{len(raport["ridrejtime"])} arrijnë te caku.')

        # 5. paraqitja
        for w, h, emri in [(390, 844, 'telefon'), (820, 1180, 'tablet'), (1280, 900, 'kompjuter')]:
            c2 = await b.new_context(viewport={'width': w, 'height': h}, is_mobile=(w < 500), has_touch=(w < 500))
            pg2 = await c2.new_page()
            await pg2.goto(baza + 'index.html', wait_until='load'); await pg2.wait_for_timeout(600)
            info = await pg2.evaluate('''() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
                kolona: [...document.querySelectorAll('.rezultatet')].map(u => getComputedStyle(u).gridTemplateColumns.split(' ').length) })''')
            info['ok'] = info['sw'] <= info['cw'] + 1
            raport['responsive'][emri] = info
            if not info['ok']: probleme.append(f'{emri}: rrjedhje horizontale {info}')
            await c2.close()
        print('Paraqitja: ' + ', '.join(f'{e} {v["kolona"][0]} kolona{"" if v["ok"] else " (RRJEDHJE!)"}' for e, v in raport['responsive'].items()))
        await b.close()
    json.dump(raport, open(os.path.join(RRENJA, 'tools', 'raporti-shfletuesit.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for x in probleme: print('PROBLEM:', x)
    print('Pa probleme.' if not probleme else f'{len(probleme)} probleme.')
    return len(probleme)

if __name__ == '__main__':
    baza = sys.argv[1] if len(sys.argv) > 1 else nis_serverin()
    print('Baza:', baza)
    sys.exit(1 if asyncio.run(main(baza)) else 0)
