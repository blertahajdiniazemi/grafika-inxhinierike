# Grafika Inxhinierike – platformë mësimore interaktive

Webfaqe statike (HTML, CSS, JavaScript – pa backend) me **87 animacione interaktive** për lëndën
*Grafika Inxhinierike* (Universiteti i Prishtinës, Fakulteti i Inxhinierisë Mekanike). Publikohet me
GitHub Pages.

| Grupi në ballinë | Përmbajtja | Animacione |
|---|---|---|
| **Vizatimi Teknik** | Nënseksioni *Ndërtimi i projeksioneve* – detyrat III.1–III.44 (44); nënseksioni *Dimensionimi konstruktiv* – I.1 dhe I.2 (2) | 46 (`GI-III-01` … `GI-III-44`, `GI-DK-I-01`, `GI-DK-I-02`) |
| **Gjeometria Deskriptive** | Tetë nënseksione: *Projeksionet e pikës dhe të drejtëzës* – I.1–I.3 (3); *Projeksionet dhe gjurmët e rrafshit* – II.1–II.3 (3); *Transformimi dhe rrotullimi* – III.1–III.3 (3); *Problemet metrike: largësitë dhe këndet* – IV.1–IV.4 (4); *Ndërhyrja e trupave* – V.1–V.3 (3); *Paraqitja aksonometrike* – VI.1–VI.10 (10); *Zhvillimi i sipërfaqeve të trupave* (ligjëratat e Javës VIII) – VII.1–VII.11 (11); *Prerja e trupave* – VIII.1–VIII.4 (4) | 41 (`GD-I-01` … `GD-VI-10`, `ZH-00` … `ZH-10`, `GD-VIII-01` … `GD-VIII-04`) |

Nën figurat e të dy grupeve shfaqet vetëm numri i detyrës (III.1 … te Vizatimi Teknik, I.1 … VII.11 te Gjeometria
Deskriptive). Te Gjeometria Deskriptive kanë vetëm numrin edhe titulli i dritares së shfletuesit dhe teksti që del
mbi butonat «Paraprake / Në vijim».

**Si lëviz përdoruesi:** Ballina (`index.html`) → klikimi mbi figurë → animacioni
(`animacione/<ID>.html`). Nuk ka faqe ndërmjetëse. Në krye të çdo animacioni janë tre butona:

- **← Kthehu te ballina** – hap `index.html#<ID>`: ballina shfaqet te kartela e po asaj detyre, e theksuar;
- **← Paraprake: …** dhe **Në vijim: … →** – animacioni i mëparshëm / i radhës brenda të njëjtit grup, sipas
  renditjes në galeri (te Gjeometria Deskriptive pas detyrës VI.10 vjen VII.1). Detyra e parë e grupit
  nuk ka «Paraprake», e fundit nuk ka «Në vijim».

Autorja e animacioneve dhe e webfaqes: **Blerta Hajdini Azemi**.

---

## 1. Struktura e repozitorit

```
.
├── index.html                      Ballina: galeria e 87 figurave (2 grupe), butonat e grupeve
├── animacione/                     87 animacionet – fajlla HTML të vetëmjaftueshëm
│   ├── GI-III-01.html … GI-III-44.html   Ndërtimi i projeksioneve
│   ├── GI-DK-I-01.html, GI-DK-I-02.html  Dimensionimi konstruktiv (DK), në galeri I.1 dhe I.2
│   ├── GD-I-01.html … GD-VI-10.html      Ushtrimet I–VI (GD = Gjeometria deskriptive)
│   └── ZH-00.html … ZH-10.html           ligjëratat e Javës VIII (ZH = zhvillimi), në galeri VII.1 … VII.11
├── libri/
│   ├── GI/fig/iii-01.png … iii-44.png, dk-i-01.png, dk-i-02.png    miniaturat e Vizatimit Teknik
│   ├── GI/faqe-41.jpg, faqe-45.jpg       faqet e librit nga repozitori origjinal (ballina nuk i përdor)
│   └── GD/thumb/                         miniaturat e librit të dytë (të pastruara nga të dhënat personale) dhe të Ushtrimit VI
├── ligjeratat/java-08/fig/         miniaturat e animacioneve ZH (zh-00-thumb.jpg … zh-10-thumb.jpg)
├── grafika-inxhinierike/           ridrejtimet e adresave të vjetra: iii-01.html → animacione/GI-III-01.html …
├── assets/
│   ├── css/site.css                stili i ballinës (tema e errët sipas cilësimit të sistemit)
│   └── js/site.js                  filtri i grupeve dhe kthimi te kartela
├── data/katalogu.json              BURIMI I VETËM I TË DHËNAVE: grupet (kategoritë), ushtrimet/javët, detyrat
├── tools/
│   ├── build.py                    gjeneron index.html dhe ridrejtimet (Python 3.8+, vetëm biblioteka standarde)
│   ├── navigimi.py                 vendos butonat «Kthehu / Paraprake / Në vijim» në animacione
│   ├── kontrollo.py                kontrolli statik i lidhjeve dhe i skedarëve
│   ├── testo-shfletues.py          testi me shfletues (kërkon Playwright)
│   ├── nxirr-hapat.py              numëron hapat e një animacioni të ri (kërkon Playwright)
│   └── pastro-skanimet.py          miniaturë nga një faqe e skanuar, pa tabelën me emra (kërkon OpenCV)
├── .github/workflows/pages.yml     kontrolli automatik në çdo push; publikimi me Actions (opsional)
├── .nojekyll                       GitHub Pages pa përpunim Jekyll
├── favicon.svg
├── NDRYSHIMET.md                   përmbledhja e ndryshimeve
└── RAPORTI-I-TESTIMIT.md           raporti i testimit
```

**Parimi:** `index.html` dhe `grafika-inxhinierike/*.html` **gjenerohen** nga `tools/build.py`;
shiriti i navigimit në animacione (`<nav class="nav-anim">`) shkruhet nga `tools/navigimi.py`.
Asnjëri nuk ndryshohet me dorë – ndryshohet `data/katalogu.json` dhe ekzekutohen mjetet. Përveç
atij shiriti, mjetet nuk e prekin asnjë rresht të animacioneve.

Të gjitha shtigjet janë relative, prandaj webfaqja punon në nënadresë
(`https://<perdoruesi>.github.io/grafika-inxhinierike/`), në server lokal dhe e hapur drejtpërdrejt si fajll.

---

## 2. Ekzekutimi lokal

Nuk duhet instaluar asgjë. Hape `index.html` në shfletues ose nise një server statik nga rrënja:

```bash
python3 -m http.server 8000
# pastaj hap http://localhost:8000/
```

Testi i plotë, saktësisht si në GitHub Pages (nënadresa `/grafika-inxhinierike/`):

```bash
pip install playwright && playwright install chromium
python3 tools/testo-shfletues.py
```

---

## 3. Publikimi në GitHub Pages

1. Në dosjen lokale të repozitorit `grafika-inxhinierike` **fshi gjithçka përveç dosjes `.git/`**, pastaj
   kopjo aty përmbajtjen e ZIP-it. (Kështu nuk mbeten fajlla të vjetër që nuk përdoren më, si `style.css`
   e versionit të parë.)
2. Regjistro dhe dërgo ndryshimet – `git add -A` regjistron edhe fajllat e fshirë:
   ```bash
   git add -A
   git commit -m "Grafika Inxhinierike: galeria dhe 87 animacione me navigim të drejtpërdrejtë"
   git push
   ```
3. **Settings → Pages → Build and deployment → Source: *Deploy from a branch***, dega `main`, dosja `/ (root)`.
   Pas 1–2 minutash webfaqja është në `https://<perdoruesi>.github.io/grafika-inxhinierike/`.
4. (Opsionale) Publikimi përmes GitHub Actions: te *Settings → Pages* zgjidh *Source: GitHub Actions*,
   pastaj *Actions → „Kontrollo dhe publiko“ → Run workflow*. Kontrolli i të njëjtit workflow ekzekutohet
   vetvetiu në çdo push (katalogu, navigimi, lidhjet) dhe nuk publikon asgjë.

Adresat e vjetra `grafika-inxhinierike/iii-01.html` … `iii-22.html` ridrejtohen te animacionet përkatëse,
`grafika-inxhinierike/index.html` te grupi Vizatimi Teknik i galerisë. Adresat e animacioneve
(`animacione/GI-III-01.html` …) janë të pandryshuara.

---

## 4. Si shtohet një animacion i ri

1. **Animacioni:** kopjoje në `animacione/` me emër sipas konventës – `GI-<ushtrimi>-<nr>.html` (Ndërtimi i projeksioneve),
   `GI-DK-<ushtrimi>-<nr>.html` (Dimensionimi konstruktiv, me stilin e navigimit nga `GI-DK-I-02.html`),
   `GD-<ushtrimi>-<nr>.html` (libri i dytë), `<prefiksi i temës>-<nr>.html` (ligjëratat, p.sh. `ZH-11.html`).
   Emrat janë **case-sensitive** në GitHub Pages. Në vendin ku duhet të dalin butonat, animacioni duhet ta ketë
   elementin bosh
   ```html
   <nav class="nav-anim" aria-label="Navigimi"></nav>
   ```
   bashkë me stilin e tij `<style id="nav-css">…</style>` – kopjoji nga një animacion ekzistues me të njëjtin
   motor (GI/ZH, GD I–IV, GD V ose GD VI). Te GD VI merre stilin nga `GD-VI-01.html`: ato faqe janë saktësisht sa
   ekrani dhe rreshtat shtesë të stilit e zvogëlojnë vizatimin për lartësinë e shiritit. Pa ta, butonat e animacionit
   dalin nën skajin e ekranit.
   Te Gjeometria Deskriptive titulli i dritares (`<title>`) është vetëm numri i detyrës, p.sh. `<title>VI.2</title>`.
2. **Miniatura** (~480 px e gjerë): `libri/GD/thumb/<emri>.jpg`, ose në dosjen `fig/` të javës për ligjëratat.
   Nga një faqe e skanuar/fotografuar:
   ```bash
   python3 tools/pastro-skanimet.py faqja.jpg --emrat ii-04 --dalja libri/GD/thumb
   ```
   Kontrolloje me sy: tabela me emrin/numrin e indeksit duhet të jetë hequr.
3. **Numri i hapave** (ruhet në katalog; nën figurë del vetëm te një grup pa `"vetem_numri"`):
   ```bash
   python3 tools/nxirr-hapat.py animacione/GD-II-04.html
   ```
4. **Katalogu:** shto detyrën te `data/katalogu.json`, në listën `detyrat` të ushtrimit/javës përkatëse.
   Renditja në listë është renditja në galeri dhe në butonat «Paraprake / Në vijim».
   ```json
   {
     "numri": "II.4",
     "emri": "Titulli i shkurtër i detyrës",
     "miniatura": "libri/GD/thumb/ii-04.jpg",
     "animacioni": "animacione/GD-II-04.html",
     "hapa": 15
   }
   ```
   Për një animacion pa hapa (Dimensionimi konstruktiv) shkruaj `"hapa": 0`.
   Te grupi me `"nenseksione": true` (sot të dy grupet) çdo njësi e `njesite` është nënseksion me titullin (`emri`) dhe
   rrjetën e vet: detyra e re shtohet te lista `detyrat` e nënseksionit përkatës, p.sh. «Ndërtimi i projeksioneve» te
   Vizatimi Teknik ose «Ndërhyrja e trupave» te Gjeometria Deskriptive.
   Me `"emri": ""` nën figurë shfaqet vetëm numri i detyrës (si VI.1–VI.10).
   Nënseksion i ri: shto te `njesite` e grupit një objekt `{"emri": "Titulli i nënseksionit", "detyrat": [ … ]}`;
   `emri` del si titull mbi rrjetën e nënseksionit, kurse nën figurë vetëm te një grup pa `"vetem_numri"`.
   Grupet e ballinës janë `kategorite` e katalogut – sot `vizatimi-teknik` dhe `gjeometria-deskriptive`:
   ```json
   {
     "id": "gjeometria-deskriptive",
     "emri": "Gjeometria Deskriptive",
     "vetem_numri": true,
     "pa_emra": true,
     "nenseksione": true,
     "burimet": ["Detyrat seminarike nga Gjeometria deskriptive (…)", "Ligjëratat e lëndës (…)"],
     "njesite": [ … ]
   }
   ```
   `emri` është titulli i grupit dhe i butonit, `burimet` shfaqen në fund të ballinës, `"vetem_numri": true`
   (sot te të dy grupet) shfaq nën figurë vetëm numrin e detyrës, `"pa_emra": true` (te Gjeometria Deskriptive) e heq
   emrin edhe nga teksti që del mbi butonat «Paraprake / Në vijim». Një objekt i ri te `kategorite` = një grup
   i ri dhe një buton i ri.
5. **Gjenero dhe kontrollo:**
   ```bash
   python3 tools/build.py        # ballina (kartela e re) dhe ridrejtimet
   python3 tools/navigimi.py     # butonat në animacionin e ri dhe te fqinjët e tij
   python3 tools/kontrollo.py    # lidhjet dhe skedarët
   ```

**Përditësimi i një animacioni ekzistues:** kopjo versionin e ri mbi fajllin në `animacione/` (me të njëjtin emër,
p.sh. `GI-III-05.html`), pastaj `python3 tools/navigimi.py` dhe `python3 tools/kontrollo.py`. `navigimi.py`
zëvendëson vetëm rreshtin `<nav class="nav-anim">…</nav>` me butonat e webfaqes (çfarëdo navigimi të ketë fajlli
i ri) dhe nuk prek asgjë tjetër. Nëse ka ndryshuar numri i hapave, përditëso `hapa` në katalog
(`tools/nxirr-hapat.py`) dhe ekzekuto `python3 tools/build.py`. Nëse versioni i ri nuk e ka fare elementin
`<nav class="nav-anim">` (si fajllat e Ushtrimit VI), shto së pari atë dhe stilin e tij, si te hapi 1.

**Ndryshimi i numrit të një detyre:** `numri` në katalog e ndryshon kartelën dhe butonat «Paraprake / Në vijim». Animacionet
e shënojnë numrin edhe vetë, në titullin e faqes dhe në rreshtin mbi titull (p.sh. «VII.3 · Piramida katrore»); ndryshoje edhe aty.

---

## 5. Zhvillimi i webfaqes

- **Ballina:** shablloni në `tools/build.py` (`ballina()`, `grupi()`, `kartela()`). Çdo kartelë është një lidhje
  e vetme te animacioni dhe ka `id` = emri i animacionit (`<li id="GI-III-05">`), që të gjendet nga «Kthehu te ballina».
- **Stili:** `assets/css/site.css`. `scroll-margin` i kartelave e sjell kartelën ku kthehesh afër mesit të ekranit,
  `:target` e thekson.
- **Sjellja:** `assets/js/site.js` – vetëm filtri i grupeve (`?kategoria=gjeometria-deskriptive` në adresë, që të
  ruhet me «Prapa») dhe kujdesi që kartela ku kthehesh të mos jetë e fshehur nga filtri. Galeria punon edhe pa
  JavaScript.
- **Animacionet:** mënyra `?embed=1` (vetëm skena, pa navigim), aty ku animacioni e ka (GI, ZH, GD I–IV), punon si më parë.
- **Kontrolli:**
  `python3 tools/build.py --check` (katalogu dhe skedarët), `python3 tools/navigimi.py --kontrollo` (butonat në
  animacione përputhen me katalogun), `python3 tools/kontrollo.py` (lidhjet, shkronjat e mëdha/vogla, `#id`-të),
  `python3 tools/testo-shfletues.py` (shfletuesi: 87 kartela, filtrat, 87 animacione × 3 butona, ridrejtimet,
  telefon/tablet/kompjuter).

Varësi të jashtme gjatë ekzekutimit: vetëm fontet Barlow nga Google Fonts (pa internet zëvendësohen me fontet e
sistemit) dhe Google Analytics (ID-ja te `data/katalogu.json` → `lenda.analytics_id`; vendose `null` për ta hequr).

---

## 6. Burimet

- *Detyrat seminarike nga Grafika Inxhinierike* – Prof. Asoc. Dr. Shpetim Lajqi, MSc. Rifat Krasniqi; UP, FIM, 2021 (libri i parë).
- *Detyrat seminarike nga Gjeometria deskriptive* – UP, FIM; arsimtarët e lëndës Prof. dr. Musli Bajraktari, Prof. Ass. Ilir Doçi;
  asistentët Mr. sc. Shpetim Lajqi, MSc. Riad Ramadani; Prishtinë, dhjetor 2009 (libri i dytë).
- Ligjëratat e lëndës (java VIII – zhvillimi i sipërfaqeve të trupave).
