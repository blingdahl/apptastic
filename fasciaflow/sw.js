const CACHE_NAME = 'fasciaflow-v1';
const PRECACHE_URLS = [
  './',
  'https://cdn.tailwindcss.com/',
  'https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) =>
      Promise.allSettled(
        // fetch + put, because cache.add() rejects the opaque responses of no-cors requests
        PRECACHE_URLS.map(async (url) => {
          const sameOrigin = new URL(url, self.location).origin === self.location.origin;
          const request = new Request(url, { mode: sameOrigin ? 'same-origin' : 'no-cors' });
          const response = await fetch(request);
          if (response.ok || response.type === 'opaque') await cache.put(request, response);
        })
      )
    ).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k.startsWith('fasciaflow-') && k !== CACHE_NAME).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

async function fetchAndCache(request) {
  const response = await fetch(request);
  if (response.ok || response.type === 'opaque') {
    const cache = await caches.open(CACHE_NAME);
    await cache.put(request, response.clone());
  }
  return response;
}

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET') return;

  // The page itself: network first, so edits show up; cached copy when offline.
  if (request.mode === 'navigate') {
    event.respondWith(
      fetchAndCache(request).catch(async () => (await caches.match(request)) || caches.match('./'))
    );
    return;
  }

  // Everything else: cache first.
  event.respondWith(caches.match(request).then((cached) => cached || fetchAndCache(request)));
});
