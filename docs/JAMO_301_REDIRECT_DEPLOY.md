# Jamo (`jamo.web.app` → `jamo.753210.xyz`) 301 리다이렉트 배포 및 도메인 복구 가이드

## 1. 문제 배경 (단일 사이트 301 루프 방지)

기존 `firebase.json`은 단일 Firebase Hosting 사이트(`site: "jamo"`, `public: "."`)만 정의되어 있었습니다.
같은 사이트에 `jamo.web.app`과 커스텀 도메인 `jamo.753210.xyz`를 동시에 연결한 상태에서 사이트 전체 `301` 리다이렉트를 추가하면, **`jamo.753210.xyz` 요청까지 다시 `jamo.753210.xyz`로 리다이렉트되는 무한 루프**가 발생합니다.

### 해결 구조 (Firebase Hosting 멀티사이트 2종 분리)
1. **`jamo-main` (신규 사이트 예: `jamo-753210`, `public: "."`)**: 실제 자모메이커 PWA 앱을 서빙하며 커스텀 도메인 `jamo.753210.xyz`만 연결합니다.
2. **`jamo-legacy` (기존 사이트 `jamo`, `public: "legacy_redirect"`)**: 기존 `jamo.web.app` / `jamo.firebaseapp.com` 요청을 모두 `https://jamo.753210.xyz/`로 `HTTP 301 Moved Permanently` 리다이렉트합니다.
   - `firebase.json`의 `/:path*` → `https://jamo.753210.xyz/:path` 규칙은 경로를 보존하며, Firebase Hosting은 기본적으로 쿼리 스트링(`?d=...` QR 복원 토큰 등)을 자동 전달합니다.

---

## 2. 배포 순서

```bash
# 1) 신규 Firebase Hosting 사이트 생성 (프로젝트 jiwhopark)
firebase hosting:sites:create jamo-753210 --project jiwhopark

# 2) 로컬 타깃 매핑 (.firebaserc.example 참고 — jamomaker 저장소에는 .firebaserc가 없으므로 각 명령에 --project jiwhopark를 붙임)
firebase target:apply hosting jamo-main jamo-753210 --project jiwhopark
firebase target:apply hosting jamo-legacy jamo --project jiwhopark

# 3) 먼저 신규 메인 사이트(jamo-main) 배포 — 커스텀 도메인 연결 전에 콘텐츠 준비
firebase deploy --project jiwhopark --only hosting:jamo-main

# 4) jamo.753210.xyz 커스텀 도메인 연결 및 SSL 활성화 완료 확인 (아래 §3 체크리스트)
curl -I https://jamo.753210.xyz/

# 5) jamo.753210.xyz가 정상 200 OK를 반환하는 것을 확인한 뒤, 레거시 301 사이트 배포
firebase deploy --project jiwhopark --only hosting:jamo-legacy
```

> **주의**: 반드시 `jamo.753210.xyz`가 정상 `200 OK` + 유효한 TLS 인증서로 응답하는 것을 확인한 뒤에 `hosting:jamo-legacy`를 배포하세요.

---

## 3. `jamo.753210.xyz` 커스텀 도메인 연결 복구 체크리스트

2026-12-28 15:12 KST 실측 기준 `https://jamo.753210.xyz/`는 **DNS NXDOMAIN**(`Could not resolve host`) 상태입니다.

1. **Firebase Console에서 커스텀 도메인 추가**
   - Firebase Console → Hosting → `jamo-753210` 사이트 선택 → **커스텀 도메인 추가** → `jamo.753210.xyz` 입력.
   - (기존 `jamo` 사이트에 `jamo.753210.xyz`가 묶여 있다면 먼저 제거합니다.)
2. **DNS 레코드 추가 (Cloudflare 등 DNS 관리 패널)**
   - Firebase Console이 안내하는 소유권 확인 **TXT 레코드** 추가.
   - 안내된 **A 레코드** 또는 **CNAME 레코드**(`jamo-753210.web.app`) 추가.
   - **중요**: Cloudflare 사용 시 SSL 프로비저닝 완료 전까지 **프록시(주황 구름) 끔(DNS Only)** 상태로 설정해야 Let's Encrypt 인증서 발급이 실패하지 않습니다.
3. **SSL 프로비저닝 대기**
   - Firebase Console에서 상태가 `연결됨(Connected)`으로 바뀔 때까지 대기 (보통 10분~수 시간).
4. **배포 후 검증 (`curl -I`)**
   ```bash
   # 신규 도메인: HTTP 200 OK + 정상 TLS 확인
   curl -I https://jamo.753210.xyz/

   # 구 도메인: HTTP 301 + Location: https://jamo.753210.xyz/ 확인
   curl -I https://jamo.web.app/

   # 경로 + 쿼리(?d= QR 복원 링크) 보존 확인
   curl -I "https://jamo.web.app/?d=test123"
   ```

---

## 4. 대안: Cloudflare Worker Host 헤더 기반 301 (선택)

Firebase Hosting의 `:path*` 캡처로 충분하지 않거나 단일 Origin 앞단에서 Host 헤더 분기가 필요한 경우, Cloudflare Worker로 다음과 같이 처리할 수 있습니다:

```js
export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (url.hostname === 'jamo.web.app' || url.hostname === 'jamo.firebaseapp.com') {
      url.hostname = 'jamo.753210.xyz';
      url.protocol = 'https:';
      return Response.redirect(url.toString(), 301);
    }
    return fetch(request);
  },
};
```

---

## 5. PWA / Service Worker 캐시 주의사항

- `jamo.web.app`에 이미 접속한 사용자는 구버전 `sw.js`(`CACHE_NAME = 'jamomaker-v5.10-static-r1'`)가 설치되어 있을 수 있습니다.
- `sw.js`는 `navigate` 요청을 캐시된 `./index.html`로 우선 응답하므로, 기존 방문자는 브라우저가 `sw.js` 업데이트를 확인해 `404`/리다이렉트를 감지할 때까지 구버전 캐시가 잠시 보일 수 있습니다.
- 도메인 전환 기간 동안 `jamo.web.app`의 `localStorage` 데이터(`jamomaker_v5_projects`)는 출처(origin)가 달라 `jamo.753210.xyz`로 자동 이관되지 않습니다. 프로젝트 내보내기/QR 백업 기능을 안내하는 것이 안전합니다.

---

## 6. 롤백 절차

`jamo.753210.xyz`에 장애가 발생해 즉시 `jamo.web.app`으로 복구해야 하는 경우:
1. `git revert <#9 머지 커밋>`으로 단일 `jamo` 사이트 설정 복원. (또는 `git show 9b75019eb0:firebase.json > firebase.json`으로 #9 이전 `firebase.json`을 덮어쓴 뒤 커밋)
   - ※ `git checkout main -- firebase.json`은 #9 머지 이후에는 `main`과 작업 트리가 같아 아무것도 바꾸지 않는 no-op이라 무효입니다.
2. `firebase deploy --project jiwhopark --only hosting:jamo` 실행 → `jamo.web.app`이 즉시 앱 콘텐츠를 다시 서빙합니다.
