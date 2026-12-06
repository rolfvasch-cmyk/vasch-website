/* Van Asch – pagina bewerken op de pagina zelf (alleen voor beheerders) */
(function () {
  var VE = window.VE, D = document, main = D.getElementById('main'), tpl = D.getElementById('ve-src');
  if (!VE || !main || !tpl) return;

  /* bron (zonder scripts uit te voeren of afbeeldingen te laden) */
  var doc = D.implementation.createHTMLDocument('');
  var model = doc.createElement('div');
  model.appendChild(doc.importNode(tpl.content, true));
  var maxId = 0;
  model.querySelectorAll('[data-ve]').forEach(function (e) { maxId = Math.max(maxId, +e.getAttribute('data-ve')); });
  function M(el) { var id = el && el.getAttribute && el.getAttribute('data-ve'); return id ? model.querySelector('[data-ve="' + id + '"]') : null; }

  var dirty = new Set(), changed = false;
  D.documentElement.classList.add('ve-on');

  function mk(tag, cls, html) { var e = D.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }

  /* ---------- werkbalk ---------- */
  var bar = mk('div', 've-ui ve-top');
  bar.innerHTML = '<span class="ve-logo">Visueel bewerken</span>' +
    '<span class="ve-hint">Klik op een tekst om te typen. Beweeg over een foto of blok voor meer opties.</span>' +
    '<span class="ve-st" aria-live="polite"></span>' +
    '<button type="button" class="ve-b ve-add">+ Blok toevoegen</button>' +
    (VE.draft ? '<button type="button" class="ve-b ve-drop">Concept weggooien</button>' : '') +
    (VE.custom ? '<button type="button" class="ve-b ve-reset">Origineel terugzetten</button>' : '') +
    (VE.seo ? '<a class="ve-b" href="' + VE.seo + '">SEO (Yoast)</a>' : '') +
    '<a class="ve-b ve-stop" href="' + VE.view + '">Stoppen</a>' +
    '<button type="button" class="ve-b ve-draftb"' + (VE.draft ? '' : ' disabled') + '>Concept opslaan</button>' +
    '<button type="button" class="ve-b ve-save"' + (VE.draft ? '' : ' disabled') + '>Publiceren</button>';
  D.body.appendChild(bar);
  var st = bar.querySelector('.ve-st'), save = bar.querySelector('.ve-save'), draftb = bar.querySelector('.ve-draftb');
  if (VE.draft) st.textContent = 'U bekijkt uw concept (nog niet live)';
  function mark() { changed = true; save.disabled = false; draftb.disabled = false; st.textContent = 'Niet opgeslagen wijzigingen'; }

  /* ---------- teksten ---------- */
  function hasText(el) { for (var i = 0; i < el.childNodes.length; i++) { var n = el.childNodes[i]; if (n.nodeType === 3 && n.nodeValue.trim()) return true; } return false; }
  function setup(root) {
    root.querySelectorAll('[data-ve]').forEach(function (el) {
      if (el.closest('svg,script,.ve-ui,select,button')) return;
      if (el.matches('input,textarea,option,video,img,svg,select,button')) return;
      if (!hasText(el) || !M(el)) return;
      var up = el.parentElement && el.parentElement.closest('[contenteditable="true"]');
      if (up && main.contains(up)) return;
      el.setAttribute('contenteditable', 'true');
      el.classList.add('ve-t');
    });
  }
  setup(main);
  main.addEventListener('input', function (e) { var el = e.target.closest && e.target.closest('[contenteditable="true"]'); if (el) { dirty.add(el); mark(); } });
  main.addEventListener('paste', function (e) {
    if (!e.target.closest || !e.target.closest('[contenteditable="true"]')) return;
    e.preventDefault(); var t = (e.clipboardData || window.clipboardData).getData('text/plain');
    D.execCommand('insertText', false, t);
  });
  main.addEventListener('keydown', function (e) {
    var el = e.target.closest && e.target.closest('[contenteditable="true"]'); if (!el) return;
    if (e.key === 'Enter') { e.preventDefault(); if (!/^H\d$/.test(el.tagName)) D.execCommand('insertLineBreak'); }
    if (e.key === ' ' && el.closest('summary')) { e.preventDefault(); D.execCommand('insertText', false, ' '); }
  });

  /* ---------- links ---------- */
  var lp = mk('div', 've-ui ve-pop');
  lp.innerHTML = '<label>Link naar<input type="text"></label><button type="button" class="ve-b ve-ok">Toepassen</button><button type="button" class="ve-b ve-x">Sluiten</button>';
  D.body.appendChild(lp); var lpA = null, lpIn = lp.querySelector('input');
  function place(el, box, dy) { var r = box.getBoundingClientRect(); el.style.top = (r.top + scrollY + (dy || 0)) + 'px'; el.style.left = Math.max(8, Math.min(r.left + scrollX, innerWidth - el.offsetWidth - 12)) + 'px'; }
  main.addEventListener('click', function (e) {
    var a = e.target.closest('a');
    if (a && main.contains(a)) {
      e.preventDefault();
      lpA = a; lpIn.value = a.getAttribute('href') || ''; lp.classList.add('on'); place(lp, a, a.offsetHeight + 6);
    }
    var f = e.target.closest('form'); if (f) e.preventDefault();
  }, true);
  main.addEventListener('submit', function (e) { e.preventDefault(); }, true);
  lp.querySelector('.ve-x').onclick = function () { lp.classList.remove('on'); };
  lp.querySelector('.ve-ok').onclick = function () {
    if (!lpA) return; var v = lpIn.value.trim(); lpA.setAttribute('href', v);
    var m = M(lpA); if (m) m.setAttribute('href', v); lp.classList.remove('on'); mark();
  };

  /* ---------- afbeeldingen ---------- */
  var ib = mk('div', 've-ui ve-img', '<button type="button" class="ve-b">Foto wijzigen</button><button type="button" class="ve-b ve-alt">Omschrijving</button>');
  D.body.appendChild(ib); var curImg = null;
  function imgOf(t) {
    if (!t || !t.closest || t.closest('.ve-ui') || !main.contains(t)) return null;
    if (t.tagName === 'IMG') return t;
    for (var el = t; el && el !== main; el = el.parentElement) {
      var ims = el.querySelectorAll ? el.querySelectorAll('img[data-ve]') : [];
      if (ims.length === 1 && el.offsetHeight < 900) return ims[0];
      if (ims.length > 1) return null;
    }
    return null;
  }
  main.addEventListener('mouseover', function (e) {
    var im = imgOf(e.target);
    if (im && im.offsetWidth > 60) { curImg = im; ib.classList.add('on'); place(ib, im, 10); ib.style.left = (im.getBoundingClientRect().left + scrollX + 10) + 'px'; }
  });
  ib.querySelector('.ve-b').onclick = function () {
    if (!curImg || !window.wp || !wp.media) { alert('De mediabibliotheek kon niet worden geladen.'); return; }
    var img = curImg, fr = wp.media({ title: 'Kies een foto', button: { text: 'Deze foto gebruiken' }, library: { type: 'image' }, multiple: false });
    fr.on('select', function () {
      var a = fr.state().get('selection').first().toJSON();
      var url = a.sizes && a.sizes.large ? a.sizes.large.url : a.url;
      img.src = url; img.removeAttribute('srcset'); if (a.alt) img.alt = a.alt;
      var m = M(img); if (m) { m.setAttribute('src', url); m.removeAttribute('srcset'); m.setAttribute('alt', img.alt); }
      mark();
    });
    fr.open();
  };
  ib.querySelector('.ve-alt').onclick = function () {
    if (!curImg) return; var v = prompt('Omschrijving van de foto (voor Google en slechtzienden):', curImg.alt || '');
    if (v === null) return; curImg.alt = v; var m = M(curImg); if (m) m.setAttribute('alt', v); mark();
  };

  /* ---------- blokken en onderdelen ---------- */
  var sb = mk('div', 've-ui ve-blk', '<span class="ve-tag">Blok</span><button type="button" data-a="add" title="Nieuw blok hieronder">+ Blok</button><button type="button" data-a="up" title="Omhoog">↑</button><button type="button" data-a="down" title="Omlaag">↓</button><button type="button" data-a="dup" title="Kopiëren">Kopie</button><button type="button" data-a="del" title="Verwijderen">Verwijder</button>');
  var it = mk('div', 've-ui ve-blk ve-it', '<span class="ve-tag">Onderdeel</span><button type="button" data-a="up" title="Naar voren">←</button><button type="button" data-a="down" title="Naar achteren">→</button><button type="button" data-a="dup" title="Kopiëren">Kopie</button><button type="button" data-a="del" title="Verwijderen">Verwijder</button>');
  D.body.appendChild(sb); D.body.appendChild(it);
  var curSec = null, curIt = null, outl = mk('div', 've-ui ve-outl'); D.body.appendChild(outl);
  function key(el) { return el.tagName + '.' + (el.classList[0] || ''); }
  function repeatable(t) {
    for (var el = t; el && el !== main; el = el.parentElement) {
      if (!el.hasAttribute || !el.hasAttribute('data-ve') || el.closest('svg')) continue;
      var par = el.parentElement; if (!par || par === main) break;
      var k = key(el), n = 0;
      for (var i = 0; i < par.children.length; i++) if (key(par.children[i]) === k) n++;
      if (n >= 2 && el.offsetWidth > 60 && el.offsetHeight > 24) return el;
    }
    return null;
  }
  main.addEventListener('mouseover', function (e) {
    if (e.target.closest('.ve-ui')) return;
    var s = e.target.closest('#main > [data-ve]');
    if (s && s !== curSec && s.offsetHeight > 30) { curSec = s; var r = s.getBoundingClientRect(); sb.classList.add('on'); sb.style.top = (r.top + scrollY + 8) + 'px'; sb.style.left = (r.right + scrollX - sb.offsetWidth - 8) + 'px'; }
    var x = repeatable(e.target);
    if (x) {
      curIt = x; var q = x.getBoundingClientRect(); it.classList.add('on');
      it.style.top = Math.max(q.top + scrollY - 34, 0) + 'px'; it.style.left = (q.left + scrollX) + 'px';
      outl.style.cssText = 'top:' + (q.top + scrollY) + 'px;left:' + (q.left + scrollX) + 'px;width:' + q.width + 'px;height:' + q.height + 'px';
      outl.classList.add('on');
    }
  });
  function sib(el, dir) { var s = dir < 0 ? el.previousElementSibling : el.nextElementSibling; while (s && !s.hasAttribute('data-ve')) s = dir < 0 ? s.previousElementSibling : s.nextElementSibling; return s; }
  function renumber(mc, lc) {
    var map = {};
    [mc].concat([].slice.call(mc.querySelectorAll('[data-ve]'))).forEach(function (n) { var nw = String(++maxId); map[n.getAttribute('data-ve')] = nw; n.setAttribute('data-ve', nw); });
    [lc].concat([].slice.call(lc.querySelectorAll('[data-ve]'))).forEach(function (n) { var o = n.getAttribute('data-ve'); if (map[o]) n.setAttribute('data-ve', map[o]); else n.removeAttribute('data-ve'); });
  }
  function act(el, a) {
    if (a === 'add') { openLib(el); return; }
    if (!el) return; var m = M(el); if (!m) { alert('Dit onderdeel kan hier niet worden aangepast.'); return; }
    if (a === 'up' || a === 'down') {
      var o = sib(el, a === 'up' ? -1 : 1); if (!o) return; var mo = M(o); if (!mo) return;
      if (a === 'up') { el.parentNode.insertBefore(el, o); m.parentNode.insertBefore(m, mo); }
      else { el.parentNode.insertBefore(o, el); m.parentNode.insertBefore(mo, m); }
    } else if (a === 'dup') {
      var mc = m.cloneNode(true), lc = el.cloneNode(true);
      lc.querySelectorAll('[contenteditable]').forEach(function (n) { n.removeAttribute('contenteditable'); n.classList.remove('ve-t'); });
      lc.removeAttribute('contenteditable'); lc.classList.remove('ve-t');
      renumber(mc, lc);
      m.parentNode.insertBefore(mc, m.nextSibling); el.parentNode.insertBefore(lc, el.nextSibling);
      setup(lc.parentNode); if (lc.hasAttribute('data-ve') && hasText(lc)) { lc.setAttribute('contenteditable', 'true'); lc.classList.add('ve-t'); }
    } else if (a === 'del') {
      if (!confirm('Dit onderdeel verwijderen? Na opslaan is het weg van de pagina.')) return;
      el.remove(); m.remove(); outl.classList.remove('on'); it.classList.remove('on'); sb.classList.remove('on'); curSec = null;
    }
    mark();
  }
  sb.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) act(curSec, b.dataset.a); });
  it.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) act(curIt, b.dataset.a); });

  /* ---------- opslaan ---------- */
  function clean(n) {
    n.querySelectorAll('[contenteditable]').forEach(function (x) { x.removeAttribute('contenteditable'); });
    n.querySelectorAll('.ve-t').forEach(function (x) { x.classList.remove('ve-t'); if (!x.classList.length) x.removeAttribute('class'); });
  }
  function serialize() {
    dirty.forEach(function (el) { if (!el.isConnected) return; var m = M(el); if (!m) return; var c = el.cloneNode(true); clean(c); m.innerHTML = c.innerHTML; });
    var out = model.innerHTML;
    out = out.split(VE.assets).join('{{T}}').split(VE.base + '/').join('{{U}}/');
    return out.replace(/\sdata-ve="\d+"/g, '').replace(/\scontenteditable="true"/g, '');
  }
  function send(mode) {
    if (!VE.rest) { alert('Deze pagina staat nog niet in WordPress. Open eerst één keer het WordPress-beheer.'); return; }
    if (mode === 'publish' && !confirm('De pagina nu live zetten? Bezoekers zien de wijzigingen direct.')) return;
    save.disabled = true; draftb.disabled = true; st.textContent = mode === 'draft' ? 'Concept opslaan…' : 'Publiceren…';
    fetch(VE.rest, { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json', 'X-WP-Nonce': VE.nonce }, body: JSON.stringify({ html: serialize(), mode: mode }) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error(j && j.message || r.status); return j; }); })
      .then(function () {
        changed = false; dirty.clear();
        if (mode === 'draft') { VE.draft = '1'; save.disabled = false; st.textContent = 'Concept opgeslagen ✓ (nog niet live)'; }
        else { VE.draft = ''; st.textContent = 'Gepubliceerd ✓ De pagina is live.'; var d = bar.querySelector('.ve-drop'); if (d) d.remove(); }
      })
      .catch(function (e) { save.disabled = false; draftb.disabled = false; st.textContent = 'Opslaan mislukt: ' + e.message; });
  }
  save.onclick = function () { send('publish'); };
  draftb.onclick = function () { send('draft'); };
  var dropb = bar.querySelector('.ve-drop');
  if (dropb) dropb.onclick = function () {
    if (!confirm('Het concept weggooien? De live pagina blijft zoals hij is.')) return;
    fetch(VE.rest + (VE.rest.indexOf('?') < 0 ? '?' : '&') + 'what=draft', { method: 'DELETE', credentials: 'same-origin', headers: { 'X-WP-Nonce': VE.nonce } })
      .then(function (r) { if (!r.ok) throw new Error(r.status); changed = false; location.reload(); })
      .catch(function (e) { st.textContent = 'Weggooien mislukt: ' + e.message; });
  };

  /* ---------- blokkenbibliotheek ---------- */
  var ARW = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  var LIB = [
    ['Tekst met titel', 'Titel links, tekst rechts', '<section class="x-sec"><div class="c x-split"><div><h2>Uw titel</h2></div><div><p class="x-lead">Een korte inleiding van een of twee zinnen.</p><p>Hier komt de uitleg. Klik op de tekst om hem aan te passen.</p></div></div></section>'],
    ['Tekst met foto', 'Tekst, knop en een foto ernaast', '<section class="x-sec"><div class="c x-hg"><div><h2>Uw titel</h2><p class="x-lead">Vertel hier wat u doet en waarom de klant voor Van Asch kiest.</p><ul class="x-ticks"><li>Vaste prijs vooraf</li><li>Eigen gecertificeerde monteurs</li><li>24/7 storingsdienst</li></ul><div class="x-act"><a class="btn btn-cta" href="{{U}}/offerte/">Offerte aanvragen</a></div></div><div class="x-img"><img src="{{T}}/img/meterkast-installatie.webp" alt="Werk van Van Asch Elektrotechniek" loading="lazy"></div></div></section>'],
    ['Drie kaarten', 'Drie diensten of punten met een link', '<section class="x-sec x-sec--stone"><div class="c"><div class="x-head"><h2>Uw titel</h2><p class="x-lead">Een korte inleiding.</p></div><div class="x-cards"><a class="x-card" href="{{U}}/groepenkast-vervangen/"><span class="x-card-t"><b>Groepenkast vervangen</b><small>Korte omschrijving.</small></span>' + ARW + '</a><a class="x-card" href="{{U}}/keuken-voorbereiden/"><span class="x-card-t"><b>Keuken voorbereiden</b><small>Korte omschrijving.</small></span>' + ARW + '</a><a class="x-card" href="{{U}}/thuisbatterij/"><span class="x-card-t"><b>Thuisbatterij</b><small>Korte omschrijving.</small></span>' + ARW + '</a></div></div></section>'],
    ['Foto\'s', 'Drie foto\'s met een onderschrift', '<section class="x-sec"><div class="c"><div class="x-head"><h2>Uit ons werk</h2></div><div class="pf-g pf-g3"><figure><img src="{{T}}/img/meterkast-nieuw.webp" alt="Nieuwe meterkast" loading="lazy"><figcaption><b>Titel foto</b>Korte uitleg.</figcaption></figure><figure><img src="{{T}}/img/groepenkast-abb.webp" alt="Groepenkast" loading="lazy"><figcaption><b>Titel foto</b>Korte uitleg.</figcaption></figure><figure><img src="{{T}}/img/thuisbatterij-installatie.webp" alt="Thuisbatterij" loading="lazy"><figcaption><b>Titel foto</b>Korte uitleg.</figcaption></figure></div></div></section>'],
    ['Veelgestelde vragen', 'Vragen die openklappen', '<section class="x-sec x-sec--stone"><div class="c x-split"><div><h2>Veelgestelde vragen</h2></div><div class="x-faq"><details><summary>Uw eerste vraag?</summary><p>Het antwoord op de vraag.</p></details><details><summary>Uw tweede vraag?</summary><p>Het antwoord op de vraag.</p></details><details><summary>Uw derde vraag?</summary><p>Het antwoord op de vraag.</p></details></div></div></section>'],
    ['Opvallende balk', 'Korte melding met link', '<section class="x-sec x-sec--tight"><div class="c"><a class="x-strip" href="{{U}}/meterkast-check/"><span class="x-strip-t"><b>Uw opvallende zin</b><span>Een korte toelichting.</span></span></a></div></section>'],
    ['Knoppenbalk', 'Groene balk met offerte en telefoon', '<section class="x-cta"><div class="c"><h2>Hulp nodig van een elektricien?</h2><div class="x-cta-b"><a class="btn btn-cta" href="{{U}}/offerte/">Offerte aanvragen</a><a class="x-cta-tel" href="tel:+31853039293">085 303 92 93</a></div></div></section>']
  ];
  var lib = mk('div', 've-ui ve-lib');
  lib.innerHTML = '<div class="ve-lib-in"><div class="ve-lib-h"><b>Blok toevoegen</b><button type="button" class="ve-b ve-x">Sluiten</button></div><p>Kies een blok. Het komt onder het gekozen blok te staan; daarna past u tekst, foto\'s en links aan.</p><div class="ve-lib-g">' +
    LIB.map(function (b, i) { return '<button type="button" class="ve-lib-o" data-i="' + i + '"><b>' + b[0] + '</b><span>' + b[1] + '</span></button>'; }).join('') + '</div></div>';
  D.body.appendChild(lib); var libAfter = null;
  function openLib(after) { libAfter = after || null; lib.classList.add('on'); }
  lib.querySelector('.ve-x').onclick = function () { lib.classList.remove('on'); };
  lib.addEventListener('click', function (e) { if (e.target === lib) lib.classList.remove('on'); var o = e.target.closest('.ve-lib-o'); if (o) { insertBlock(LIB[+o.dataset.i][2], libAfter); lib.classList.remove('on'); } });
  bar.querySelector('.ve-add').onclick = function () { openLib(curSec); };
  function insertBlock(html, after) {
    var holder = doc.createElement('div'); holder.innerHTML = html; var src = holder.firstElementChild;
    [src].concat([].slice.call(src.querySelectorAll('*'))).forEach(function (n) { n.setAttribute('data-ve', String(++maxId)); });
    var live = D.importNode(src, true);
    [live].concat([].slice.call(live.querySelectorAll('*'))).forEach(function (n) {
      ['src', 'href'].forEach(function (a) { var v = n.getAttribute(a); if (v) n.setAttribute(a, v.split('{{T}}').join(VE.assets).split('{{U}}').join(VE.base)); });
    });
    var ma = after && M(after);
    if (after && ma && after.parentNode === main) { main.insertBefore(live, after.nextSibling); ma.parentNode.insertBefore(src, ma.nextSibling); }
    else {
      var last = main.querySelector(':scope > section.x-cta:last-of-type');
      var ml = last && M(last);
      if (last && ml) { main.insertBefore(live, last); ml.parentNode.insertBefore(src, ml); } else { main.appendChild(live); model.appendChild(src); }
    }
    setup(live); mark();
    live.scrollIntoView({ behavior: 'smooth', block: 'center' });
    live.classList.add('ve-new'); setTimeout(function () { live.classList.remove('ve-new'); }, 2200);
  }
  var rs = bar.querySelector('.ve-reset');
  if (rs) rs.onclick = function () {
    if (!confirm('Alle eigen aanpassingen op deze pagina weghalen en de oorspronkelijke versie terugzetten?')) return;
    fetch(VE.rest, { method: 'DELETE', credentials: 'same-origin', headers: { 'X-WP-Nonce': VE.nonce } })
      .then(function (r) { if (!r.ok) throw new Error(r.status); changed = false; location.reload(); })
      .catch(function (e) { st.textContent = 'Terugzetten mislukt: ' + e.message; });
  };
  addEventListener('beforeunload', function (e) { if (changed) { e.preventDefault(); e.returnValue = ''; } });
})();
