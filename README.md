# 자모메이커 (JamoMaker)

조합형 한글 11,172자 폰트 제작 웹 스튜디오 (패드 직접 작성 · OMR 종이 1장/2장 일괄 스캔 · `.ttf`/`.otf` 내보내기 · `JAMO` 테이블 역불러오기).
**외부 네트워크 없이 오프라인에서도 완전 동작**하며, PWA(설치·오프라인 재접속)로 쓸 수 있습니다.

## 자동 배포 (GitHub Actions)
- `main` 브랜치에 push하면 `.github/workflows/deploy-hosting.yml`이 Firebase Hosting `jamo` 사이트(프로젝트 `jiwhopark`, https://jamo.web.app)로 자동 배포합니다.
- 저장소 Secrets(`Settings → Secrets and variables → Actions`)의 `FIREBASE_SERVICE_ACCOUNT_JIWHOPARK`(서비스 계정 키 JSON)가 필요하며, 수동 실행은 Actions 탭 → `Deploy Firebase Hosting (jamo)` → Run workflow 입니다.

## 오프라인 자산 구조 (v5.10 · JAMO-15/17)
```
index.html                      앱 전체 (인라인 Tailwind CSS 포함, 외부 URL 참조 0)
manifest.webmanifest            PWA 매니페스트 (standalone · 아이콘 192/512/maskable)
sw.js                           서비스워커 — same-origin GET 정적 자산만 cache-first
icons/icon-192.png · icon-512.png · icon-maskable-512.png
vendor/
  qrcode-generator.1.4.4.js     MIT     56,694 B  (표지·페이지 QR 생성)
  jsqr.1.4.0.js                 Apache-2.0  256,885 B  (OMR 사진 QR 인식)
  jspdf.2.5.1.umd.min.js        MIT    364,463 B  (A4 PDF 생성)
  fonts/inter-latin-wght-normal.woff2  OFL-1.1  48,444 B  (Inter 가변 라틴 서브셋)
  LICENSES.md · LICENSE-*.txt   버전·출처·SHA-256·라이선스 전문
```
- v5.7 까지 jsDelivr CDN(3개)과 Google Fonts(Inter/Noto Sans KR)에서 받던 외부 자원을 모두 위 `vendor/` 로 내장했습니다(감사 기록: `vendor/LICENSES.md`).
- 한글 서체는 기기 OS 폰트(Apple SD Gothic Neo · Malgun Gothic · Noto Sans KR/CJK KR · system-ui)로 자동 대체됩니다.
- 서비스워커는 같은 출처의 GET 요청만 가로채며, 외부(cross-origin) 요청·비-GET 요청은 건드리지 않습니다. `CACHE_NAME`(`jamomaker-v5.11-static-r1`)을 올리면 이전 캐시가 정리됩니다.
- **JAMO-17 새 버전 알림 배너**: 새 `sw.js` 는 설치 후 자동으로 `skipWaiting` 하지 않고 `waiting` 상태로 대기합니다. 페이지(v5.10+)는 이를 감지해 하단 배너("새 버전이 준비됐어요 · 새로고침")를 띄우고, [새로고침] 을 누르면 `SKIP_WAITING` 메시지 → 새 워커 활성화(`controllerchange`) → 리로드합니다. 배너 UI 가 없는 구버전 페이지에서는 핑 응답(ping) 이 없어 새 워커가 잠시 뒤 자동으로 `skipWaiting` 합니다(기존 자동 업데이트 동작 유지).

## 자동 검증 하네스
`scripts/verify_jamomaker.py` 가 헤드리스 Chromium 으로 앱을 실제 조작해 폰트를 내려받고, fontTools 로 결과를 검사합니다(160개 체크).

```bash
pip install playwright fonttools && playwright install chromium
python3 scripts/verify_jamomaker.py                # 기본: 저장소 루트 index.html
python3 scripts/verify_jamomaker.py --html index.html --out verify_out
```

검증 항목: 앱 로드 콘솔 warning/error 0 · 기본 프리셋 19초성/21중성/28종성(겹받침 포함)/호환 자모 51자 빈 글리프 0 · 11,172자 분해↔조합 및 성분 완전성 · 11,172자 TTF/OTF 의 `cmap`(11,330자)·`head`(54B)·체크섬·`JAMO` 테이블 정합 · OMR 회전 샘플(90°/180°) 자동 보정과 스캔 글리프 윤곽 품질 · **스캔 마스크 128×128 및 윤곽-마스크 Dice 충실도** · **전체 OTF/TTF 빌드 가속** · **모바일 390×844 / 초소형 320×568 / 가로모드 844×390 6개 화면 반응형** · **Tailwind 정적 인라인 CSS** · **buildGlyphData 캐시/단일 패스 패킹 · 빌드 UX** · **JAMO-15: 외부 CDN 참조 0 · vendor 4종 SHA-256 · manifest/sw.js/아이콘 정적 검사 · 외부 요청 100% 차단(오프라인) 상태에서 홈·셋업 QR·패드·11,172자 TTF/OTF·A4 PDF·OMR 스캔 전부 동작 + 콘솔 warning/error 0 · PWA 서비스워커 등록·프리캐시·오프라인 재접속** · **JAMO-16: 6개 화면 접근성 감사(접근성 이름·라벨·캔버스 role/이름·WCAG AA 대비·aria-live·focus-visible 포커스 링·빈 이름 안내)** · **JAMO-17: sw.js waiting/`SKIP_WAITING` · 하단 새 버전 배너(첫 방문 미표시 → r2 배포 시 대기·배너 → 원클릭 리로드·옛 캐시 삭제 · 구버전 페이지 자동 skipWaiting 폴백 · 320px 레이아웃 · 배너 접근성)** · **JAMO-18: 실전 완주 여정(홈→새 폰트(Enter)→패드 포인터 드로잉(Ctrl+Z·←/→)→작업 단계 내비→A4 PDF→OMR 36자→미리보기 PNG/SVG→`.jamo.ttf`/`.jamo.otf`(Ctrl+Enter)→재임포트(패드 획·스캔 36키 복원)→홈 최근 프로젝트 이어서 작업→새 프로젝트 잔재 0)** · **JAMO-19: 실시간 미리보기(1280×720 · 문장 입력 · 겹받침·숫자·문장부호 샘플 · 크기/자간/줄간격 슬라이더 · 라이트/다크 · 자동 높이 · PNG/SVG)** · **JAMO-20: 모바일 터치 UX(390×844 · touch-action none · 실제 터치 드로잉 · 핀치 두 번째 손가락 무시 · 스크롤/줌 방어 · pointercancel 취소 · 우클릭/제스처 차단)** · **JAMO-21: 5단계 진행(1/5~5/5) + 이어쓰기 복원 배너(새로고침 · 이어서 하기 · Escape/✕ 닫기 · pagehide 즉시 저장 · 모바일 390px)** · **v5.10 버전 통일**.
결과는 `verify_out/verify_report.json` 에 저장되고, 실패가 있으면 exit code 1 로 끝납니다.
Linux 에서 Chromium 시스템 라이브러리가 없으면 `JAMOMAKER_SYSROOT` 환경변수에 sysroot 경로를 지정하세요.

## v5.11 변경 요약
- **JAMO-22 미리보기·폰트 자간 UX**: 미리보기 자간과 출력 폰트 자간 차이를 실시간 안내(`#tracking-diff-note`)하고, 원클릭 동기화(`#btn-sync-tracking`)·기본값 복원(`#btn-reset-preview-style`) 버튼을 추가했습니다.
- **JAMO-22 내장 폰트 검증 카드 (`@font-face` 비교)**: 다운로드 없이 현재 설정으로 서브셋 폰트를 메모리 빌드해 `FontFace` API로 실제 브라우저 `@font-face` 렌더링 결과를 캔버스 아래에서 바로 비교합니다.
- **버전 통일**: `index.html` · `sw.js` (`jamomaker-v5.11-static-r1`) · `scripts/verify_jamomaker.py` 버전 표기를 `v5.11`로 갱신했습니다.

## v5.10 (트랙 97) 변경 요약
- **JAMO-19 실시간 미리보기 고도화**: 미리보기 화면에 **크기(28~96px)·자간(-4~24px)·줄간격(110~220%)** 슬라이더와 **라이트/다크** 미리보기를 추가했습니다. `겹받침·기호` 샘플 버튼(닭·값·삶·넓다·핥다·여덟 + 0123456789 + ~!@#$%^&*())으로 설치 전에 겹받침·숫자·문장부호를 바로 확인할 수 있고, 긴 문장은 줄바꿈을 먼저 계산해 **캔버스 높이가 자동으로 늘어나** 잘리지 않습니다(최소 320px, 최대 1200px). 다크 미리보기는 배경 `#0f172a`·밝은 잉크로 그리고 스캔 글리프(흑백 마스크)는 자동 반전해 보여줍니다. PNG/SVG 저장도 현재 캔버스 크기를 그대로 반영합니다.
- **JAMO-20 모바일/태블릿 터치 그리기·스크롤/핀치 줌 충돌 방지**: 패드 캔버스 `.draw-surface` 는 `touch-action:none` + `user-select:none` + `-webkit-touch-callout:none`, 스캔 모서리 캔버스도 `touch-action:none`, 버튼류는 `touch-action:manipulation`(더블탭 확대 방지)으로 정리했습니다. 포인터 처리는 **활성 포인터 1개만** 획을 그리고(두 번째 손가락=핀치 무시), 마우스는 왼쪽 버튼만, OS 제스처로 끊긴 `pointercancel` 은 획을 저장하지 않고 취소하며, `gesturestart`/`gesturechange`/`contextmenu` 를 막습니다. `getCoalescedEvents` 로 빠른 터치 이동을 촘촘히 반영합니다.
- **JAMO-21 5단계 진행 표시(1/5~5/5) + 이어쓰기 복원 배너**: 작업 화면 상단에 `1 / 5 · 설정 → 2 / 5 · 패드 → 3 / 5 · PDF → 4 / 5 · 스캔 → 5 / 5 · 미리보기` 진행 막대(5도트)를 표시합니다. 앱을 다시 열어 홈에 오면 저장된 프로젝트의 **이어쓰기 복원 배너**(프로젝트명 · `3/5 · PDF` · 패드/스캔 글자 수 · [이어서 하기] · ✕/Escape)가 뜨고, 원클릭으로 마지막 단계와 획이 복원됩니다. `pagehide`/`visibilitychange` 에서 진행 상태를 즉시 저장하며, 아무 프로젝트도 열지 않은 첫 홈에서는 빈 프로젝트를 새로 만들지 않습니다.
- **하네스 142 → 160 체크**: JAMO-19/20/21 정적 3 + 1280×720 미리보기 5 + 390×844 터치(CDP 실터치) 5 + 이어쓰기 복원 5 추가. v5.9 베이스에 새 하네스를 돌리면 JAMO-19/20/21 결함이 FAIL 로 검출됩니다. 하네스는 1280×720 미리보기·390×844 터치 패드·390×844 이어쓰기 배너 인증샷도 `verify_out/` 에 저장합니다.

## v5.9 (트랙 80) 변경 요약
- **JAMO-17 새 버전 알림 배너**: `sw.js` 는 설치 후 자동 `skipWaiting` 을 하지 않고 `waiting` 상태로 대기합니다. 페이지는 `updatefound`/`waiting` 을 감지해 하단 배너("새 버전이 준비됐어요 · 새로고침")를 띄우고, [새로고침] → `SKIP_WAITING` → `controllerchange` → 리로드로 한 번에 새 버전으로 넘어갑니다. 첫 설치·오프라인·`file://` 에서는 배너가 뜨지 않고 콘솔 오류도 0건입니다. 구버전(배너 코드 없는) 페이지 호환을 위해 새 워커는 `SW_UPDATE_PING` 응답이 없으면 잠시 뒤 자동으로 `skipWaiting` 합니다.
- **JAMO-18 실전 완주 QA · UX 정리**: 홈 → 새 폰트 → 패드 실제 드로잉 → PDF → OMR 스캔 → 미리보기 → `.jamo.ttf`/`.jamo.otf` → 재임포트 여정을 Playwright 로 끝까지 완주하며 찾은 마찰·버그를 고쳤습니다. ① **작업 단계 내비**(`#workflow-nav`: 패드·PDF·스캔·미리보기)로 미리보기에서 패드/PDF/스캔으로 돌아갈 막다른 길을 열었고, ② 홈의 **최근 프로젝트 — 이어서 작업하기**(`#home-recent`)로 헤더 홈 버튼 후에도 하던 작업을 이어서 열 수 있습니다. ③ **OMR 스캔 글리프 아카이브**: `.jamo` JAMO 테이블에 `scanned`(128×128 PNG dataURL)를 함께 내장해 재임포트 때 패드 획뿐 아니라 스캔 글리프 36키도 복원됩니다. ④ 새 프로젝트·재임포트 때 이전 프로젝트의 `seedStrokes`·`scannedCanvases`·`scanQueue` 가 섞이던 잔재 버그를 초기화로 수정했습니다. ⑤ 키보드: 이름 입력 Enter → 다음 단계, 미리보기 문장 Ctrl(⌘)+Enter → 바로 빌드, 패드 Ctrl+Z 는 자판 배열과 무관하게 `KeyZ` 코드로도 동작합니다.
- **하네스 126 → 142 체크**: JAMO-17 정적 2 + PWA 업데이트 5 · JAMO-18 정적 1 + 완주 여정 8 추가. v5.8 베이스에 새 하네스를 돌리면 JAMO-17/18 결함이 FAIL 로 검출됩니다.

## v5.8 (트랙 76) 변경 요약
- **JAMO-15 완전 오프라인 · PWA**: 남아 있던 외부 CDN 3종(`qrcode-generator@1.4.4` · `jsQR@1.4.0` · `jspdf@2.5.1`)과 Google Fonts(Inter/Noto Sans KR)를 전부 제거하고 `vendor/` 로 내장했습니다. 실측 외부 요청은 **82건(2,794,649 B) → 0건**입니다. `manifest.webmanifest` · `sw.js`(same-origin GET 정적 자산만 cache-first) · `icons/` 를 추가해 PWA 설치와 오프라인 재접속이 동작합니다. `firebase.json` 에 `sw.js`/`manifest.webmanifest` 캐시 헤더와 `scripts/` 배포 제외를 추가했습니다.
- **JAMO-16 접근성 · 키보드 · 오류 안내**: 6개 화면 전수 감사 후 최소 수정 — 접근성 이름 없는 조작 요소 5 → **0**, 라벨 없는 입력 2 → **0**, 이름 없는 캔버스 24 → **0**(주요 캔버스 5개 `role="img"`+`aria-label`, 장식 썸네일 `aria-hidden`), WCAG AA 대비 미달 6 → **0**(`bg-emerald-700`·`text-gray-500/600`), `#toast`·`#build-status`·`#wiz-name-error` 에 `role=status/alert`+`aria-live`, 전역 `:focus-visible` 3px 고대비 아웃라인, 빈 폰트 이름 안내(`aria-invalid`·`aria-describedby`·`role=alert`), 시드 스트립·PDF 목록 `aria-current`/`aria-label`, 자동 확대 토글 `aria-pressed`.
- **하네스 102 → 126 체크**: 오프라인 전체 투어·PWA 오프라인 재접속·a11y 감사 포함. `v5.7` 베이스에 새 하네스를 돌리면 102/126 (24 FAIL)로 JAMO-15/16 결함을 실제로 검출합니다.
- Tailwind 정적 CSS 는 새 유틸리티(`bg-emerald-700`, `hover:bg-emerald-800`, `sr-only` 등) 포함으로 재컴파일(20,598 B)했습니다.

## v5.7 (트랙 71) 변경 요약
- **JAMO-12 초소형 320×568 · 가로모드 844×390 반응형**: 6개 화면을 실측 감사해 320px 패드 상단의 `← 이전 글자`/`다음 글자 →`/`폰트 생성 →` 버튼이 두 줄로 찢어지던 문제를 수정(라벨 `whitespace-nowrap` + 버튼 그룹 `flex-wrap`)했습니다. 가로모드(844×390)는 추가 수정 없이 전 화면 0건입니다.
- **JAMO-13 Tailwind Play CDN 제거 · 정적 CSS 인라인**: `index.html` 이 실제로 쓰는 Tailwind 3.4.17 유틸리티 전체를 Tailwind CLI 로 컴파일해 `<style id="tailwind-static">`(약 20.5 KB)로 `<head>` 끝에 내장했습니다. `<script src="https://cdn.tailwindcss.com/...">` 를 삭제해 프로덕션 콘솔 경고가 0건이 되고, 외부 요청이 차단된 오프라인에서도 레이아웃이 동일합니다. 또한 스캔 캔버스 2D 컨텍스트에 `willReadFrequently: true` 를 지정해 Chrome 의 Canvas2D readback 경고도 0건으로 정리했습니다.
- **JAMO-14 글리프 캐시 · 단일 패스 패킹 · 빌드 UX**: `buildGlyphData` 에 서브글리프(자모×박스 기하) 윤곽 메모이제이션을 추가해 11,172음절 전체 윤곽 생성이 약 486ms → 43ms (캐시 적중률 99.4%, 캐시 297세트)로 빨라졌습니다. `JAMO` 테이블을 TTF/OTF 컴파일과 같은 sfnt 패킹 패스에 넣어 후속 재패키징(`injectJamoTableIntoSfnt`)을 생략합니다(TTF 바이트 동일). 빌드 버튼은 빌드 중 비활성화(재진입 가드)되고, 완료 상태에 소요시간(ms)을 표시합니다.

## v5.6 (트랙 67) 변경 요약
- **JAMO-09 스캔 마스크 64×64 → 128×128**: 호모그래피 워프를 2×(1984×2806)로 올려 셀 원본(~165px)을 확보하고, 128px 마스크·서브픽셀 추적(blur 3회 + Chaikin ×2 + DP)으로 곡선과 얇은 획을 보존합니다.
- **JAMO-10 OTF 빌드 가속**: opentype.js `Font.toArrayBuffer()`(11,172자 21~24초 병목)를 직접 작성한 Type 2 charstring/CFF 컴파일러로 대체 — 동일 윤곽·`cmap`·체크섬·`JAMO` 정합을 유지하며 전체 OTF 빌드 약 23.4초 → 0.69초. opentype.js CDN 의존 제거.
- **JAMO-11 모바일 390×844 반응형**: PDF 페이지 네비게이션 줄바꿈 해소, 패드 굵기 슬라이더 전체폭, 샘플/포맷 버튼·라디오·스캔 도구 탭 영역 확대, 긴 폰트명 토스트/빌드 상태 줄바꿈 수용.
