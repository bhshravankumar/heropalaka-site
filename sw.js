/* HERO Palaka without internet. build.py writes sw.js from sw.src.js – change sw.src.js, never sw.js.
   Pages: the newest from the internet, the kept one when there is none (or it is very slow). Pictures, games and voice: kept after the first use.
   Nothing is downloaded before a child plays it, so it does not eat mobile data. */
const C = 'hp-1', FIRST = ["/", "/assets/site.css?v=800d0e32", "/assets/site.js?v=62aaa3f1", "/assets/lines.js?v=ab7c449e", "/assets/img/logo-mark-96.webp", "/favicon.png"];
const okay = r => r && r.status === 200 && !r.redirected && r.type === 'basic';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll(FIRST))); });
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())));

async function put(req, res) {
  const c = await caches.open(C), u = new URL(req.url || req, location.origin);
  await c.put(u.href, res);
  if (u.searchParams.has('v')) for (const k of await c.keys(u.href, { ignoreSearch: true })) if (k.url !== u.href) await c.delete(k);      // the older version goes
}
async function pageOf(e) {
  const u = new URL(e.request.url), key = u.origin + u.pathname, c = await caches.open(C);
  const net = fetch(u.href, { cache: 'no-cache', redirect: 'manual' }).then(r => { if (okay(r)) e.waitUntil(put(key, r.clone())); return r; });
  e.waitUntil(net.catch(() => {}));
  const kept = await c.match(key);
  if (!kept) return net.catch(async () => (await c.match(u.origin + '/')) || Response.error());
  return Promise.race([net.catch(() => kept), new Promise(r => setTimeout(() => r(kept), 4000))]);
}
async function part(req, whole) {            // sound is asked for in pieces (Safari insists on it): cut the piece from the kept file
  const m = /bytes=(\d+)-(\d*)/.exec(req.headers.get('range') || ''); if (!m) return whole;
  const b = await whole.arrayBuffer(), a = +m[1], z = m[2] ? Math.min(+m[2], b.byteLength - 1) : b.byteLength - 1;
  if (a > z) return new Response(null, { status: 416, headers: { 'Content-Range': 'bytes */' + b.byteLength } });
  return new Response(b.slice(a, z + 1), { status: 206, headers: { 'Content-Type': whole.headers.get('Content-Type') || 'audio/mpeg', 'Content-Range': `bytes ${a}-${z}/${b.byteLength}`, 'Content-Length': String(z - a + 1), 'Accept-Ranges': 'bytes' } });
}
async function file(e) {
  const req = e.request, c = await caches.open(C), u = new URL(req.url);
  const kept = await c.match(u.href);
  if (kept) return part(req, kept);
  try { const r = await fetch(u.href); if (okay(r)) { const copy = r.clone(); e.waitUntil(put(u.href, copy).catch(() => {})); return part(req, r); } return r; }
  catch (x) { const old = await c.match(u.href, { ignoreSearch: true }); if (old) return part(req, old); return Response.error(); }
}
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (e.request.mode === 'navigate') { if (!/\.\w+$/.test(u.pathname)) e.respondWith(pageOf(e)); return; }
  if (/^\/assets\/(?!pdf|share)/.test(u.pathname)) e.respondWith(file(e));
});
self.addEventListener('message', e => { const k = e.data && e.data.keep; if (!Array.isArray(k)) return;
  e.waitUntil((async () => { const c = await caches.open(C); for (const x of k.slice(0, 80)) { const u = new URL(x, location.origin); if (u.origin !== location.origin || /^\/assets\/(pdf|share)/.test(u.pathname) || (u.pathname.includes('.') && !u.pathname.startsWith('/assets/')) || await c.match(u.href)) continue;
    try { const r = await fetch(u.href); if (okay(r)) await put(u.href, r); } catch (_) {} } })()); });
