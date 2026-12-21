(function () {
  'use strict';
  var MAX = 2400; // langste zijde in pixels: kleine lettertjes op een bon blijven leesbaar

  function getal(t) {
    t = String(t).replace(/[\s€]/g, '');
    if (!t) return null;
    if (t.indexOf(',') > -1) t = t.replace(/\./g, '').replace(',', '.');
    else if (/^-?[1-9]\d{0,2}(\.\d{3})+$/.test(t)) t = t.replace(/\./g, '');
    var n = Number(t);
    return isFinite(n) ? n : null;
  }
  function nl(n, vast) { return vast ? n.toFixed(2).replace('.', ',') : String(Math.round(n * 100) / 100).replace('.', ','); }

  /* Foto verkleinen; lukt dat niet, dan gaat het origineel mee */
  function verklein(f) {
    if (!/^image\//.test(f.type) || f.size < 1200000) return Promise.resolve(f);
    return new Promise(function (klaar) {
      var u = URL.createObjectURL(f), i = new Image();
      i.onerror = function () { URL.revokeObjectURL(u); klaar(f); };
      i.onload = function () {
        var s = Math.min(1, MAX / Math.max(i.naturalWidth, i.naturalHeight)), c = document.createElement('canvas');
        c.width = Math.round(i.naturalWidth * s); c.height = Math.round(i.naturalHeight * s);
        var x = c.getContext('2d');
        URL.revokeObjectURL(u);
        if (!x) return klaar(f);
        x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(i, 0, 0, c.width, c.height);
        c.toBlob(function (b) { klaar(b && b.size < f.size ? new File([b], f.name.replace(/\.\w+$/, '') + '.jpg', { type: 'image/jpeg' }) : f); }, 'image/jpeg', 0.85);
      };
      i.src = u;
    });
  }

  /* installeren als app + melding als er geen bereik is */
  var man = document.querySelector('link[rel=manifest]');
  if ('serviceWorker' in navigator && man) navigator.serviceWorker.register(man.href.replace('manifest.json', 'sw.js')).catch(function () {});
  addEventListener('beforeinstallprompt', function (e) {
    var p = document.querySelector('[data-installeer]');
    if (!p) return;
    e.preventDefault(); p.hidden = false;
    p.firstChild.onclick = function () { e.prompt(); p.hidden = true; };
  });
  document.querySelectorAll('select[data-direct]').forEach(function (s) {
    s.form.querySelector('button').hidden = true;
    s.addEventListener('change', function () { s.form.submit(); });
  });

  document.querySelectorAll('form[data-vraag]').forEach(function (f) {
    f.addEventListener('submit', function (e) { if (!confirm(f.dataset.vraag)) e.preventDefault(); });
  });

  document.querySelectorAll('form[data-stuur]').forEach(function (form) {
    var knop = form.querySelector('.btn-groot'), fout = form.querySelector('.fout'), lijst = form.querySelector('[data-nieuw]');
    var bestanden = [], bezig = Promise.resolve(), gewijzigd = false, tekst = knop.textContent;
    var el = form.elements;

    function meld(t) { fout.textContent = t; fout.hidden = !t; if (t) fout.scrollIntoView({ block: 'center' }); }

    if (lijst) {
      var cam = form.querySelector('[data-camera]');
      if (matchMedia('(pointer:coarse)').matches) cam.hidden = false;
      form.querySelectorAll('input[type=file]').forEach(function (inp) {
        inp.addEventListener('change', function () {
          var gekozen = Array.from(inp.files);
          inp.value = '';
          gewijzigd = true; fout.hidden = true;
          gekozen.forEach(function (f) {
            bezig = bezig.then(function () { return verklein(f); }).then(toon);
          });
        });
      });
    }
    function toon(f) {
      bestanden.push(f);
      var li = document.createElement('li'), v, u;
      function doc() { var d = document.createElement('span'); d.className = 'doc'; d.textContent = f.name; return d; }
      if (/^image\//.test(f.type)) {
        v = document.createElement('img'); u = URL.createObjectURL(f); v.alt = f.name;
        v.onerror = function () { v.replaceWith(doc()); };
        v.src = u;
      } else v = doc();
      var weg = document.createElement('button');
      weg.type = 'button'; weg.textContent = 'Weghalen';
      weg.onclick = function () { bestanden.splice(bestanden.indexOf(f), 1); li.remove(); if (u) URL.revokeObjectURL(u); };
      li.append(v, weg); lijst.append(li);
    }

    /* btw uitrekenen */
    if (form.dataset.soort === 'bon') {
      var btw = function () {
        var b = getal(el.bedrag.value), t = el.tarief.value;
        if (t === '0' || t === 'verlegd') el.btw.value = b === null ? '' : '0,00';
        else if (t !== 'gemengd') el.btw.value = b === null ? '' : nl(b * t / (100 + Number(t)), true);
      };
      el.bedrag.addEventListener('input', btw); el.tarief.addEventListener('change', btw);
    }
    if (form.dataset.soort === 'agenda') {
      var heel = function () { form.querySelectorAll('[data-tijd]').forEach(function (l) { l.hidden = el.hele_dag.checked; }); };
      var begin = el.datum.value;
      el.hele_dag.addEventListener('change', heel); heel();
      el.soort.addEventListener('change', function () { if (el.soort.value === 'vrij') { el.hele_dag.checked = true; heel(); } });
      el.datum.addEventListener('change', function () { if (el.einddatum.value === begin || el.einddatum.value < el.datum.value) el.einddatum.value = el.datum.value; begin = el.datum.value; });
    }
    if (form.dataset.soort === 'km') {
      var km = function () { var a = getal(el.begin.value), b = getal(el.eind.value); if (a !== null && b !== null && b >= a) el.aantal.value = nl(b - a); };
      el.begin.addEventListener('input', km); el.eind.addEventListener('input', km);
    }

    form.addEventListener('input', function () { gewijzigd = true; fout.hidden = true; });
    addEventListener('beforeunload', function (e) { if (gewijzigd) e.preventDefault(); });

    function stuur(opnieuw) {
      var d = new FormData(form);
      d.delete('bestanden[]');
      bestanden.forEach(function (f) { d.append('bestanden[]', f, f.name); });
      return fetch(form.action, { method: 'POST', body: d, headers: { 'X-Vapp': '1' }, credentials: 'same-origin' }).then(function (r) {
        return r.json().catch(function () { throw new Error('De server gaf een onverwacht antwoord. Je invoer staat er nog, probeer het opnieuw.'); });
      }, function () {
        throw new Error('Geen verbinding. Je invoer staat er nog: laat deze pagina open en probeer het opnieuw als je bereik hebt.');
      }).then(function (j) {
        if (j.naar) { gewijzigd = false; location.href = j.naar; return; }
        if (j.nonce && !opnieuw) { el._n.value = j.nonce; return stuur(true); }
        throw new Error(j.fout || 'Opslaan is niet gelukt.');
      });
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (knop.disabled) return;
      meld(''); knop.disabled = true; knop.textContent = 'Bezig met opslaan';
      bezig.then(function () { return stuur(false); }).catch(function (x) { knop.disabled = false; knop.textContent = tekst; meld(x.message); });
    });
    /* terug via de browser: knop weer bruikbaar */
    addEventListener('pageshow', function (e) { if (e.persisted) { knop.disabled = false; knop.textContent = tekst; } });
  });
})();
