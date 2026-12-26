// Keeps a copy of the game on the device. The web comes first, so a new version is never held back;
// the copy is for when there is no connection. Libraries carry their version in the address: copy first.
const CACHE = 'red-summit-1';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  const lib = url.hostname === 'cdn.jsdelivr.net';
  if (req.method !== 'GET' || (!lib && url.origin !== location.origin)) return;
  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    if (lib) { const kept = await cache.match(req); if (kept) return kept; }
    try {
      const res = await fetch(req);
      if (res.status === 200) cache.put(req, res.clone()).catch(() => {});
      return res;
    } catch (err) {
      const kept = await cache.match(req, { ignoreSearch: true });
      if (kept) return kept;
      throw err;
    }
  })());
});
