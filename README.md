# 자모메이커 (JamoMaker)

조합형 한글 11,172자 폰트 제작 웹 스튜디오 (패드 직접 작성 · OMR 종이 1장/2장 일괄 스캔 · `.ttf`/`.otf` 내보내기 · `JAMO` 테이블 역불러오기).

## 자동 배포 (GitHub Actions)
- `main` 브랜치에 push하면 `.github/workflows/deploy-hosting.yml`이 Firebase Hosting `jamo` 사이트(프로젝트 `jiwhopark`, https://jamo.web.app)로 자동 배포합니다.
- 저장소 Secrets(`Settings → Secrets and variables → Actions`)의 `FIREBASE_SERVICE_ACCOUNT_JIWHOPARK`(서비스 계정 키 JSON)가 필요하며, 수동 실행은 Actions 탭 → `Deploy Firebase Hosting (jamo)` → Run workflow 입니다.

## 자동 검증 하네스
`scripts/verify_jamomaker.py` 가 헤드리스 Chromium 으로 앱을 실제 조작해 폰트를 내려받고, fontTools 로 결과를 검사합니다(76개 체크).

```bash
pip install playwright fonttools && playwright install chromium
python3 scripts/verify_jamomaker.py                # 기본: 저장소 루트 index.html
python3 scripts/verify_jamomaker.py --html index.html --out verify_out
```

검증 항목: 앱 로드 오류 0 · 기본 프리셋 19초성/21중성/28종성(겹받침 포함)/호환 자모 51자 빈 글리프 0 · 11,172자 분해↔조합 및 성분 완전성 · 11,172자 TTF/OTF 의 `cmap`(11,330자)·`head`(54B)·체크섬·`JAMO` 테이블 정합 · OMR 회전 샘플(90°/180°) 자동 보정과 스캔 글리프 윤곽 품질 · **스캔 마스크 128×128 및 윤곽-마스크 Dice 충실도** · **전체 OTF 빌드 가속(< 5초)** · **모바일 390×844 6개 화면 반응형(가로 오버플로우·버튼 잘림 0)**.
결과는 `verify_out/verify_report.json` 에 저장되고, 실패가 있으면 exit code 1 로 끝납니다.
Linux 에서 Chromium 시스템 라이브러리가 없으면 `JAMOMAKER_SYSROOT` 환경변수에 sysroot 경로를 지정하세요.

## v5.6 (트랙 67) 변경 요약
- **JAMO-09 스캔 마스크 64×64 → 128×128**: 호모그래피 워프를 2×(1984×2806)로 올려 셀 원본(~165px)을 확보하고, 128px 마스크·서브픽셀 추적(blur 3회 + Chaikin ×2 + DP)으로 곡선과 얇은 획을 보존합니다.
- **JAMO-10 OTF 빌드 가속**: opentype.js `Font.toArrayBuffer()`(11,172자 21~24초 병목)를 직접 작성한 Type 2 charstring/CFF 컴파일러로 대체 — 동일 윤곽·`cmap`·체크섬·`JAMO` 정합을 유지하며 전체 OTF 빌드 약 23.4초 → 0.69초. opentype.js CDN 의존 제거.
- **JAMO-11 모바일 390×844 반응형**: PDF 페이지 네비게이션 줄바꿈 해소, 패드 굵기 슬라이더 전체폭, 샘플/포맷 버튼·라디오·스캔 도구 탭 영역 확대, 긴 폰트명 토스트/빌드 상태 줄바꿈 수용.
