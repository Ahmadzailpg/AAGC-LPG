const CACHE_NAME = 'aagc-enterprise-pwa-v1';
const CACHE_FILES = [
  './',
  './AAGC_Portal_Hub.html',
  './AAGC_Phase1_VIP_Core.html',
  './AAGC_Phase2_Operations_Sales.html',
  './AAGC_Phase3_HR_Guarantee_Discipline.html',
  './AAGC_Phase4_MasterBots_StealthBackup.html',
  './manifest.json'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return cache.addAll(CACHE_FILES);
    })
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) => {
      return Promise.all(
        keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))
      );
    })
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request).then((cachedResponse) => {
      return cachedResponse || fetch(event.request).catch(() => cachedResponse);
    })
  );
});
