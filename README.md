# 자모메이커 (JamoMaker)

조합형 한글 11,172자 폰트 제작 웹 스튜디오 (패드 직접 작성 · OMR 종이 1장/2장 일괄 스캔 · `.ttf`/`.otf` 내보내기 · `JAMO` 테이블 역불러오기).

## 자동 배포 (GitHub Actions)
- `main` 브랜치에 push하면 `.github/workflows/deploy-hosting.yml`이 Firebase Hosting `jamo` 사이트(프로젝트 `jiwhopark`, https://jamo.web.app)로 자돍 배포합니다.
- 저장소 Secrets(`Settings → Secrets and variables → Actions`)의 `FIREBASE_SERVICE_ACCOUNT_JIWHOPARK`(서비스 계정 키 JSON)가 필요하며, 수동 실행은 Actions 탭 → `Deploy Firebase Hosting (jamo)` → Run workflow 입니다.
