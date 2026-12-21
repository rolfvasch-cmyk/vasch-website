/* Bewaart bewust geen pagina's met gegevens op het toestel, alleen de melding dat er geen bereik is. */
self.addEventListener('install', e => e.waitUntil(caches.open(V).then(c => c.addAll(B)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith('vapp-') && x !== V).map(x => caches.delete(x)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.mode === 'navigate' && e.request.method === 'GET') e.respondWith(fetch(e.request).catch(() => caches.match(O)));
});
