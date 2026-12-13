/* Grafika Inxhinierike – skripti i ballinës
   ------------------------------------------------------------------
   Pa varësi të jashtme. Galeria punon edhe pa JavaScript: çdo kartelë është lidhje e zakonshme
   te animacioni. Skripti shton vetëm:
     1. filtrimin me butonat e kategorive (vetëm brenda ballinës, pa hapur faqe tjetër);
     2. kthimin nga animacioni: «← Kthehu te ballina» hap index.html#<ID> (p.sh. #GI-III-05); kartela
        e asaj detyre del afër mesit të ekranit, e theksuar (scroll-margin dhe :target në site.css). */
(function () {
  'use strict';
  const doc = document;
  const $ = (s, p) => (p || doc).querySelector(s);
  const $$ = (s, p) => Array.from((p || doc).querySelectorAll(s));
  const galeria = $('#galeria');
  if (!galeria) return;

  /* ---------- 1. filtrimi sipas kategorisë ----------
     Kategoria e zgjedhur shënohet në adresë (?kategoria=gjeometria-deskriptive), që të mbetet e zgjedhur
     kur kthehesh me butonin «Prapa» të shfletuesit. */
  const cipat = $$('.cipa', galeria), grupet = $$('.galeria-grupi', galeria), njoftim = $('#galeria-njoftim', galeria);
  const kategorite = new Set(grupet.map(g => g.dataset.kategoria));
  function filtro(kat, ruaj) {
    if (!kategorite.has(kat)) kat = '';
    cipat.forEach(c => c.setAttribute('aria-pressed', String((c.dataset.kategoria || '') === kat)));
    let sa = 0, pershkrim = '';
    grupet.forEach(g => {
      const shfaq = !kat || g.dataset.kategoria === kat;
      g.hidden = !shfaq;
      if (!shfaq) return;
      sa += $$('.rezultatet > li', g).length;
      const t = $('.grupi-titulli', g);
      if (kat && t) pershkrim = t.textContent.trim();
    });
    if (njoftim) njoftim.textContent = kat ? pershkrim + '.' : `Të gjitha ${sa} detyrat dhe materialet.`;
    if (ruaj) { try { history.replaceState(null, '', location.pathname + (kat ? '?kategoria=' + encodeURIComponent(kat) : '') + location.hash); } catch (e) { /* file:// */ } }
  }
  cipat.forEach(c => c.addEventListener('click', () => filtro(c.dataset.kategoria || '', true)));

  /* ---------- 2. kthimi nga animacioni ----------
     Shfletuesi vetë e çon faqen te kartela #<ID> dhe e thekson; skripti kujdeset vetëm që filtri
     i kategorisë të mos e fshehë atë kartelë. */
  function kartelaNeAdrese() {
    let id = '';
    try { id = decodeURIComponent(location.hash.slice(1)); } catch (e) { return null; }
    const li = id && doc.getElementById(id);
    return li && li.tagName === 'LI' && li.closest('.galeria-grupi') ? li : null;
  }
  const kerkuar = new URLSearchParams(location.search).get('kategoria') || '';
  const kartela = kartelaNeAdrese();
  const pershtatet = !kartela || !kerkuar || kartela.closest('.galeria-grupi').dataset.kategoria === kerkuar;
  filtro(pershtatet ? kerkuar : '', !pershtatet);
  window.addEventListener('hashchange', () => {
    const li = kartelaNeAdrese();
    if (li && li.closest('.galeria-grupi').hidden) { filtro('', true); li.scrollIntoView(); }
  });
})();
