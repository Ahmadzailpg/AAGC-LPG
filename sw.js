const CACHE_NAME = 'aagc-enterprise-pwa-v2';
const CACHE_FILES = [
  '/AAGC-LPG/',
  '/AAGC-LPG/index.html',
  '/AAGC-LPG/AAGC_Phase1_VIP_Core.html',
  '/AAGC-LPG/AAGC_Phase2_Operations_Sales.html',
  '/AAGC-LPG/AAGC_Phase3_HR_Guarantee_Discipline.html',
  '/AAGC-LPG/AAGC_Phase4_MasterBots_StealthBackup.html',
  '/AAGC-LPG/aagc_sync.js',
  '/AAGC-LPG/manifest.json',
  '/AAGC-LPG/icon-192.png',
  '/AAGC-LPG/icon-512.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(CACHE_FILES))
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request).then((cached) => {
      return cached || fetch(event.request).then((response) => {
        return caches.open(CACHE_NAME).then((cache) => {
          if (event.request.method === 'GET' && response.status === 200) {
            cache.put(event.request, response.clone());
          }
          return response;
        });
      }).catch(() => cached);
    })
  );
});

// همگام‌سازی خودکار پس‌زمینه هنگام بازگشت اینترنت (Background Sync)
self.addEventListener('sync', (event) => {
  if (event.tag === 'aagc-offline-sync') {
    event.waitUntil(
      self.clients.matchAll().then((clients) => {
        clients.forEach((client) => client.postMessage({ type: 'TRIGGER_SYNC' }));
      })
    );
  }
});

// همگام‌سازی دوره‌ای (Periodic Sync)
self.addEventListener('periodicsync', (event) => {
  if (event.tag === 'aagc-periodic-check') {
    event.waitUntil(
      self.clients.matchAll().then((clients) => {
        clients.forEach((client) => client.postMessage({ type: 'TRIGGER_SYNC' }));
      })
    );
  }
});

// اعلان‌ های فوری (Push Notifications)
self.addEventListener('push', (event) => {
  const data = event.data ? event.data.text() : 'گزارش جدید در سیستم AAGC ثبت شد.';
  event.waitUntil(
    self.registration.showNotification('شرکت گاز مایع امین‌ الله احمدزی (AAGC)', {
      body: data,
      icon: '/AAGC-LPG/icon-192.png',
      badge: '/AAGC-LPG/icon-192.png',
      dir: 'rtl',
      lang: 'fa-AF'
    })
  );
});
