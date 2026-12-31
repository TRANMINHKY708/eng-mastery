const CACHE_NAME = "english-mastery-v1.1.0";

function scopedUrl(relPath) {
  return new URL(relPath, self.registration.scope).toString();
}

self.addEventListener("install", (event) => {
  const shell = [
    scopedUrl("./"),
    scopedUrl("./manifest.webmanifest"),
    scopedUrl("./icons/icon.svg"),
    scopedUrl("./icons/icon-192.png"),
    scopedUrl("./icons/icon-512.png"),
  ];
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) => cache.addAll(shell))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const { request } = event;
  if (request.method !== "GET") return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.includes("/api/")) return;

  // Cache-first for hashed assets, icons, and bundled offline JSON
  if (
    url.pathname.includes("/assets/") ||
    url.pathname.includes("/offline-data/") ||
    url.pathname.includes("/icons/")
  ) {
    event.respondWith(
      caches.match(request).then(
        (cached) =>
          cached ||
          fetch(request).then((res) => {
            if (res.ok) {
              const copy = res.clone();
              void caches.open(CACHE_NAME).then((c) => c.put(request, copy));
            }
            return res;
          })
      )
    );
    return;
  }

  // Network-first with scoped SPA fallback for navigations
  if (request.mode === "navigate") {
    event.respondWith(
      fetch(request)
        .then((res) => {
          if (res.ok) {
            const copy = res.clone();
            void caches.open(CACHE_NAME).then((c) => c.put(scopedUrl("./"), copy));
          }
          return res;
        })
        .catch(() => caches.match(scopedUrl("./")) || caches.match(request))
    );
  }
});
