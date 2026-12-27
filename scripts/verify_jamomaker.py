#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
jamomaker v4 자동 검증 하네스 (트랙 71 · v3 76체크 계승 + JAMO-12/13/14)
==========================================
한 번의 명령으로 아래를 전부 검증한다.

  1. 앱 로드(콘솔 warning/error 0) + 버전 표기(v5.7)
     + JAMO-13: Tailwind Play CDN 스크립트 제거 · 정적 인라인 CSS(preflight+utilities+미디어쿼리)
       · 외부 요청 차단(오프라인)에서도 동일 레이아웃 적용
  2. 기본 프리셋 자모 전수 존재: 19초성 · 21중성 · 28종성(겹받침 포함) · 호환 자모 51자
  3. 11,172자 한글 음절: 분해→조합 라운드트립 + 글리프 비어있음 0 +
     "음절 윤곽 수 = 초성 + 중성 + 종성 윤곽 수" 성분 완전성 전수 검사
     + JAMO-14: buildGlyphData 서브글리프 캐시 적중률·무효화 검증
  4. 프리셋 11,172자 전체 TTF/OTF 빌드(실제 UI 다운로드) + fontTools 검증:
     cmap 11,330자 · head 54바이트/체크섬 · JAMO 테이블 JSON · 모든 음절 비어있지 않은 윤곽
     + JAMO-10: 전체 OTF 빌드 가속(다운로드 포함 < 5초)
     + JAMO-14: 단일 패스 JAMO 패킹(재패키징 생략) 바이트 동일 · TTF/OTF 빌드 가속 · 빌드 UX 상태
       · 재진입 가드(더블클릭 1회 빌드)
  5. OMR 회전 샘플(90°/180° 자동 보정) 스캔 → 스캔 글리프 TTF:
     자동 회전·추출 수·서브픽셀 윤곽(4px 블록 사각형 0개, 구멍(hole) 보존)
     + JAMO-09: 스캔 마스크 128×128 · 윤곽-마스크 Dice 충실도
  6. JAMO-11: 모바일 390×844 6개 화면(home/setup/pad/pdf/scan/preview) 가로 오버플로우·
     버튼 잘림/줄바꿈·화면 밖 요소·소형 탭 대상 0 + 긴 폰트명 상태 수용
  7. JAMO-12: 초소형 320×568 · 가로모드 844×390 6개 화면 감사(오버플로우·줄바꿈·버튼 잘림·
     화면 밖 요소 0 · 소형 탭 대상 0) + 320px 긴 폰트명 상태 수용

사용 예:
    python3 scripts/verify_jamomaker.py
    python3 scripts/verify_jamomaker.py --html index.html --out verify_out

필요 환경: Python 3.10+, playwright(Chromium), fonttools.
헤드리스 Chromium 이 시스템 라이브러리 부족으로 실패하는 환경에서는
JAMOMAKER_SYSROOT (또는 /workspace/*/sysroot) 아래 .so 를 자동으로 LD_LIBRARY_PATH 에 추가한다.
"""
import argparse
import io
import json
import logging
import os
import re
import struct
import sys
import time
from pathlib import Path

# ---------------------------------------------------------------------------
# Chromium sysroot auto-discovery (sandboxed workspace without libnspr4 etc.)
# ---------------------------------------------------------------------------
def _setup_ld_library_path():
    candidates = []
    env_sys = os.environ.get("JAMOMAKER_SYSROOT")
    if env_sys:
        candidates.append(env_sys)
    candidates += ["/workspace/track63_work/sysroot", "/workspace/track65_work/sysroot",
                   str(Path(__file__).resolve().parent.parent / "sysroot")]
    for base in candidates:
        if os.path.isdir(base) and os.path.exists(os.path.join(base, "usr/lib/x86_64-linux-gnu/libnspr4.so")):
            libdirs = sorted({str(p.parent) for p in Path(base).rglob("*.so*")})
            cur = os.environ.get("LD_LIBRARY_PATH", "")
            os.environ["LD_LIBRARY_PATH"] = ":".join(libdirs) + (":" + cur if cur else "")
            return True
    return False


_setup_ld_library_path()

from playwright.sync_api import sync_playwright  # noqa: E402

from fontTools.ttLib import TTFont  # noqa: E402
from fontTools.pens.recordingPen import RecordingPen  # noqa: E402

# ---------------------------------------------------------------------------
# Constants mirroring the app's locked character sets
# ---------------------------------------------------------------------------
CHO_LIST = list("ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ")           # 19
JUNG_LIST = list("ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ")    # 21
JONG_LIST = [""] + list("ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ")  # 28
COMPAT_JAMO_51 = list("ㄱㄲㄳㄴㄵㄶㄷㄸㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅃㅄㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
                      "ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ")
EN_52 = list("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz")
DIGITS_10 = list("0123456789")
ASCII_SYM_32 = ['~', '!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '_', '+', '-', '=', '[', ']',
                '{', '}', '|', ';', ':', "'", '"', ',', '.', '/', '<', '>', '?', '\\', '`']
KO_SYM_12 = ['₩', '·', '…', '‘', '’', '“', '”', '♥', '♡', '★', '☆', '→']
SP_54 = DIGITS_10 + ASCII_SYM_32 + KO_SYM_12
ALL_SYLLABLES = [chr(c) for c in range(0xAC00, 0xD7A4)]          # 11,172
EXPECTED_CMAP = 1 + 51 + 52 + 54 + 11172                         # space + jamo + EN + SP + syllables = 11,330

# JAMO-11: 390x844 모바일 반응형 감사 스크립트
MOBILE_AUDIT_JS = r"""() => {
  const vw = window.innerWidth;
  const out = { innerWidth: vw, scrollWidth: document.documentElement.scrollWidth, overflowX: document.documentElement.scrollWidth - vw,
    offenders: [], wrappedShortButtons: [], clippedButtons: [], tinyTargets: [] };
  const vis = (el) => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };
  const describe = (el) => {
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    const txt = (el.innerText || el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 28);
    if (txt) s += ' "' + txt + '"';
    return s;
  };
  const inHScroll = (el) => {
    let p = el.parentElement;
    while (p && p !== document.body) {
      const cs = getComputedStyle(p);
      if (cs.overflowX === 'auto' || cs.overflowX === 'scroll') return true;
      p = p.parentElement;
    }
    return false;
  };
  const all = Array.from(document.querySelectorAll('body *'));
  for (const el of all) {
    if (!vis(el)) continue;
    if (inHScroll(el)) continue;
    const r = el.getBoundingClientRect();
    if (r.right > vw + 1 || r.left < -1) out.offenders.push({ el: describe(el), left: Math.round(r.left), right: Math.round(r.right) });
  }
  const countLines = (el) => {
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    const centres = [];
    let n;
    while ((n = walker.nextNode())) {
      if (!n.textContent.trim()) continue;
      const rg = document.createRange(); rg.selectNodeContents(n);
      for (const rc of rg.getClientRects()) {
        if (rc.width > 0.5 && rc.height > 0.5) { const cy = (rc.top + rc.bottom) / 2; if (!centres.some(c => Math.abs(c - cy) < 7)) centres.push(cy); }
      }
    }
    return centres.length;
  };
  for (const el of all) {
    if (!vis(el) || inHScroll(el)) continue;
    if (!el.matches('button, label, a')) continue;
    const r = el.getBoundingClientRect();
    const txt = (el.innerText || '').trim().replace(/\s+/g, ' ');
    const cs = getComputedStyle(el);
    const overflowHidden = cs.overflow === 'hidden' || cs.overflowX === 'hidden' || cs.overflow === 'clip';
    if (r.right > vw + 1 || r.left < -1 || (overflowHidden && (el.scrollWidth > el.clientWidth + 2 || el.scrollHeight > el.clientHeight + 2))) {
      out.clippedButtons.push({ el: describe(el), left: Math.round(r.left), right: Math.round(r.right) });
    } else if (el.tagName === 'BUTTON' && countLines(el) > 1 && txt.length <= 12) {
      out.wrappedShortButtons.push({ el: describe(el), lines: countLines(el) });
    }
  }
  for (const el of all) {
    if (!vis(el) || inHScroll(el)) continue;
    if (!el.matches('button, a, label, input[type=checkbox], input[type=radio]')) continue;
    if (el.type === 'file') continue;
    if (el.tagName === 'INPUT' && el.closest('label')) {
      const lr = el.closest('label').getBoundingClientRect();
      if (lr.height >= 32) continue;
    }
    const r = el.getBoundingClientRect();
    if (r.height < 28 || r.width < 24) out.tinyTargets.push({ el: describe(el), w: Math.round(r.width), h: Math.round(r.height) });
  }
  return out;
}"""


class Checker:
    def __init__(self):
        self.results = []
        self.t0 = time.time()

    def check(self, name, ok, detail=""):
        self.results.append({"name": name, "ok": bool(ok), "detail": str(detail)})
        mark = "PASS" if ok else "FAIL"
        print(f"  [{mark}] {name}" + (f" — {detail}" if detail else ""), flush=True)
        return bool(ok)

    def info(self, name, detail):
        self.results.append({"name": name, "ok": True, "detail": str(detail), "info": True})
        print(f"  [INFO] {name} — {detail}", flush=True)

    @property
    def failed(self):
        return [r for r in self.results if not r["ok"]]

    def summary(self):
        total = len([r for r in self.results if not r.get("info")])
        passed = len([r for r in self.results if not r.get("info") and r["ok"]])
        print(f"\n=== {passed}/{total} checks passed · {time.time() - self.t0:.1f}s ===", flush=True)
        return passed == total


# ---------------------------------------------------------------------------
# Font validation helpers
# ---------------------------------------------------------------------------
def _read_sfnt_directory(raw: bytes):
    """Parse the raw sfnt table directory (do not trust fontTools normalisation)."""
    if len(raw) < 12:
        raise ValueError("file too small for sfnt header")
    sfnt_version, num_tables = struct.unpack(">IH", raw[:6])
    tables = {}
    for i in range(num_tables):
        off = 12 + i * 16
        tag = raw[off:off + 4].decode("latin-1")
        checksum, offset, length = struct.unpack(">III", raw[off + 4:off + 16])
        tables[tag] = {"checksum": checksum, "offset": offset, "length": length,
                       "data": raw[offset:offset + length]}
    return sfnt_version, tables


def _sfnt_checksum(data: bytes) -> int:
    pad = (-len(data)) % 4
    data = data + b"\0" * pad
    total = 0
    for (v,) in struct.iter_unpack(">I", data):
        total = (total + v) & 0xFFFFFFFF
    return total


class _WarnCapture(logging.Handler):
    def __init__(self):
        super().__init__(level=logging.WARNING)
        self.records = []

    def emit(self, record):
        self.records.append(record.getMessage())


def validate_font(path, fmt, checker: Checker, label, expect_preset_strokes=False):
    """cmap / head / JAMO / glyph outline consistency checks via fontTools + raw sfnt parse."""
    raw = Path(path).read_bytes()
    sfnt_version, raw_tables = _read_sfnt_directory(raw)
    info = {"path": str(path), "size": len(raw)}

    # --- raw sfnt / head table ------------------------------------------------
    has_required = all(t in raw_tables for t in ("head", "hhea", "maxp", "hmtx", "cmap", "name", "post", "OS/2"))
    checker.check(f"{label}: 필수 테이블(head·hhea·maxp·hmtx·cmap·name·post·OS/2)",
                  has_required, f"tables={sorted(raw_tables)}")
    head_len = raw_tables.get("head", {}).get("length")
    checker.check(f"{label}: head 테이블 54바이트(규격)", head_len == 54, f"raw head length={head_len}")
    has_jamo_raw = "JAMO" in raw_tables
    checker.check(f"{label}: JAMO 테이블 존재(원시 sfnt)", has_jamo_raw,
                  f"length={raw_tables.get('JAMO', {}).get('length')}")

    # --- fontTools load with warning capture ---------------------------------
    warn = _WarnCapture()
    root_logger = logging.getLogger("fontTools")
    root_logger.addHandler(warn)
    old_level = root_logger.level
    root_logger.setLevel(logging.WARNING)
    try:
        font = TTFont(io.BytesIO(raw), lazy=False)
    finally:
        root_logger.removeHandler(warn)
        root_logger.setLevel(old_level)
    ft_warnings = [w for w in warn.records if "timestamp" not in w.lower()]
    checker.check(f"{label}: fontTools 로드 경고 0", len(ft_warnings) == 0, str(ft_warnings[:3]))

    # head fields
    head = font["head"]
    head_ok = (head.unitsPerEm == 1000 and head.magicNumber == 0x5F0F3CF5 and head.indexToLocFormat in (0, 1))
    checker.check(f"{label}: head unitsPerEm=1000 · magic · indexToLocFormat",
                  head_ok, f"unitsPerEm={head.unitsPerEm} magic=0x{head.magicNumber:08X} locaFmt={head.indexToLocFormat}")
    # whole-font checksum (checkSumAdjustment included) must equal 0xB1B0AFBA
    hd = raw_tables["head"]
    if hd["length"] == 54:
        whole = _sfnt_checksum(raw)
        adj_val = struct.unpack(">I", raw[hd["offset"] + 8:hd["offset"] + 12])[0]
        checker.check(f"{label}: head checkSumAdjustment 정합(전체 체크섬 0xB1B0AFBA)",
                      whole == 0xB1B0AFBA and adj_val != 0,
                      f"whole=0x{whole:08X} adjustment=0x{adj_val:08X}")
    bad_tbl_cs = []
    for tag, t in raw_tables.items():
        data = bytearray(t["data"])
        if tag == "head" and len(data) >= 12:
            data[8:12] = b"\0\0\0\0"
        if _sfnt_checksum(bytes(data)) != t["checksum"]:
            bad_tbl_cs.append(tag)
    checker.check(f"{label}: 테이블 디렉터리 체크섬 전부 일치", len(bad_tbl_cs) == 0, f"bad={bad_tbl_cs}")

    # --- cmap ----------------------------------------------------------------
    try:
        cmap = font.getBestCmap() or {}
    except Exception as exc:  # noqa: BLE001
        checker.check(f"{label}: cmap 테이블 파싱(구조 정상)", False, str(exc)[:200])
        cmap = {}
    info["cmap_count"] = len(cmap)
    checker.check(f"{label}: cmap 엔트리 {EXPECTED_CMAP}자", len(cmap) == EXPECTED_CMAP, f"cmap={len(cmap)}")
    missing_syl = [ch for ch in ALL_SYLLABLES if ord(ch) not in cmap]
    checker.check(f"{label}: 11,172 음절 전부 cmap 매핑", len(missing_syl) == 0, f"missing={len(missing_syl)}")
    missing_jamo = [ch for ch in COMPAT_JAMO_51 if ord(ch) not in cmap]
    checker.check(f"{label}: 호환 자모 51자 전부 cmap 매핑", len(missing_jamo) == 0,
                  f"missing={''.join(missing_jamo) or 0}")
    missing_ascii = [ch for ch in (EN_52 + SP_54) if ord(ch) not in cmap]
    checker.check(f"{label}: 영문 52+특수기호 54 전부 cmap 매핑", len(missing_ascii) == 0,
                  f"missing={len(missing_ascii)}")
    # cmap must be a real format 4 subtable covering BMP unicode
    cmap_table = font["cmap"]
    fmts = sorted({st.format for st in cmap_table.tables if st.isUnicode()})
    checker.check(f"{label}: cmap 유니코드 서브테이블(format 4 포함)", 4 in fmts, f"formats={fmts}")

    # --- glyph outlines ------------------------------------------------------
    glyph_order = font.getGlyphOrder()
    num_glyphs = font["maxp"].numGlyphs
    checker.check(f"{label}: maxp.numGlyphs == glyphOrder 길이 == cmap+1",
                  num_glyphs == len(glyph_order) == len(cmap) + 1,
                  f"maxp={num_glyphs} order={len(glyph_order)} cmap={len(cmap)}")

    empty = empty_compat = None
    if fmt == "ttf":
        glyf = font["glyf"]
        def n_contours(gn):
            return glyf[gn].numberOfContours if gn in glyf else 0
        checker.check(f"{label}: TTF glyf/loca 테이블 존재", "glyf" in font and "loca" in font,
                      f"glyf={len(glyf.glyphs)}")
    else:
        checker.check(f"{label}: OTF CFF 테이블 존재", "CFF " in font, f"tables={[t for t in font.keys() if t in ('CFF ', 'glyf')]}")
        glyph_set = font.getGlyphSet()
        _cache = {}
        def n_contours(gn):
            if gn not in _cache:
                pen = RecordingPen()
                try:
                    glyph_set[gn].draw(pen)
                    _cache[gn] = sum(1 for op, _ in pen.value if op == "moveTo")
                except Exception:
                    _cache[gn] = 0
            return _cache[gn]

    empty_syl = [ch for ch in ALL_SYLLABLES if ord(ch) not in cmap or n_contours(cmap[ord(ch)]) <= 0]
    checker.check(f"{label}: 11,172 음절 전부 비어있지 않은 윤곽", len(empty_syl) == 0,
                  f"empty={len(empty_syl)} {''.join(empty_syl[:10])}")
    empty_compat = [ch for ch in COMPAT_JAMO_51 if ord(ch) not in cmap or n_contours(cmap[ord(ch)]) <= 0]
    checker.check(f"{label}: 호환 자모 51자 전부 비어있지 않은 윤곽", len(empty_compat) == 0,
                  f"empty={len(empty_compat)} {''.join(empty_compat[:20])}")
    # also report a couple of representative contour counts for the log (개/게/괘/궤/닭/값)
    if cmap:
        rep = {ch: n_contours(cmap.get(ord(ch))) if ord(ch) in cmap else None for ch in "개게괘궤닭값"}
        info["representative_contours"] = rep
        print(f"    representative contours: {rep}", flush=True)

    # --- JAMO embedded project table ----------------------------------------
    jamo_ok = False; jamo_info = {}
    if has_jamo_raw:
        try:
            jamo_bytes = font["JAMO"].data if hasattr(font["JAMO"], "data") else raw_tables["JAMO"]["data"]
            proj = json.loads(bytes(jamo_bytes).decode("utf-8"))
            strokes = proj.get("strokes") or {}
            jamo_info = {"keys": len(strokes), "fontName": proj.get("fontName"), "seed": proj.get("seed"),
                         "settings": proj.get("settings")}
            base_ok = isinstance(proj, dict) and "seed" in proj and "settings" in proj and "strokes" in proj
            if expect_preset_strokes:
                base_ok = base_ok and ("ㅐ" in strokes) and ("ㅔ" in strokes) and ("ㅏ" in strokes)
            jamo_ok = base_ok
        except Exception as exc:  # noqa: BLE001
            jamo_info = {"error": str(exc)}
    checker.check(f"{label}: JAMO 테이블 JSON 파싱·필드 정합", jamo_ok, json.dumps(jamo_info, ensure_ascii=False)[:200])

    # --- hmtx / hhea consistency --------------------------------------------
    hmtx = font["hmtx"].metrics
    checker.check(f"{label}: hmtx 글리프 수 == numGlyphs", len(hmtx) == num_glyphs, f"hmtx={len(hmtx)}")
    font.close()
    return info


# ---------------------------------------------------------------------------
# Browser helpers
# ---------------------------------------------------------------------------
def new_project(pg, name):
    pg.click("#btn-home-new")
    pg.wait_for_timeout(250)
    pg.fill("#setup-font-name", name)
    pg.locator("#setup-font-name").dispatch_event("input")
    pg.wait_for_timeout(150)
    for _ in range(3):
        pg.click("#btn-wiz-next")
        pg.wait_for_timeout(180)


def download_ttf(pg, out_dir, filename, fmt="ttf"):
    pg.check("#chk-format-ttf" if fmt == "ttf" else "#chk-format-otf")
    pg.wait_for_timeout(100)
    with pg.expect_download(timeout=180000) as di:
        pg.click("#btn-build-font")
    d = di.value
    path = os.path.join(out_dir, filename)
    d.save_as(path)
    pg.wait_for_timeout(400)
    status = pg.locator("#build-status").inner_text()
    return path, status


def main():
    ap = argparse.ArgumentParser(description="jamomaker v2 자동 검증 하네스")
    ap.add_argument("--html", default=str(Path(__file__).resolve().parent.parent / "index.html"),
                    help="검증할 index.html 경로 (기본: 저장소 루트 index.html)")
    ap.add_argument("--out", default="verify_out", help="산출물(폰트·리포트) 출력 디렉터리")
    ap.add_argument("--keep-page-screenshots", action="store_true", help="단계별 스크린샷 저장")
    args = ap.parse_args()

    html_path = Path(args.html).resolve()
    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    url = html_path.as_uri()
    ck = Checker()
    report = {"html": str(html_path), "url": url, "started": time.strftime("%Y-%m-%d %H:%M:%S")}
    print(f"jamomaker verify harness\n  html : {html_path}\n  out  : {out_dir}\n", flush=True)
    html_text = html_path.read_text(encoding="utf-8")

    # ------------------------------------------------------------------
    print("[0] JAMO-13 정적 Tailwind CSS 내장 검사", flush=True)
    cdn_hits = html_text.count("cdn.tailwindcss.com") + html_text.count('src="https://cdn.tailwindcss.com')
    ck.check("JAMO-13 Tailwind Play CDN 스크립트 제거 (cdn.tailwindcss.com 0회)", cdn_hits == 0,
             f"cdn_occurrences={cdn_hits}")
    m_css = re.search(r'<style id="tailwind-static">(.*?)</style>', html_text, re.S)
    inline_css = m_css.group(1) if m_css else ""
    css_ok = (len(inline_css) >= 15000
              and "box-sizing:border-box" in inline_css
              and ":after,:before{" in inline_css
              and ".flex{" in inline_css and ".hidden{" in inline_css
              and ".max-w-7xl" in inline_css and ".grid-cols-1" in inline_css
              and ".sm\\:grid-cols-2" in inline_css
              and "@media (min-width:640px)" in inline_css and "@media (min-width:1024px)" in inline_css)
    ck.check("JAMO-13 인라인 Tailwind CSS 내장 (preflight · utilities · sm/lg 반응형 미디어쿼리)", css_ok,
             f"inline_css={len(inline_css)} B · rules≈{inline_css.count('{')}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
        ctx = browser.new_context(viewport={"width": 1280, "height": 950}, accept_downloads=True)
        pg = ctx.new_page()
        errs = []
        warns = []
        pg.on("console", lambda m: errs.append(("console.error", m.text[:400])) if m.type == "error" else None)
        pg.on("console", lambda m: warns.append(("console.warning", m.text[:300])) if m.type == "warning" else None)
        pg.on("pageerror", lambda e: errs.append(("pageerror", str(e)[:600])))
        pg.goto(url, wait_until="load", timeout=60000)
        pg.wait_for_timeout(1500)

        # ------------------------------------------------------------------
        print("[1] 앱 로드 · 기본 UI", flush=True)
        title = pg.title()
        ck.check("앱 로드 오류 0 (console.error/pageerror)", len(errs) == 0, str(errs[:3]))
        ck.check("JAMO-13 로드 콘솔 warning 0 (Tailwind Play CDN 프로덕션 경고 제거)", len(warns) == 0, str(warns[:3]))
        ck.check("타이틀 버전 v5.7", "v5.7" in title, title)
        ck.check("헤더 버전 배지 v5.7", pg.locator("header").inner_text().find("v5.7") >= 0 or
                 pg.evaluate("document.body.innerText.includes('v5.7')"), "header badge")

        # ------------------------------------------------------------------
        print("[2] 기본 프리셋 자모 전수 존재 (JAMO-06)", flush=True)
        new_project(pg, "VerifyPreset")
        pg.click("#btn-apply-preset")
        pg.wait_for_timeout(300)
        preset = pg.evaluate("""() => {
          const cnt = ch => { const g = buildGlyphData(ch); return g.contours ? g.contours.length : 0; };
          const out = {};
          out.presetKeyCount = Object.keys(state.strokes).length;
          out.hasAe = Array.isArray(state.strokes['ㅐ']) && state.strokes['ㅐ'].length > 0;
          out.hasE = Array.isArray(state.strokes['ㅔ']) && state.strokes['ㅔ'].length > 0;
          const CHO_LIST2 = Array.from('ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ');
          const JUNG_LIST2 = Array.from('ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ');
          const JONG_LIST2 = Array.from('ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ');
          out.choEmpty = CHO_LIST2.filter(c => cnt(c) === 0);
          out.jungEmpty = JUNG_LIST2.filter(c => cnt(c) === 0);
          out.jongEmpty = JONG_LIST2.filter(c => cnt(c) === 0);
          out.choCounts = Object.fromEntries(CHO_LIST2.map(c => [c, cnt(c)]));
          out.jungCounts = Object.fromEntries(JUNG_LIST2.map(c => [c, cnt(c)]));
          out.jongCounts = Object.fromEntries(JONG_LIST2.map(c => [c, cnt(c)]));
          out.compat51Empty = COMPAT_JAMO_51.filter(c => cnt(c) === 0);
          // 11,172 syllables: roundtrip + non-empty + contour-count component completeness
          const C = Object.assign({}, out.choCounts, out.jungCounts, out.jongCounts);
          let rtOk = 0, rtBad = 0, emptySyl = 0, compBad = 0, compBadExamples = [];
          for (let code = 0xAC00; code <= 0xD7A3; code++) {
            const ch = String.fromCharCode(code);
            const info = splitHangulSyllable(ch);
            if (makeHangulSyllable(info.cho, info.jung, info.jong) === ch) rtOk++; else rtBad++;
            const g = buildGlyphData(ch);
            const got = g.contours ? g.contours.length : 0;
            if (got === 0) emptySyl++;
            const exp = (C[info.cho] || 0) + (C[info.jung] || 0) + (info.jong ? (C[info.jong] || 0) : 0);
            if (got !== exp) {
              compBad++;
              if (compBadExamples.length < 8) compBadExamples.push(ch + ':' + got + '/' + exp);
            }
          }
          out.roundTrip = { ok: rtOk, bad: rtBad };
          out.emptySyllables = emptySyl;
          out.componentMismatch = compBad;
          out.componentMismatchExamples = compBadExamples;
          out.sampleSyllableContours = ['개','게','괘','궤','닭','값','앉','핥','읊','가'].map(ch => ch + ':' + buildGlyphData(ch).contours.length);
          // JAMO-14: sub-glyph contour cache effectiveness over the 11,172-syllable sweep
          if (typeof _jamoContourStats !== 'undefined' && typeof invalidateGlyphCaches === 'function') {
            out.glyphCache = { hits: _jamoContourStats.hits, misses: _jamoContourStats.misses, size: (typeof _jamoContourCache !== 'undefined' ? _jamoContourCache.size : -1) };
            out.glyphCacheHitRate = +(_jamoContourStats.hits / Math.max(1, _jamoContourStats.hits + _jamoContourStats.misses)).toFixed(4);
            const c32 = JSON.stringify(buildGlyphData('가').contours);
            state.settings.strokeWidth = 46; invalidateGlyphCaches();
            const c46 = JSON.stringify(buildGlyphData('가').contours);
            state.settings.strokeWidth = 32; invalidateGlyphCaches();
            const c32b = JSON.stringify(buildGlyphData('가').contours);
            out.cacheInvalidation = { changed: c32 !== c46, restored: c32 === c32b };
          }
          return out;
        }""")
        report["preset"] = preset
        ck.check("프리셋 획 키 26개 (ㅐ·ㅔ 포함)", preset["presetKeyCount"] == 26 and preset["hasAe"] and preset["hasE"],
                 f"keys={preset['presetKeyCount']} ㅐ={preset['hasAe']} ㅔ={preset['hasE']}")
        ck.check("19 초성 빈 글리프 0", len(preset["choEmpty"]) == 0, "".join(preset["choEmpty"]) or "empty=0")
        ck.check("21 중성 빈 글리프 0", len(preset["jungEmpty"]) == 0, "".join(preset["jungEmpty"]) or "empty=0")
        ck.check("28 종성(겹받침 11자 포함) 빈 글리프 0", len(preset["jongEmpty"]) == 0, "".join(preset["jongEmpty"]) or "empty=0")
        ck.check("호환 자모 51자 빈 글리프 0", len(preset["compat51Empty"]) == 0, "".join(preset["compat51Empty"]) or "empty=0")
        ck.check("11,172 음절 분해↔조합 라운드트립", preset["roundTrip"] == {"ok": 11172, "bad": 0}, str(preset["roundTrip"]))
        ck.check("11,172 음절 빈 글리프 0", preset["emptySyllables"] == 0, f"empty={preset['emptySyllables']}")
        ck.check("11,172 음절 성분 완전성(윤곽수=초성+중성+종성)", preset["componentMismatch"] == 0,
                 f"mismatch={preset['componentMismatch']} {preset['componentMismatchExamples']}")
        ck.info("대표 음절 윤곽 수", " ".join(preset["sampleSyllableContours"]))
        gcache = preset.get("glyphCache") or {}
        ck.check("JAMO-14 buildGlyphData 서브글리프 캐시 적중률 ≥ 95% (11,172 음절 전수)",
                 preset.get("glyphCacheHitRate", 0) >= 0.95 and gcache.get("misses", 99999) <= 1000,
                 f"hits={gcache.get('hits')} misses={gcache.get('misses')} rate={preset.get('glyphCacheHitRate')} cacheSize={gcache.get('size')}")
        inv = preset.get("cacheInvalidation") or {}
        ck.check("JAMO-14 캐시 무효화 (굵기 변경→윤곽 갱신 · 복원→동일 윤곽)",
                 bool(inv.get("changed")) and bool(inv.get("restored")), json.dumps(inv))

        # ------------------------------------------------------------------
        print("[3] 프리셋 11,172자 전체 TTF/OTF 빌드 + fontTools 검증", flush=True)
        pg.click("#btn-start-tablet")
        pg.wait_for_timeout(350)
        pg.click("#btn-pad-to-export")
        pg.wait_for_timeout(400)
        pg.uncheck("#chk-subset-ksx")
        pg.wait_for_timeout(100)
        pack = pg.evaluate("""() => {
          const chars = [' '].concat(COMPAT_JAMO_51, EN_52, SP_54, getKsx1001Chars());
          const uniq = Array.from(new Set(chars));
          const items = [makeNotdefGlyphData()];
          for (const ch of uniq) items.push(buildGlyphData(ch));
          const jamo = getEmbeddedProjectBytes();
          const a = new Uint8Array(compileTrueTypeBuffer('PackCheck', items, jamo));
          const b = new Uint8Array(injectJamoTableIntoSfnt(compileTrueTypeBuffer('PackCheck', items), jamo));
          let same = a.length === b.length;
          if (same) for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) { same = false; break; }
          return { same, len: a.length, glyphs: items.length };
        }""")
        ck.check("JAMO-14 단일 패스 JAMO 패킹 (TTF: compile(jamo) == injectJamoTableIntoSfnt 바이트 동일)",
                 bool(pack.get("same")), json.dumps(pack))
        t_ttf = time.time()
        ttf_path, ttf_status = download_ttf(pg, out_dir, "verify_preset_full.jamo.ttf", "ttf")
        ttf_wall_ms = int((time.time() - t_ttf) * 1000)
        report["preset_ttf_build_ms"] = ttf_wall_ms
        ck.check("프리셋 전체 TTF 빌드 완료(11,331글리프)", "11331글리프" in ttf_status and "완료!" in ttf_status,
                 f"{ttf_status} · {os.path.getsize(ttf_path)} B")
        m_ttf_ms = re.search(r"· (\d+) ms\)", ttf_status)
        ttf_app_ms = int(m_ttf_ms.group(1)) if m_ttf_ms else None
        report["preset_ttf_app_ms"] = ttf_app_ms
        report["preset_ttf"] = validate_font(ttf_path, "ttf", ck, "프리셋TTF", expect_preset_strokes=True)

        t_otf = time.time()
        otf_path, otf_status = download_ttf(pg, out_dir, "verify_preset_full.jamo.otf", "otf")
        otf_wall_ms = int((time.time() - t_otf) * 1000)
        report["preset_otf_build_ms"] = otf_wall_ms
        ck.check("프리셋 전체 OTF 빌드 완료(11,331글리프)", "11331글리프" in otf_status and "완료!" in otf_status,
                 f"{otf_status} · {os.path.getsize(otf_path)} B")
        ck.check("JAMO-10 전체 OTF 빌드 가속(다운로드 포함 < 5,000 ms)", otf_wall_ms < 5000,
                 f"{otf_wall_ms} ms · {os.path.getsize(otf_path)} B")
        m_otf_ms = re.search(r"· (\d+) ms\)", otf_status)
        otf_app_ms = int(m_otf_ms.group(1)) if m_otf_ms else None
        report["preset_otf_app_ms"] = otf_app_ms
        ck.check("JAMO-14 전체 TTF/OTF 빌드 앱 보고 소요시간 < 5,000 ms (서브글리프 캐시 · 단일 패스 JAMO 패킹 적용)",
                 ttf_app_ms is not None and otf_app_ms is not None and ttf_app_ms < 5000 and otf_app_ms < 5000,
                 f"TTF {ttf_app_ms} ms (wall {ttf_wall_ms} ms) · OTF {otf_app_ms} ms (wall {otf_wall_ms} ms)")
        report["preset_otf"] = validate_font(otf_path, "otf", ck, "프리셋OTF", expect_preset_strokes=True)
        bstats = pg.evaluate("""() => ({ last: window.__jamomakerLastBuild || null,
          btnText: document.getElementById('btn-build-font').textContent, btnDisabled: document.getElementById('btn-build-font').disabled,
          statusText: document.getElementById('build-status').textContent, building: isBuildingFont })""")
        report["last_build"] = bstats.get("last")
        ck.check("JAMO-14 빌드 완료 UX (소요시간 ms 표시 · 버튼 복원 · __jamomakerLastBuild 기록)",
                 bool(bstats.get("last")) and bstats["last"].get("format") == "otf" and bstats["last"].get("glyphs") == 11331
                 and bstats["last"].get("totalMs", 0) > 0 and " ms)" in bstats.get("statusText", "")
                 and "폰트 빌드 및 다운로드" in bstats.get("btnText", "") and bstats.get("btnDisabled") is False
                 and bstats.get("building") is False,
                 json.dumps(bstats, ensure_ascii=False)[:260])
        guard = pg.evaluate("""async () => {
          const orig = window.downloadBlob; let calls = 0; window.downloadBlob = () => { calls++; };
          const p1 = buildAndDownloadFont(); const p2 = buildAndDownloadFont();
          await Promise.all([p1, p2]);
          window.downloadBlob = orig;
          return { calls, building: isBuildingFont, disabled: document.getElementById('btn-build-font').disabled };
        }""")
        ck.check("JAMO-14 빌드 재진입 가드 (더블클릭해도 빌드 1회)",
                 guard.get("calls") == 1 and guard.get("building") is False and guard.get("disabled") is False,
                 json.dumps(guard))

        if args.keep_page_screenshots:
            pg.screenshot(path=str(out_dir / "verify_preset_built.png"))

        # ------------------------------------------------------------------
        print("[4] OMR 회전 샘플 스캔 → 스캔 글리프 TTF (JAMO-07)", flush=True)
        # fresh project WITHOUT preset so the scanned glyphs are the only source
        pg.evaluate("switchMode('home')")
        pg.wait_for_timeout(300)
        pg.click("#btn-home-new")
        pg.wait_for_timeout(250)
        pg.fill("#setup-font-name", "VerifyScan")
        pg.locator("#setup-font-name").dispatch_event("input")
        pg.wait_for_timeout(150)
        for _ in range(3):
            pg.click("#btn-wiz-next")
            pg.wait_for_timeout(180)
        pg.click("#btn-start-pdf")
        pg.wait_for_timeout(350)
        pg.click("#btn-pdf-to-scan")
        pg.wait_for_timeout(350)
        pg.click("#btn-scan-demo")
        pg.wait_for_timeout(6500)

        scan = pg.evaluate("""() => {
          const out = {};
          out.queue = state.scanQueue.map(it => ({name: it.name, section: it.section, page: it.page,
            totalPages: it.totalPages, rotApplied: it.rotApplied, extracted: it.extracted.length}));
          out.keys = Object.keys(state.scannedCanvases);
          out.keyCount = out.keys.length;
          // JAMO-09: mask resolution / canvas dimensions
          out.canvasDims = {};
          let totalPx = 0;
          for (const k of out.keys) {
            const cv = state.scannedCanvases[k];
            const kk = cv.width + 'x' + cv.height;
            out.canvasDims[kk] = (out.canvasDims[kk] || 0) + 1;
            totalPx += cv.width * cv.height;
          }
          out.totalPixels = totalPx;
          out.maskSize = (typeof SCAN_MASK_SIZE === 'number') ? SCAN_MASK_SIZE : 0;
          const measure = (key) => {
            const cv = state.scannedCanvases[key];
            if (!cv) return null;
            const d = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data;
            let dark = 0;
            for (let i = 0; i < d.length; i += 4) {
              const lum = 0.299 * d[i] + 0.587 * d[i+1] + 0.114 * d[i+2];
              if (d[i+3] > 100 && lum < 128) dark++;
            }
            const g = buildGlyphData(key);
            const cs = g.contours || [];
            const lens = cs.map(c => c.length);
            let pts = 0, minX = 1e9, minY = 1e9, maxX = -1e9, maxY = -1e9;
            cs.forEach(c => c.forEach(([x, y]) => { pts++; if (x < minX) minX = x; if (x > maxX) maxX = x; if (y < minY) minY = y; if (y > maxY) maxY = y; }));
            const isAxisRect = (c) => {
              if (c.length !== 4) return false;
              for (let i = 0; i < 4; i++) {
                const a = c[i], b = c[(i + 1) % 4];
                if (a[0] !== b[0] && a[1] !== b[1]) return false;
              }
              return true;
            };
            const rect4 = cs.filter(isAxisRect).length;
            return { key, dark, contourCount: cs.length, pointCount: pts, rectContours: rect4,
                     avgPts: cs.length ? +(pts / cs.length).toFixed(1) : 0, bbox: [minX, minY, maxX, maxY], lens };
          };
          out.samples = ['A', 'B', 'C', 'D', 'E', '0', '1', '2', '@'].map(measure);
          // every scanned key must yield a non-empty, non-blocky outline
          out.blockyKeys = out.keys.filter(k => {
            const g = buildGlyphData(k);
            const cs = g.contours || [];
            const isAxisRect = (c) => {
              if (c.length !== 4) return false;
              for (let i = 0; i < 4; i++) {
                const a = c[i], b = c[(i + 1) % 4];
                if (a[0] !== b[0] && a[1] !== b[1]) return false;
              }
              return true;
            };
            return cs.length === 0 || cs.some(isAxisRect);
          });
          out.emptyKeys = out.keys.filter(k => (buildGlyphData(k).contours || []).length === 0);
          // JAMO-09: traced iso-contour fidelity vs mask ink (Dice coefficient on the 128px canvas)
          const diceArr = [];
          for (const k of out.keys) {
            const cv = state.scannedCanvases[k];
            const gw = cv.width, gh = cv.height;
            const img = cv.getContext('2d').getImageData(0, 0, gw, gh).data;
            const ink = new Uint8Array(gw * gh);
            let inkCnt = 0;
            for (let i = 0; i < gw * gh; i++) {
              const lum = 0.299 * img[i * 4] + 0.587 * img[i * 4 + 1] + 0.114 * img[i * 4 + 2];
              if (img[i * 4 + 3] > 100 && lum < 128) { ink[i] = 1; inkCnt++; }
            }
            const loops = _traceScanLoops(cv);
            const tc = document.createElement('canvas'); tc.width = gw; tc.height = gh;
            const tctx = tc.getContext('2d'); tctx.fillStyle = '#000';
            const path = new Path2D();
            for (const loop of loops) {
              const p = loop.pts; if (p.length < 3) continue;
              path.moveTo(p[0][0], p[0][1]);
              for (let i = 1; i < p.length; i++) path.lineTo(p[i][0], p[i][1]);
              path.closePath();
            }
            tctx.fill(path, 'evenodd');
            const td = tctx.getImageData(0, 0, gw, gh).data;
            let inter = 0, traced = 0;
            for (let i = 0; i < gw * gh; i++) { if (td[i * 4 + 3] > 128) { traced++; if (ink[i]) inter++; } }
            diceArr.push(2 * inter / (inkCnt + traced || 1));
          }
          out.diceAvg = diceArr.length ? +(diceArr.reduce((a, b) => a + b, 0) / diceArr.length).toFixed(4) : 0;
          out.diceMin = diceArr.length ? +Math.min(...diceArr).toFixed(4) : 0;
          return out;
        }""")
        report["scan"] = scan
        ck.check("회전 샘플 2장 자동 인식", len(scan["queue"]) == 2, json.dumps(scan["queue"], ensure_ascii=False)[:220])
        rots = sorted(it["rotApplied"] for it in scan["queue"])
        ck.check("90°/180° 회전 자동 보정(270°/180° 적용)", rots == [180, 270], f"rotApplied={rots}")
        ck.check("각 페이지 18자 추출", all(it["extracted"] == 18 for it in scan["queue"]),
                 str([it["extracted"] for it in scan["queue"]]))
        ck.check("스캔 글리프 키 36개", scan["keyCount"] == 36, f"keys={scan['keyCount']}")
        ck.check("JAMO-09 스캔 마스크 128×128 (36키 전부)",
                 scan.get("maskSize") == 128 and scan.get("canvasDims") == {"128x128": 36},
                 f"maskSize={scan.get('maskSize')} dims={scan.get('canvasDims')} px={scan.get('totalPixels')}")
        ck.check("JAMO-09 스캔 윤곽 충실도 Dice 평균 ≥ 0.96 · 최소 ≥ 0.93",
                 scan.get("diceAvg", 0) >= 0.96 and scan.get("diceMin", 0) >= 0.93,
                 f"avg={scan.get('diceAvg')} min={scan.get('diceMin')}")
        sample = {s["key"]: s for s in scan["samples"] if s}
        ck.check("스캔 윤곽이 4px 블록 사각형이 아님(축정렬 사각형 윤곽 0)", len(scan["blockyKeys"]) == 0,
                 f"blocky={scan['blockyKeys'][:10]}")
        ck.check("모든 스캔 글리프 비어있지 않음", len(scan["emptyKeys"]) == 0, f"empty={scan['emptyKeys'][:10]}")
        ck.check("스캔 글리프 'A' 구멍(hole) 포함 2개 이상 윤곽", "A" in sample and sample["A"]["contourCount"] >= 2,
                 json.dumps(sample.get("A"), ensure_ascii=False))
        ck.check("스캔 윤곽 서브픽셀 다각형(평균 점수 ≥ 8)", all(s["avgPts"] >= 8 for s in sample.values()),
                 " ".join(f"{k}:{v['contourCount']}c/{v['avgPts']}p" for k, v in sample.items()))
        ck.check("스캔 글리프 윤곽이 박스 전체를 채우지 않음('A' bbox 폭 < 90%)",
                 "A" in sample and (sample["A"]["bbox"][2] - sample["A"]["bbox"][0]) < 900 * 0.9,
                 str(sample.get("A", {}).get("bbox")))
        if args.keep_page_screenshots:
            pg.screenshot(path=str(out_dir / "verify_scan_demo.png"))

        pg.click("#btn-scan-to-export")
        pg.wait_for_timeout(450)
        scan_ttf, scan_status = download_ttf(pg, out_dir, "verify_scan.jamo.ttf", "ttf")
        ck.check("스캔 글리프 TTF 빌드 완료", "완료!" in scan_status, f"{scan_status} · {os.path.getsize(scan_ttf)} B")
        # fontTools: scanned chars must carry real outlines in the exported font
        font = TTFont(scan_ttf)
        cm = font.getBestCmap(); glyf = font["glyf"]
        scanned_chars = [k for k in scan["keys"] if len(k) == 1]
        bad_scanned = []
        for ch in scanned_chars:
            gn = cm.get(ord(ch))
            if not gn or glyf[gn].numberOfContours <= 0:
                bad_scanned.append(ch)
        ck.check("스캔 TTF: 스캔된 36자 전부 윤곽 존재", len(bad_scanned) == 0, f"missing={''.join(bad_scanned) or 0}")
        a_gn = cm.get(ord("A")); a_glyph = glyf[a_gn] if a_gn else None
        ck.check("스캔 TTF: 'A' 다중 윤곽(구멍 포함)", a_glyph is not None and a_glyph.numberOfContours >= 2,
                 f"contours={a_glyph.numberOfContours if a_glyph else None}")
        # verify no 4-point rectangle contour remains in scanned glyphs
        rect_left = 0
        for ch in scanned_chars:
            gn = cm.get(ord(ch))
            if not gn:
                continue
            g = glyf[gn]
            coords, ends, _ = g.getCoordinates(glyf)
            pts = list(coords)
            start = 0
            for end in ends:
                loop = pts[start:end + 1]
                start = end + 1
                if len(loop) == 4 and all(
                    (loop[i][0] == loop[(i + 1) % 4][0]) or (loop[i][1] == loop[(i + 1) % 4][1])
                    for i in range(4)
                ):
                    rect_left += 1
        ck.check("스캔 TTF: 축정렬 4점 사각형 윤곽 잔존 0", rect_left == 0, f"rect4={rect_left}")
        ck.check("스캔 TTF: head 54바이트 · JAMO 테이블 존재",
                 _read_sfnt_directory(Path(scan_ttf).read_bytes())[1]["head"]["length"] == 54 and "JAMO" in font,
                 f"head={_read_sfnt_directory(Path(scan_ttf).read_bytes())[1]['head']['length']}")
        font.close()

        # ------------------------------------------------------------------
        print("[5] 모바일 390x844 반응형 점검 (JAMO-11)", flush=True)
        mctx = browser.new_context(viewport={"width": 390, "height": 844}, accept_downloads=True, is_mobile=True, has_touch=True)
        mpg = mctx.new_page()
        mpg.on("console", lambda m: errs.append(("mobile.console.error", m.text[:300])) if m.type == "error" else None)
        mpg.on("console", lambda m: warns.append(("mobile.console.warning", m.text[:300])) if m.type == "warning" else None)
        mpg.on("pageerror", lambda e: errs.append(("mobile.pageerror", str(e)[:400])))
        mpg.goto(url, wait_until="load", timeout=60000)
        mpg.wait_for_timeout(1400)
        mobile_report = {}

        def m_snap(name):
            mpg.wait_for_timeout(300)
            mpg.evaluate("window.scrollTo(0, 0)")
            mpg.wait_for_timeout(100)
            a = mpg.evaluate(MOBILE_AUDIT_JS)
            mobile_report[name] = {k: a[k] for k in ("overflowX", "scrollWidth", "innerWidth", "offenders", "wrappedShortButtons", "clippedButtons", "tinyTargets")}
            bad = len(a["offenders"]) + len(a["wrappedShortButtons"]) + len(a["clippedButtons"])
            ck.check(f"모바일 {name}: 가로 오버플로우 0 · 화면 밖 요소 0 · 버튼 잘림/줄바꿈 0",
                     a["overflowX"] <= 0 and bad == 0,
                     f"overflowX={a['overflowX']} offenders={len(a['offenders'])} wrapped={len(a['wrappedShortButtons'])} clipped={len(a['clippedButtons'])}")
            return a

        m_snap("home")
        mpg.click("#btn-home-new"); mpg.wait_for_timeout(300)
        m_snap("setup_step1")
        mpg.fill("#setup-font-name", "LongNameMobileTest2026")
        mpg.locator("#setup-font-name").dispatch_event("input"); mpg.wait_for_timeout(120)
        for _ in range(3):
            mpg.click("#btn-wiz-next"); mpg.wait_for_timeout(220)
        m_snap("setup")
        mpg.click("#btn-start-tablet"); mpg.wait_for_timeout(400)
        m_snap("pad")
        mpg.click("#btn-pad-to-export"); mpg.wait_for_timeout(450)
        m_snap("preview")
        mstate = mpg.evaluate("""async () => {
          document.getElementById('export-font-name').value = 'LongNameMobileTest2026';
          document.getElementById('chk-subset-ksx').checked = true;
          const orig = window.downloadBlob; window.downloadBlob = () => {};
          await buildAndDownloadFont();
          window.downloadBlob = orig;
          showToast('"LongNameMobileTest2026" 복원 완료! 바로 수정하고 다시 조립하세요.');
          const vw = window.innerWidth;
          const st = document.getElementById('build-status').getBoundingClientRect();
          const ts = document.getElementById('toast').getBoundingClientRect();
          return { vw, scrollWidth: document.documentElement.scrollWidth,
                   status: {left: Math.round(st.left), right: Math.round(st.right), h: Math.round(st.height), text: document.getElementById('build-status').textContent},
                   toast: {left: Math.round(ts.left), right: Math.round(ts.right), top: Math.round(ts.top), bottom: Math.round(ts.bottom), h: Math.round(ts.height)} };
        }""")
        mobile_report["long_state"] = mstate
        ck.check("모바일 긴 폰트명(24자) 빌드 상태·토스트가 390px 안에 수용",
                 mstate["scrollWidth"] <= mstate["vw"] and 0 <= mstate["status"]["left"] and mstate["status"]["right"] <= mstate["vw"]
                 and 0 <= mstate["toast"]["left"] and mstate["toast"]["right"] <= mstate["vw"] and mstate["toast"]["top"] >= 0,
                 json.dumps(mstate, ensure_ascii=False)[:220])
        mpg.evaluate("clearTimeout(window._toastTimer); document.getElementById('toast').classList.remove('opacity-100'); document.getElementById('toast').classList.add('opacity-0'); window.scrollTo(0,0)")
        mpg.evaluate("switchMode('pdf')"); mpg.wait_for_timeout(400)
        m_snap("pdf")
        mpg.evaluate("switchMode('scan')"); mpg.wait_for_timeout(300)
        m_snap("scan")
        total_tiny = sum(len(v.get("tinyTargets", [])) for v in mobile_report.values() if isinstance(v, dict) and "tinyTargets" in v)
        ck.check("모바일 탭 대상(버튼·라벨) 28px 미만 0개", total_tiny == 0, f"tiny={total_tiny}")
        report["mobile"] = mobile_report
        mctx.close()

        # ------------------------------------------------------------------
        # JAMO-12: 초소형 320×568 · 가로모드 844×390 6개 화면 감사
        # ------------------------------------------------------------------
        for (cvw, cvh) in [(320, 568), (844, 390)]:
            print(f"[6] JAMO-12 초소형/가로모드 {cvw}x{cvh} 반응형 점검", flush=True)
            cctx = browser.new_context(viewport={"width": cvw, "height": cvh}, accept_downloads=True, is_mobile=True, has_touch=True)
            cpg = cctx.new_page()
            cpg.on("console", lambda m, w=cvw, h=cvh: errs.append((f"{w}x{h}.console.error", m.text[:300])) if m.type == "error" else None)
            cpg.on("console", lambda m, w=cvw, h=cvh: warns.append((f"{w}x{h}.console.warning", m.text[:300])) if m.type == "warning" else None)
            cpg.on("pageerror", lambda e, w=cvw, h=cvh: errs.append((f"{w}x{h}.pageerror", str(e)[:400])))
            cpg.goto(url, wait_until="load", timeout=60000)
            cpg.wait_for_timeout(1400)
            compact = {}
            tiny_total = 0

            def c_snap(name, pg=cpg, report_map=compact, w=cvw, h=cvh):
                nonlocal tiny_total
                pg.wait_for_timeout(300)
                pg.evaluate("window.scrollTo(0, 0)")
                pg.wait_for_timeout(100)
                a = pg.evaluate(MOBILE_AUDIT_JS)
                report_map[name] = {k: a[k] for k in ("overflowX", "scrollWidth", "innerWidth", "offenders", "wrappedShortButtons", "clippedButtons", "tinyTargets")}
                tiny_total += len(a["tinyTargets"])
                bad = len(a["offenders"]) + len(a["wrappedShortButtons"]) + len(a["clippedButtons"])
                ck.check(f"JAMO-12 {w}×{h} {name}: 가로 오버플로우 0 · 화면 밖 요소 0 · 버튼 잘림/줄바꿈 0",
                         a["overflowX"] <= 0 and bad == 0,
                         f"overflowX={a['overflowX']} offenders={len(a['offenders'])} wrapped={len(a['wrappedShortButtons'])} clipped={len(a['clippedButtons'])}")
                return a

            c_snap("home")
            cpg.click("#btn-home-new"); cpg.wait_for_timeout(300)
            cpg.fill("#setup-font-name", "LongNameMobileTest2026")
            cpg.locator("#setup-font-name").dispatch_event("input"); cpg.wait_for_timeout(120)
            for _ in range(3):
                cpg.click("#btn-wiz-next"); cpg.wait_for_timeout(220)
            c_snap("setup")
            cpg.click("#btn-start-tablet"); cpg.wait_for_timeout(400)
            c_snap("pad")
            cpg.click("#btn-pad-to-export"); cpg.wait_for_timeout(450)
            c_snap("preview")
            if cvw == 320:
                cstate = cpg.evaluate("""async () => {
                  document.getElementById('export-font-name').value = 'LongNameMobileTest2026';
                  document.getElementById('chk-subset-ksx').checked = true;
                  const orig = window.downloadBlob; window.downloadBlob = () => {};
                  await buildAndDownloadFont();
                  window.downloadBlob = orig;
                  showToast('"LongNameMobileTest2026" 복원 완료! 바로 수정하고 다시 조립하세요.');
                  const vw = window.innerWidth;
                  const st = document.getElementById('build-status').getBoundingClientRect();
                  const ts = document.getElementById('toast').getBoundingClientRect();
                  return { vw, scrollWidth: document.documentElement.scrollWidth,
                           status: {left: Math.round(st.left), right: Math.round(st.right), h: Math.round(st.height), text: document.getElementById('build-status').textContent},
                           toast: {left: Math.round(ts.left), right: Math.round(ts.right), top: Math.round(ts.top), bottom: Math.round(ts.bottom), h: Math.round(ts.height)} };
                }""")
                compact["long_state"] = cstate
                ck.check("JAMO-12 320×568 긴 폰트명(24자) 빌드 상태·토스트 320px 안에 수용",
                         cstate["scrollWidth"] <= cstate["vw"] and 0 <= cstate["status"]["left"] and cstate["status"]["right"] <= cstate["vw"]
                         and 0 <= cstate["toast"]["left"] and cstate["toast"]["right"] <= cstate["vw"] and cstate["toast"]["top"] >= 0,
                         json.dumps(cstate, ensure_ascii=False)[:220])
                cpg.evaluate("clearTimeout(window._toastTimer); document.getElementById('toast').classList.remove('opacity-100'); document.getElementById('toast').classList.add('opacity-0'); window.scrollTo(0,0)")
            cpg.evaluate("switchMode('pdf')"); cpg.wait_for_timeout(400)
            c_snap("pdf")
            cpg.evaluate("switchMode('scan')"); cpg.wait_for_timeout(300)
            cpg.evaluate("runSyntheticRotatedDemo()"); cpg.wait_for_timeout(600)
            c_snap("scan")
            ck.check(f"JAMO-12 {cvw}×{cvh} 탭 대상(버튼·라벨) 28px 미만 0개", tiny_total == 0, f"tiny={tiny_total}")
            report[f"compact_{cvw}x{cvh}"] = compact
            cctx.close()

        # ------------------------------------------------------------------
        # JAMO-13: 오프라인(외부 요청 차단)에서도 인라인 CSS 레이아웃 적용 확인
        # ------------------------------------------------------------------
        print("[7] JAMO-13 오프라인(외부 요청 차단) 인라인 CSS 레이아웃 확인", flush=True)
        def offline_layout(vw, vh):
            octx = browser.new_context(viewport={"width": vw, "height": vh})
            opg = octx.new_page()
            opg.route("**/*", lambda route: route.continue_() if route.request.url.startswith("file:") else route.abort())
            opg.goto(url, wait_until="load", timeout=60000)
            opg.wait_for_timeout(900)
            res = opg.evaluate("""() => {
              const cs = (sel) => getComputedStyle(document.querySelector(sel));
              const st = document.getElementById('tailwind-static');
              return {
                headerPosition: cs('header').position, headerInnerDisplay: cs('header > div').display,
                setupDisplay: cs('#view-setup').display, homeDisplay: cs('#view-home').display,
                toastPosition: cs('#toast').position,
                gridCols: cs('#view-home .grid').gridTemplateColumns.split(' ').length,
                h1FontSize: cs('#view-home h1').fontSize,
                cardRadius: cs('#view-home .grid > button').borderRadius,
                maxW: cs('main').maxWidth,
                staticRules: st && st.sheet ? st.sheet.cssRules.length : 0
              };
            }""")
            octx.close()
            return res
        off_wide = offline_layout(1280, 950)
        off_narrow = offline_layout(320, 568)
        off_ok = (off_wide["headerPosition"] == "sticky" and off_wide["headerInnerDisplay"] == "flex"
                  and off_wide["setupDisplay"] == "none" and off_wide["homeDisplay"] == "block"
                  and off_wide["toastPosition"] == "fixed" and off_wide["gridCols"] == 2
                  and off_wide["h1FontSize"] == "30px" and off_wide["cardRadius"] == "16px"
                  and off_wide["maxW"] == "1280px" and off_narrow["gridCols"] == 1
                  and off_narrow["h1FontSize"] == "24px" and off_wide["staticRules"] >= 200)
        report["offline_css"] = {"wide": off_wide, "narrow": off_narrow}
        ck.check("JAMO-13 오프라인(외부 요청 차단) 인라인 CSS 레이아웃 적용 (sticky header · hidden none · 1280 2단/320 1단 그리드 · rounded-2xl 16px · 규칙 ≥200)",
                 off_ok, json.dumps({"wide": off_wide, "narrow": off_narrow}, ensure_ascii=False)[:280])

        ck.check("실행 중 콘솔/page 오류 0", len(errs) == 0, str(errs[:3]))
        ck.check("JAMO-13 전체 실행 콘솔 warning 0 (데스크톱 빌드·스캔 + 390·320·844×390)", len(warns) == 0, str(warns[:3]))
        browser.close()

    report["checks"] = ck.results
    report["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
    ok = ck.summary()
    report["ok"] = ok
    with open(out_dir / "verify_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"report: {out_dir / 'verify_report.json'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
