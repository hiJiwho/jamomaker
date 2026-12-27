/* 자모메이커 v5.8 — JAMO-15 오프라인 PWA 서비스워커 (안전: cache-first 정적 자산만)
 *
 * 원칙
 *  - same-origin GET 정적 자산만 가로채 캐시합니다. 외부(cross-origin) 요청은 절대 가로채지 않습니다.
 *  - POST/PUT 등 비-GET 요청, 동적 API 는 다루지 않습니다(이 앱은 서버 API 가 없습니다).
 *  - 캐시 이름에 버전을 두고, activate 에서 이전 jamomaker-* 캐시를 정리합니다.
 *  - 인터넷이 없을 때는 미리 캐시한 앱 셸(index.html · vendor · font · icons)로 앱 전체가 동작합니다.
 */
const CACHE_NAME = 'jamomaker-v5.8-static-r1';

// 설치 시 미리 캐시할 앱 셸(모두 같은 출처의 정적 파일)
const PRECACHE_URLS = [
  './',
  './index.html',
  './manifest.webmanifest',
  './vendor/qrcode-generator.1.4.4.js',
  './vendor/jsqr.1.4.0.js',
  './vendor/jspdf.2.5.1.umd.min.js',
  './vendor/fonts/inter-latin-wght-normal.woff2',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-maskable-512.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => cache.addAll(PRECACHE_URLS.map((u) => new Request(u, { cache: 'reload' }))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(
        keys.filter((k) => k.indexOf('jamomaker-') === 0 && k !== CACHE_NAME).map((k) => caches.delete(k))
      ))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;

  // 1) GET 만 취급 — 그 외(폼 전송 등)는 서비스워커가 관여하지 않는다.
  if (req.method !== 'GET') return;

  // 2) 같은 출처만 취급 — 외부 요청은 브라우저 기본 동작에 맡긴다.
  let url;
  try { url = new URL(req.url); } catch (e) { return; }
  if (url.origin !== self.location.origin) return;

  // 3) 페이지 이동(navigation)은 캐시된 앱 셸(index.html)로 응답 — ?d= QR 복원 쿼리는 앱이 직접 읽는다.
  if (req.mode === 'navigate') {
    event.respondWith(
      caches.open(CACHE_NAME).then(async (cache) => {
        const cached = await cache.match('./index.html');
        if (cached) return cached;
        const res = await fetch(req);
        if (res && res.ok) cache.put('./index.html', res.clone());
        return res;
      })
    );
    return;
  }

  // 4) 같은 출처 정적 자산: cache-first, 없으면 네트워크 → 성공한 기본 응답만 캐시에 저장.
  event.respondWith(
    caches.open(CACHE_NAME).then(async (cache) => {
      const cached = await cache.match(req, { ignoreSearch: true });
      if (cached) return cached;
      const res = await fetch(req);
      if (res && res.ok && res.type === 'basic') cache.put(req, res.clone());
      return res;
    })
  );
});
