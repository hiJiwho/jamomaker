# vendor/ — 외부 CDN 3종 + Inter 웹폰트 내장 (JAMO-15, v5.8)

v5.7 까지 `index.html` 이 jsDelivr CDN 과 Google Fonts 에서 불러오던 외부 자원을 모두 저장소 안으로 내장했습니다.
내장 후 앱은 **외부 네트워크 요청 0건**으로 동작합니다(오프라인 100% 차단 상태 포함).

| 파일 | 패키지 / 버전 | 출처(다운로드 URL) | 라이선스 | 크기 | SHA-256 |
| --- | --- | --- | --- | ---: | --- |
| `qrcode-generator.1.4.4.js` | `qrcode-generator@1.4.4` | `https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.js` | MIT (© 2009 Kazuhiko Arase) | 56,694 B | `18ae399f81182bc9de916e9c77b195df20cc58d6f2d55a62b085a299f1bf1780` |
| `jsqr.1.4.0.js` | `jsqr@1.4.0` | `https://cdn.jsdelivr.net/npm/jsqr@1.4.0/dist/jsQR.js` | Apache-2.0 | 256,885 B | `bc40c8a15196236b2314db0856f72ca0b49980cd5413b8c852a7349f5fee0859` |
| `jspdf.2.5.1.umd.min.js` | `jspdf@2.5.1` | `https://cdn.jsdelivr.net/npm/jspdf@2.5.1/dist/jspdf.umd.min.js` | MIT (© 2010-2021 James Hall, yWorks GmbH) | 364,463 B | `98ccf17aa10c20bb1301762618fcc9b6ab3a4e7f26b6071d64d0b41154df3875` |
| `fonts/inter-latin-wght-normal.woff2` | `@fontsource-variable/inter@5.2.5` (Inter 가변 라틴 서브셋) | `https://cdn.jsdelivr.net/npm/@fontsource-variable/inter@5.2.5/files/inter-latin-wght-normal.woff2` | OFL-1.1 (© Google Inc.) | 48,444 B | `f052ee44c3728dfd23aba8a4567150bc314d23903026fbb6ad089422c2df56af` |

라이선스 전문: `LICENSE-qrcode-generator-MIT.txt` · `LICENSE-jsQR-Apache-2.0.txt` · `LICENSE-jspdf-MIT.txt` · `LICENSE-Inter-OFL-1.1.txt`

## Google Fonts (v5.7 에서 남아 있던 마지막 외부 의존) 처리

v5.7 `<head>` 는 아래 두 외부 요청을 추가로 만들었습니다(실측: CSS 389,975 B + woff2 다수).

- `https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Noto+Sans+KR:wght@400;500;700;800&display=swap`
  (389,975 B · `@font-face` 531개 · `fonts.gstatic.com` woff2 참조)
- `https://fonts.googleapis.com` (`preconnect`)

v5.8 에서는

1. `fonts.googleapis.com` 링크 2개를 **제거**하고,
2. 라틴 문자용 **Inter 가변 폰트(48,444 B, OFL-1.1)** 만 `vendor/fonts/` 에 자체 호스팅해 이전과 같은 Inter 서체를 유지하며,
3. 한글은 기기 OS 폰트(`Apple SD Gothic Neo` · `Malgun Gothic` · `Noto Sans KR` · `Noto Sans CJK KR` · `system-ui`)로 자동 대체합니다
   (한글 UI 서체가 달라지는 대신 외부 요청 0건 · 오프라인 완전 동작 · 추가 바이너리 수 MB 절감).

## 보안 메모

- 세 JS 파일은 upstream npm 패키지의 배포 파일을 **바이트 그대로**(SHA-256 동일) 복사했습니다.
- 세 라이브러리 모두 런타임에 외부로 요청하지 않습니다(네트워크 감사: `net_offline_after.json` → 외부 요청 0).
- `jspdf.umd.min.js` 끝의 `//# sourceMappingURL=jspdf.umd.min.js.map` 주석은 개발자도구를 열 때만 소스를 찾습니다(런타임 요청 없음).
