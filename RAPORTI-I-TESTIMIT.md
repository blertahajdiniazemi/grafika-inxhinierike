# Raporti i testimit

## Versioni 2.9 – versionet e reja të I.1 dhe I.2 (27 dhjetor 2026)

| Kontrolli | Rezultati |
|---|---|
| `GI-DK-I-01.html`, `GI-DK-I-02.html` kundrejt fajllave të dërguar | identike, përveç shiritit të navigimit dhe stilit të tij |
| Të dy animacionet në 1366 × 768, 820 × 1180 dhe 390 × 844 | sllajderët 8/8 dhe 7/7, vlerat e rekomanduara, projeksionet dhe «Kthehu te ballina» punojnë; 0 gabime JavaScript |
| `tools/build.py --check`, `tools/navigimi.py --kontrollo`, `tools/kontrollo.py` | 83 detyra/materiale, 107 fajlla HTML, **0 gabime**; `index.html` i pandryshuar |

---

## Versioni 2.8 – dy nënseksione, III.43, III.44, I.1 dhe I.2 (27 dhjetor 2026)

| Kontrolli | Rezultati |
|---|---|
| 4 animacionet e reja kundrejt fajllave të dërguar | 4/4 identike, përveç shiritit të navigimit (dhe stilit të tij te GI-DK-I-01 e GI-DK-I-02) |
| GI-III-43, GI-III-44 në shfletues | 14/14 hapa secili; 0 gabime JavaScript |
| GI-DK-I-01, GI-DK-I-02 në shfletues | sllajderët 8/8 dhe 7/7, «Rifillo», «Animo», pamjet, rrotullimi dhe vijat e padukshme punojnë; 0 gabime JavaScript |
| Filtrat | Të gjitha 83 kartela, Vizatimi Teknik 46 (dy nënseksionet), Gjeometria Deskriptive 37 |
| Animacionet e mëparshme | ndryshoi vetëm `<nav>` te GI-III-42 |
| `tools/build.py --check`, `tools/navigimi.py --kontrollo`, `tools/kontrollo.py` | 83 detyra/materiale, 23 ridrejtime, 107 fajlla HTML, **0 gabime** |
| Testi i plotë me shfletues, në nënadresën `/grafika-inxhinierike/` | 83/83 kartela, 83/83 animacione × butonat, 23/23 ridrejtime, 2 / 3 / 4 kolona |

---

## Versioni 2.7 – versioni i ri i animacionit VI.4 (26 dhjetor 2026)

| Kontrolli | Rezultati |
|---|---|
| `animacione/GD-VI-04.html` kundrejt fajllit të dërguar | identik (SHA-256) |
| VI.4 në shfletues | 17/17 hapa, deri te hapi i fundit me butonin «Tjetri»; 0 gabime JavaScript |
| Butonat e VI.4 bashkë me shiritin e navigimit (1366 × 650, 1280 × 800, 820 × 1180, 390 × 844) | të dukshëm pa rrëshqitje në të katër madhësitë |
| Pjesa tjetër e webfaqes kundrejt versionit 2.6 | e njëjtë, bajt për bajt (përveç NDRYSHIMET.md dhe këtij raporti) |
| `tools/build.py --check`, `tools/navigimi.py --kontrollo`, `tools/kontrollo.py` | 79 detyra/materiale, 23 ridrejtime, 103 fajlla HTML, **0 gabime** |
| Testi i plotë me shfletues, mbi ZIP-in e hapur në dosje të re | 79/79 kartela, 79/79 animacione × 3 butona, 23/23 ridrejtime |

---

## Versioni 2.6 – Vizatimi Teknik: detyrat III.23–III.42 (25 dhjetor 2026)

| Kontrolli | Rezultati |
|---|---|
| 20 animacionet e reja kundrejt fajllave të dërguar | **20/20 identike**, përveç rreshtit `<nav class="nav-anim">` dhe numrit A3.32 te III.32 |
| 20 miniaturat e reja | 20/20 identike (SHA-256) me figurat e dërguara; kuotat në miniaturë = kuotat në animacion |
| Pjesa tjetër e webfaqes kundrejt versionit 2.5 | 59/59 kartelat e mëparshme të njëjta; nga animacionet ndryshoi vetëm `<nav>` te GI-III-22 |
| Kartelat në rrjetë (1366, 1024, 820 dhe 390 px) | të 42 me të njëjtën madhësi, figurë dhe hapësirë; 4 / 4 / 3 / 2 kolona |
| Ngarkimi i 20 animacioneve në Chromium, nga klikimi mbi kartelë | 0 gabime JavaScript; luajnë deri te hapi i fundit |
| Numri i hapave (`tools/nxirr-hapat.py`) | 20/20 përputhet me katalogun (12–14 hapa) |
| `tools/build.py --check`, `tools/navigimi.py --kontrollo`, `tools/kontrollo.py` | 79 detyra/materiale, 23 ridrejtime, 103 fajlla HTML, **0 gabime** |
| Testi i plotë me shfletues, në nënadresën `/grafika-inxhinierike/` si në GitHub Pages | 79/79 kartela, 79/79 animacione × 3 butona, 23/23 ridrejtime, 2 / 3 / 4 kolona |
| ZIP-i, i hapur në dosje të re | kontrollet dhe testi me shfletues: 0 gabime |

---

## Versioni 2.5 – VI.1–VI.10, VII.1–VII.11 dhe Gjeometria Deskriptive vetëm me numra (25 dhjetor 2026)

| Kontrolli | Rezultati |
|---|---|
| 22 animacionet e Vizatimit Teknik kundrejt versionit 2.4 | **22/22** bajt për bajt të njëjta; edhe kartelat e tyre në ballinë |
| 16 animacionet I.1–V.3 kundrejt versionit 2.4 | **16/16**: ndryshuan vetëm titulli i dritares dhe rreshti `<nav class="nav-anim">` |
| 10 animacionet VI kundrejt fajllave të dërguar | **10/10 identikë**, përveç titullit të dritares, stilit `nav-css` dhe rreshtit `<nav>` |
| 11 animacionet VII kundrejt versionit 2.4 | **11/11**: ndryshuan vetëm titulli i dritares, rreshti mbi titull dhe `<nav>` |
| Kartelat, titujt e dritares dhe teksti mbi butona te I.1–VII.11 | **37/37** vetëm me numrin e detyrës |
| Miniaturat e reja | 21/21 identike (SHA-256) me figurat e dërguara |
| Numri i hapave (`tools/nxirr-hapat.py`) | 10/10 animacionet VI përputhen me katalogun (15–21 hapa) |
| `tools/build.py --check`, `tools/navigimi.py --kontrollo`, `tools/kontrollo.py` | 59 detyra/materiale, 23 ridrejtime, 83 fajlla HTML, **0 gabime** |
| Testi i plotë me shfletues | 59/59 kartela, 59/59 animacione × 3 butona, 23/23 ridrejtime, 2 / 3 / 4 kolona |
| Butonat e animacioneve VI bashkë me shiritin e navigimit (1366 × 650, 1280 × 800, 820 × 1180, 390 × 844) | **10/10** të dukshëm pa rrëshqitje në të katër madhësitë |
| ZIP-i, i hapur në dosje të re | kontrollet dhe testi me shfletues: 0 gabime |

---

## Versioni 2.4 – animacionet e përditësuara të Vizatimit Teknik (13 dhjetor 2026)

| Kontrolli | Rezultati |
|---|---|
| 22 animacionet në webfaqe kundrejt fajllave të dërguar | **22/22 identikë**, përveç rreshtit `<nav class="nav-anim">` |
| Ndryshimet kundrejt versionit 2.3 | vetëm `animacione/GI-III-01.html` … `GI-III-22.html`; navigimi i tyre identik me 2.3 |
| Numri i hapave (`tools/nxirr-hapat.py`) | 22/22 përputhet me katalogun (13 ose 14 hapa) |
| Ngarkimi i 22 animacioneve në Chromium | 0 gabime JavaScript; skena 3D dhe kërkimi në kohë (`__seek`) punojnë; korniza e shpjegimeve e fshehur; butonat «Kthehu te ballina / Paraprake / Në vijim» të saktë (III.1 pa «Paraprake», III.22 pa «Në vijim»); në telefon pa rrjedhje horizontale |
| `tools/build.py --check`, `tools/navigimi.py --kontrollo`, `tools/kontrollo.py` | **0 gabime** |
| Testi i plotë me shfletues | 50/50 kartela, 50/50 animacione × 3 butona, 23/23 ridrejtime, 2 / 3 / 4 kolona |
| ZIP-i, i hapur në dosje të re | kontrollet dhe testi me shfletues: 0 gabime |

---

## Versioni 2.3 – dy grupe: Vizatimi Teknik dhe Gjeometria Deskriptive (13 dhjetor 2026)

| Kontrolli | Rezultati |
|---|---|
| `tools/build.py --check` | 50 detyra/materiale në 2 grupe, 23 ridrejtime, **0 gabime** |
| `tools/navigimi.py --kontrollo` | **50/50 në rregull**; u përditësuan vetëm GD-VI-01 dhe ZH-00 (vetëm `<nav>`) |
| `tools/kontrollo.py` | 74 fajlla HTML, **0 gabime** |
| Teksti i ballinës | butonat «Të gjitha · Vizatimi Teknik · Gjeometria Deskriptive»; titujt e grupeve pa nëntituj; «Libri i parë i ushtrimeve», «Libri i dytë i ushtrimeve», «Trupi makinerik», «Ushtrimi III · 22 detyra», «Java VIII · 11 materiale» nuk shfaqen më; «Ligjëratat» mbetet vetëm te burimet; pjesa e burimeve identike me 2.2 |
| Galeria | **50/50** kartela hapin drejtpërdrejt animacionin; renditja: III.1–III.22 · I.1 … VI, Hyrje, Detyra 1–10 |
| Butonat e grupeve | „Të gjitha“ → 2 grupe; secili buton → vetëm grupi i vet |
| 50 animacione × 3 butona | **50/50** – edhe VI → «Në vijim: Hyrje» dhe Hyrje → «Paraprake: VI» |
| Kthimi te kartela (1280 × 900, 390 × 844) | kartela e theksuar dhe e dukshme; në telefon kartelat e Vizatimit Teknik, tani më të ulëta, dalin pak mbi mes |
| Ridrejtimet | **23/23**; `grafika-inxhinierike/index.html` → grupi Vizatimi Teknik |
| Paraqitja | 2 / 3 / 4 kolona; pa rrjedhje horizontale; shiriti i GD-VI-01 dhe ZH-00 me tre butona: një rresht në kompjuter, dy në telefon |
| Ndryshimet kundrejt 2.2 | vetëm `index.html`, ridrejtimi i ballinës, katalogu, `build.py`, `navigimi.py` (koment), CSS, JS, dokumentet dhe `<nav>` i dy animacioneve |
| ZIP-i, i hapur në dosje të re | kontrollet dhe testi me shfletues: 0 gabime |

---

## Versioni 2.2 – ballina ⇄ animacioni, pa faqe ndërmjetëse (13 dhjetor 2026)

Mjetet: Python 3.13 (gjeneratori edhe me 3.11), Chromium (Playwright) në Linux; webfaqja e shërbyer nën
nënadresën `/grafika-inxhinierike/` (si në GitHub Pages), në rrënjë dhe e hapur si fajll (`file://`).

| Kontrolli | Rezultati |
|---|---|
| `tools/build.py --check` – katalogu, skedarët e referuar, ridrejtimet | 50 detyra/materiale, 23 ridrejtime, **0 gabime** |
| `tools/navigimi.py --kontrollo` – butonat në animacione kundrejt katalogut | **50/50 në rregull**; jashtë `<nav class="nav-anim">` asnjë ndryshim |
| `tools/kontrollo.py` – çdo lidhje relative në 74 fajlla HTML (ballina, 23 ridrejtime, 50 animacione), ekzistenca me shkronjat e sakta, `#id`-të | **0 gabime**; 50 kartela me lidhje direkte, në rendin e katalogut |
| Galeria: klikimi mbi secilën kartelë | **50/50** hapin drejtpërdrejt `animacione/<ID>.html` |
| Butonat e kategorive | „Të gjitha“ → 3 grupe; secila kategori → vetëm grupi i saj |
| 50 animacione × 3 butona | **50/50**: «Kthehu te ballina» → `index.html#<ID>`, kartela e theksuar dhe e dukshme; «Paraprake» / «Në vijim» → fqinji i saktë; detyra e parë e grupit pa «Paraprake», e fundit pa «Në vijim» |
| Vendi i kartelës pas kthimit (1280 × 900 dhe 390 × 844, 6 animacione, 3 përsëritje) | gjithmonë i njëjti: afër mesit të ekranit; kartelat e rreshtit të fundit plotësisht të dukshme në fund të faqes |
| Kthimi bashkë me filtrin | `?kategoria=libri-1#GD-II-02` → shfaqen të gjitha grupet dhe kartela; `?kategoria=libri-2#GD-II-02` → filtri ruhet; «Prapa» nga animacioni ruan kategorinë e zgjedhur; 0 gabime JavaScript |
| Shiriti i navigimit në 5 motorët (GI, GD I–IV, GD V, GD VI, ZH), 1280 px dhe 390 px | pa rrjedhje horizontale; në telefon butonat kalojnë në 2–3 rreshta |
| Hapja si fajll (`file://`) | kartela → animacioni → «Në vijim» → «Paraprake» → «Kthehu te ballina» (kartela e theksuar): OK |
| Ridrejtimet e adresave të vjetra | **23/23** arrijnë te animacioni / galeria |
| Ballina | 2 / 3 / 4 kolona (telefon / tablet / kompjuter); krahasim piksel për piksel me v2.1: e njëjtë në 390 px, në 1280 px ndryshon vetëm një vijë 1 px në skajin e djathtë të burimeve |
| Animacionet kundrejt v2.1 | 50/50 ndryshojnë vetëm te `<nav>` dhe me heqjen e copëzës `?nested` |
| Animacionet kundrejt fajllave origjinalë | GI + ZH (33): identike përveç rreshtit `<nav>`; GD (17): navigimi, stili i tij dhe korrigjimet e v2.0 (NDRYSHIMET.md) |
| ZIP-i, i hapur në dosje të re | kontrollet e mësipërme 0 gabime; asnjë faqe ndërmjetëse (`libri-1/`, `libri-2/`, `ligjeratat/*.html`) |

Probleme të njohura dhe kufizime:
1. Në telefona të ngushtë shiriti i navigimit të animacionit zë 2–3 rreshta (te ligjëratat emrat janë më të gjatë:
   «← Paraprake: Detyra 3»).
2. Varësi të jashtme: fontet Barlow (Google Fonts) dhe Google Analytics, si më parë; në mjedisin e testimit ishin
   të bllokuara, pa ndikim në funksionim.
3. `libri/GI/faqe-41.jpg` dhe `faqe-45.jpg` (nga repozitori origjinal) nuk përdoren nga ballina.
4. Testet nuk mund të verifikojnë saktësinë gjeometrike të animacioneve; ato nuk u prekën përveç navigimit.

Numrat: 142 fajlla, ≈ 32,7 MB (animacionet ≈ 31 MB): 1 ballinë, 23 ridrejtime, 50 animacione, 50 miniatura.

---

*Seksionet më poshtë janë raportet e versioneve të mëparshme; faqet ndërmjetëse që testohen aty u hoqën në versionin 2.2.*

## Versioni 2.1 – ballina minimaliste dhe lidhjet direkte (13 dhjetor 2026)

| Kontrolli | Rezultati |
|---|---|
| 50 kartelat e galerisë: klikimi mbi kartelë → adresa është `animacione/<ID>.html`, animacioni ngarkohet, asnjë kërkesë te faqet ndërmjetëse, asnjë iframe, asnjë gabim JavaScript | **50/50 OK** – në rrënjë, nën nënadresën `/grafika-inxhinierike/` dhe me adresën e dosjes pa `index.html` (si në GitHub Pages) |
| Butonat e kategorive | „Libri i parë i ushtrimeve“ → 22, „Libri i dytë i ushtrimeve“ → 17, „Ligjëratat“ → 11, „Të gjitha“ → 50; faqja mbetet ballina; `?kategoria=…` ruhet dhe rikthehet me «Prapa»; vlerë e panjohur → të gjitha grupet |
| Grupet e galerisë | secili grup fillon në rresht të ri (kartela e parë në kolonën e parë), me titull dhe vijë ndarëse |
| Kolonat dhe paraqitja | 4 kolona në 1280 px, 3 në 820 px, 2 në 390 px; pa rrjedhje horizontale; tema e errët (sipas sistemit) OK |
| Elementet e hequra / të mbetura | kontroll i HTML-së së ballinës: asnjë nga elementet e shënuara me të kuqe; mbeten logoja, «Ballina», titulli, nëntitulli, 4 butonat, galeria, burimet dhe autorësia |
| Animacionet dhe figurat | `animacione/` identike me versionin 2.0 (SHA-256 50/50 dhe krahasim fajll për fajll me ZIP-in e dorëzuar); 99 figurat identike |
| Faqet e tjera | 84 faqet e gjeneruara (libra, ushtrime, detyra, ridrejtime) identike bajt për bajt me versionin 2.0 |
| `tools/build.py --check`, `tools/kontrollo.py` | 0 gabime; 50 lidhje direkte në galeri, në rendin e katalogut |
| Testi i plotë me shfletues (`tools/testo-shfletues.py`) | 85 faqe, 50 animacione (veç e veç dhe `?nested=1`), 15 pamje responsive: 0 gabime |
| Gjeneratori në Python 3.11 dhe 3.13 | i njëjti rezultat, bajt për bajt |

Shënime:
- Butoni «← Kthehu te Detyra …» brenda animacioneve çon, si më parë, te faqja e detyrës, sepse animacionet nuk
  u ndryshuan; butoni «Prapa» i shfletuesit kthen te galeria (me kategorinë e zgjedhur).
- Në krahasim me fajllat origjinalë të ngarkuar fillimisht, animacionet e repozitorit kanë ende ndryshimet e
  vogla të shtresës së navigimit nga versioni 2.0 (NDRYSHIMET.md, versioni 2.0 §6); në këtë version nuk u
  ndryshua asnjë bajt i tyre.

---

## Versioni 2.0

Data: 13 dhjetor 2026. Mjetet: Python 3.13, Chromium (Playwright) në Linux, WebGL me SwiftShader;
webfaqja e shërbyer nën nënadresën `/grafika-inxhinierike/` (si në GitHub Pages).

## 1. Çfarë u testua dhe rezultati

| Kontrolli | Rezultati |
|---|---|
| `tools/build.py --check` – katalogu: ID-të, skedarët e referuar, numri i hapave kundrejt `hapat.json` | 50 detyra/materiale, 50 animacione, **0 gabime** |
| `tools/kontrollo.py` – çdo lidhje relative në 135 fajlla HTML (href, src, iframe), ekzistenca e skedarit me shkronjat e sakta, pa shtigje absolute | **0 gabime**; 50/50 animacione të lidhura |
| Hapja e 85 faqeve të gjeneruara në Chromium: gabime JavaScript, gabime konsole, kërkesa 404 | **0 gabime** (përjashtuar skripti i Google Analytics, i bllokuar nga rrjeti i mjedisit të testimit) |
| 50 animacionet, secili më vete dhe me `?nested=1`: ngarkimi, gabimet JS, fshehja e navigimit | **50/50 OK**, navigimi fshihet në mënyrën `nested`; `?embed=1` punon si më parë |
| Faqet e detyrave: animacioni brenda iframe-it i nisur (skena/SVG/segmentet ekzistojnë), lartësia automatike | **50/50 OK**; lartësitë 555–1242 px sipas motorit, pa shirita të brendshëm |
| Përputhja detyrë ↔ animacion (libri i dytë) | koordinatat e 17 animacioneve u krahasuan me faqet e PDF-së: **17/17 përputhen** (III.2/III.3 me korrigjimin me dorë C(10; 3.5; 2)) |
| Kërkimi dhe filtrimi | „II.2“ → vetëm II.2; „III.12“ → vetëm III.12; „koni“ → 14; „gjurmet“ (pa ë) → I.3, II.1, II.2, II.3; filtri i kategorisë, ushtrimit, temës; parametri `?q=` |
| Sugjerimet e kërkimit të shpejtë (kreu) me tastierë (↓, Enter) | OK, lidhjet e sakta nga çdo thellësi e faqes |
| Kërcimi te hapi nga „Hapat e zgjidhjes“ | motorët `fleta-a3` (GI, ZH), `monge-2d-3d` (GD I–IV) dhe `aksonometria` (VI): OK; `nderhyrja-2d-3d` (V.1–V.3) nuk e ofron (shih 2.4) |
| Tema e errët (butoni dhe `prefers-color-scheme`), përcjellja brenda animacionit | OK |
| Dritarja e figurës (lightbox), mbyllja me Esc | OK |
| Ridrejtimet `grafika-inxhinierike/iii-05.html`, `grafika-inxhinierike/index.html` | OK → `libri-1/ushtrimi-iii/…` |
| Lidhjet e navigimit brenda animacioneve (kthimi te detyra, animacioni tjetër) | OK (të 50-të, kontroll statik + shfletues) |
| Paraqitja responsive 390 px (telefon), 820 px (tablet), 1280 px (kompjuter) në 5 lloje faqesh | **0 rrjedhje horizontale**; animacionet ripaketohen vetë (paneli nën skenë) |
| Kompatibiliteti me GitHub Pages | shtigje relative kudo, pa backend, `.nojekyll`, emra skedarësh të njëtrajtshëm; testuar nën nënadresë |

Testi i shfletuesit mund të përsëritet me `python3 tools/testo-shfletues.py` (kërkon Playwright).

## 2. Probleme të njohura, kufizime dhe materiale që mungojnë

1. **Ligjëratat nuk kanë libër/PDF.** Për Javën VIII formulimi („Kërkesa“) u përpilua nga titujt e
   kapitujve të animacionit dhe „Të dhënat“ janë teksti hyrës i vetë animacionit; nuk ka figurë nga
   libri – si figurë shërben vizatimi përfundimtar i animacionit (për „Zhvillimet themelore“ një pamje 3D).
2. **PDF-ja e librit të dytë:** faqja e detyrës IV.3 është e skanuar e prerë në anën e majtë (mungon
   vija e majtë e kornizës; teksti dhe vizatimi janë të plotë). Te III.2 dhe III.3 koordinata x e pikës C
   është korrigjuar me dorë në libër (10); kjo shënohet në faqe. Fleta e aksonometrisë në libër mban
   numrin „Detyra Nr. 8“ – në webfaqe është Ushtrimi VI / Detyra VI, siç kërkohet, me shënimin „Në libër“.
3. **Shpjegimet e hapave** ekzistojnë për 22 animacionet e librit të parë, për I.1, I.2, I.3, II.3, III.1,
   III.2 të librit të dytë, për V.1–V.3 (tekstet e pamjes 3D), VI dhe për të 11 të ligjëratave. Animacionet
   II.1, II.2, III.3, IV.1–IV.4 kanë vetëm titullin dhe termin e hapit (ashtu i ka edhe animacioni);
   butoni „Shfaq shpjegimet“ nuk shfaqet aty.
4. **Animacionet V.1–V.3** (motori i ndërhyrjes 2D + 3D) nuk ekspozojnë kërkim në kohë; hapat e tyre
   në faqe janë informativë, jo të klikueshëm. Ato dhe VI janë vetëm me temë të çelët (si në origjinal).
5. **Ekrani i plotë** në iPhone (Safari) nuk mbështetet për elemente që s'janë video; aty punon
   „Hap në dritare të re“. Lartësia automatike e animacionit dhe kërcimi te hapi kërkojnë që faqja të
   hapet nga një server (GitHub Pages, `python3 -m http.server`); e hapur si `file://` korniza merr
   lartësi fikse me rrëshqitje të brendshme – asgjë nuk prishet.
6. **Varësi të jashtme:** fontet Barlow (Google Fonts) dhe Google Analytics, si në versionin e mëparshëm;
   pa internet fontet zëvendësohen me ato të sistemit.
7. **Faqja 45 e librit të parë** (shembull i zgjidhjes) është e skanuar e rrotulluar 90°, siç ishte në repozitor.
8. Kontrollet statike dhe testet me shfletues nuk mund të verifikojnë saktësinë gjeometrike të vetë
   animacioneve; ato janë marrë të pandryshuara (shih NDRYSHIMET.md §6 për ndryshimet e vetme).

## 3. Numrat përfundimtarë

- 85 faqe të gjeneruara (1 ballinë, 3 kategori, 8 ushtrime/javë, 50 detyra, 23 ridrejtime) + 50 animacione.
- 52 figura nga PDF-ja (17 vizatime, 17 faqe të plota, 17 miniatura, kopertina) + 22 figura për ligjëratat.
- Madhësia e repozitorit ≈ 40 MB (animacionet ≈ 31 MB, nga të cilat 18 MB ishin edhe më parë).
