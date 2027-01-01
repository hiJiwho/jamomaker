/* 자모메이커 v5.11 — JAMO-15 오프라인 PWA + JAMO-17 새 버전 배너 서비스워커 (안전: cache-first 정적 자산만)
 *
 * 원칙
 *  - same-origin GET 정적 자산만 가로채 캐시합니다. 외부(cross-origin) 요청은 절대 가로채지 않습니다.
 *  - POST/PUT 등 비-GET 요청, 동적 API 는 다루지 않습니다(이 앱은 서버 API 가 없습니다).
 *  - 캐시 이름에 버전을 두고, activate 에서 이전 jamomaker-* 캐시를 정리합니다.
 *  - 미리 캐시한 정적 자산을 기준으로 오프라인 폴백을 제공하며, 실제 네트워크·오프라인 동작은 별도 검증이 필요합니다.
 *
 * JAMO-17 (v5.11) 새 버전 알림 흐름
 *  - install: 프리캐시만 하고 자동으로 skipWaiting 하지 않는다 → 새 버전은 waiting 상태로 대기한다.
 *  - 페이지(v5.11+)는 waiting 워커를 감지해 하단 배너("새 버전이 준비됐어요 · 새로고침")를 띄우고,
 *    [새로고침] 을 누르면 {type:'SKIP_WAITING'} 메시지를 보낸다 → 아래 message 핸들러가 skipWaiting().
 *  - 구버전 페이지(배너 코드 없음) 호환: install 중 클라이언트에 SW_UPDATE_PING 을 보내
 *    응답(SW_UPDATE_UI_READY)이 없으면 잠시 뒤 자동으로 skipWaiting() 한다(기존 자동 업데이트 동작 유지).
 */
const CACHE_NAME = 'jamomaker-v5.11-static-r4';

// install 시 미리 캐시할 앱 셸(모두 같은 출처의 정적 파일)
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

// JAMO-17: 새 워커가 배너 UI 가 있는 페이지의 응답을 기다리는 시간(구버전 페이지는 응답이 없다)
const UPDATE_UI_PING_TIMEOUT_MS = 600;

function _pingUpdateUi(client) {
  return new Promise((resolve) => {
    let done = false;
    const finish = (ok) => { if (!done) { done = true; resolve(ok); } };
    try {
      const channel = new MessageChannel();
      channel.port1.onmessage = (event) => {
        finish(!!(event.data && event.data.type === 'SW_UPDATE_UI_READY'));
      };
      client.postMessage({ type: 'SW_UPDATE_PING' }, [channel.port2]);
      setTimeout(() => finish(false), UPDATE_UI_PING_TIMEOUT_MS);
    } catch (e) {
      finish(false);
    }
  });
}

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    await cache.addAll(PRECACHE_URLS.map((u) => new Request(u, { cache: 'reload' })));
    // 배너 UI 가 응답하는 페이지(신버전)라면 waiting 으로 대기한다.
    // 첫 설치(활성 워커 없음)는 응답과 무관하게 브라우저가 곧바로 활성화한다.
    const clients = await self.clients.matchAll({ type: 'window', includeUncontrolled: true });
    const replies = await Promise.all(clients.map(_pingUpdateUi));
    if (!replies.some(Boolean)) {
      // 배너 UI 가 없는 구버전 페이지(또는 클라이언트 없음) → 기존처럼 자동 적용.
      await self.skipWaiting();
    }
  })());
});

self.addEventListener('message', (event) => {
  // JAMO-17: 페이지의 [새로고침] 버튼이 보낸 신호 → 대기 중인 새 워커를 활성화한다.
  const data = event.data;
  if (data === 'SKIP_WAITING' || (data && data.type === 'SKIP_WAITING')) {
    // v5.12 (J-06): skipWaiting() 프로미스를 event.waitUntil 안으로 넣어 활성화 완료까지 워커 수명을 연장한다.
    event.waitUntil(self.skipWaiting());
  }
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

// v5.12 (J-06): 오프라인 폴백 — fetch reject 로 respondWith 가 거부되면 브라우저 네트워크 오류 화면이 뜬다.
//  같은 출처 요청에는 항상 Response 를 돌려준다: 문서/내비게이션은 안내 HTML(503), 그 밖의 자산은 짧은 텍스트(503).
const OFFLINE_HTML = '<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>연결 필요 — 자모메이커</title></head><body style="font-family:sans-serif;padding:24px;line-height:1.6"><h1 style="font-size:20px">이 화면을 불러올 수 없어요</h1><p>인터넷 연결을 확인한 뒤 새로고침해 주세요.</p></body></html>';

function _offlineHtmlResponse() {
  return new Response(OFFLINE_HTML, {
    status: 503, statusText: 'Offline',
    headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' }
  });
}

function _offlineFallbackResponse(url, isNavigate) {
  if (isNavigate || (url && /\.html?$/i.test(url.pathname))) return _offlineHtmlResponse();
  return new Response('/* offline: not cached */', {
    status: 503, statusText: 'Offline',
    headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' }
  });
}

self.addEventListener('fetch', (event) => {
  const req = event.request;

  // 1) GET 만 취급 — 그 외(폼 전송 등)는 서비스워커가 관여하지 않는다.
  if (req.method !== 'GET') return;

  // 2) 같은 출처만 취급 — 외부 요청은 브라우저 기본 동작에 맡긴다.
  let url;
  try { url = new URL(req.url); } catch (e) { return; }
  if (url.origin !== self.location.origin) return;

  // 3) 페이지 이동(navigation)은 캐시된 앱 셸(index.html)로 응답 — ?d= QR 복원 쿼리는 앱이 직접 읽는다.
  //    v5.12 (J-06): 캐시에 앱 셸이 없고 오프라인이라 fetch 가 실패하면 reject 대신 오프라인 안내 HTML(503)로 응답.
  if (req.mode === 'navigate') {
    // 문서 파일(vendor/ 라이선스 · .md · .txt)은 앱 셸(index.html)로 가리지 않고 아래 정적 자산 경로로 직접 응답한다.
    const isDirectDoc = /\/vendor\/|\/[^/]+\.(md|txt)$/i.test(url.pathname);
    if (!isDirectDoc) {
      event.respondWith(
        caches.open(CACHE_NAME).then(async (cache) => {
          const cached = await cache.match('./index.html');
          if (cached) return cached;
          try {
            const res = await fetch(req);
            if (res && res.ok) cache.put('./index.html', res.clone());
            return res;
          } catch (e) {
            return _offlineHtmlResponse();
          }
        })
      );
      return;
    }
  }

  // 4) 같은 출처 정적 자산: cache-first, 없으면 네트워크 → 성공한 기본 응답만 캐시에 저장.
  //    v5.12 (J-06): ① ignoreSearch 제거 — ?v= 같은 쿼리 버저닝 요청이 구버전(쿼리 없는) 캐시 엔트리를
  //    받지 않도록 요청 URL 전체 키로만 매칭한다. ② 오프라인·네트워크 실패로 fetch 가 reject 되면
  //    respondWith 프로미스가 거부되어 네트워크 오류가 뜨는 대신 503 폴백 응답을 돌려준다.
  event.respondWith(
    caches.open(CACHE_NAME).then(async (cache) => {
      const cached = await cache.match(req);
      if (cached) return cached;
      try {
        const res = await fetch(req);
        if (res && res.ok && res.type === 'basic') cache.put(req, res.clone());
        return res;
      } catch (e) {
        return _offlineFallbackResponse(url, req.mode === 'navigate');
      }
    })
  );
});
