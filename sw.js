// Keep one offline copy for both the installed app and the Pages directory URL.
const CACHE = 'red-summit-1';
const home = new URL('./', self.location).href;
const index = new URL('index.html', home).href;
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  const lib = url.hostname === 'cdn.jsdelivr.net';
  if (req.method !== 'GET' || (!lib && url.origin !== location.origin)) return;
  url.search = '';
  const page = url.href === home || url.href === index;
  if (page && req.mode !== 'navigate') return; // version checks must reach the network
  e.respondWith((async () => {
    const cache = await caches.open(CACHE).catch(() => null);
    if (lib && cache) {
      const kept = await cache.match(req);
      if (kept) return kept;
    }
    try {
      // Bypass both the browser's ten-minute HTTP cache and the Pages edge cache.
      if (page) url.searchParams.set('rs', Date.now());
      const res = page ? await fetch(url, {cache:'no-store'}) : await fetch(req);
      if (page && !res.ok) throw new Error('Game unavailable');
      if (cache && res.status === 200) {
        e.waitUntil(cache.put(page ? index : req, res.clone()).catch(() => {}));
      }
      return res;
    } catch (err) {
      if (!cache) throw err;
      const opt = {ignoreSearch:true};
      const kept = page ? await cache.match(index,opt) || await cache.match(home,opt) : await cache.match(req,opt);
      if (kept) return kept;
      throw err;
    }
  })());
});
