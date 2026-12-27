# 자모메이커 (JamoMaker)

조합형 한글 11,172자 폰트 제작 웹 스튜디오 (패드 직접 작성 · OMR 종이 1장/2장 일괄 스캔 · `.ttf`/`.otf` 내보내기 · `JAMO` 테이블 역불러오기).

## 자동 배포 (GitHub Actions)
- `main` 브랜치에 push하면 `.github/workflows/deploy-hosting.yml`이 Firebase Hosting `jamo` 사이트(프로젝트 `jiwhopark`, https://jamo.web.app)로 자동 배포합니다.
- 저장소 Secrets(`Settings → Secrets and variables → Actions`)의 `FIREBASE_SERVICE_ACCOUNT_JIWHOPARK`(서비스 계정 키 JSON)가 필요하며, 수동 실행은 Actions 탭 → `Deploy Firebase Hosting (jamo)` → Run workflow 입니다.

## 자동 검증 하네스
`scripts/verify_jamomaker.py` 가 헤드리스 Chromium 으로 앱을 실제 조작해 폰트를 내려받고, fontTools 로 결과를 검사합니다(64개 체크).

```bash
pip install playwright fonttools && playwright install chromium
python3 scripts/verify_jamomaker.py                # 기본: 저장소 루트 index.html
python3 scripts/verify_jamomaker.py --html index.html --out verify_out
```

검증 항목: 앱 로드 오류 0 · 기본 프리셋 19초성/21중성/28종성(겹받침 포함)/호환 자모 51자 빈 글리프 0 · 11,172자 분해↔조합 및 성분 완전성 · 11,172자 TTF/OTF 의 `cmap`(11,330자)·`head`(54B)·체크섬·`JAMO` 테이블 정합 · OMR 회전 샘플(90°/180°) 자동 보정과 스캔 글리프 윤곽 품질.
결과는 `verify_out/verify_report.json` 에 저장되고, 실패가 있으면 exit code 1 로 끝납니다.
Linux 에서 Chromium 시스템 라이브러리가 없으면 `JAMOMAKER_SYSROOT` 환경변수에 sysroot 경로를 지정하세요.
