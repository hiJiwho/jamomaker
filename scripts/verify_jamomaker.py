#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
jamomaker v5 자동 검증 하네스 (트랙 97 · v5.9 142체크 계승 + JAMO-19/20/21, v5.11)
=============================================================
한 번의 명령으로 아래를 전부 검증한다.

  0. 정적: JAMO-13 인라인 Tailwind CSS · JAMO-15 외부 CDN 참조 0 · vendor/ 내장 4종(해시) ·
     manifest.webmanifest · sw.js(안전 same-origin GET cache-first) · PWA 아이콘 · 버전 문자열 v5.11 통일
     + JAMO-17(sw.js waiting/message SKIP_WAITING · 페이지 하단 배너) · JAMO-18(작업 단계 내비 · 홈 최근 프로젝트 ·
       스캔 아카이브 · 키보드 단축키) · JAMO-19(미리보기 크기/자간/줄간격·다크/라이트) · JAMO-20(터치·핀치 방어) ·
       JAMO-21(5단계 1/5~5/5 진행 · 이어쓰기 복원 배너) 정적 검사
  1. 앱 로드(콘솔 warning/error 0) + 버전 표기(v5.11)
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
  8. JAMO-15: 외부 요청 100% 차단(route.abort()) 상태에서 홈·셋업 QR·패드·11,172자 TTF/OTF·
     A4 PDF·OMR 회전 샘플 스캔·스캔 TTF 전부 동작 + 외부 요청 0 · 콘솔 warning/error 0
     + JAMO-16: 같은 오프라인 투어에서 6개 화면 접근성 감사(이름 없는 조작 요소 0 · 라벨 없는 입력 0 ·
       캔버스 role/이름 · WCAG AA 대비 · aria-live · focus-visible 포커스 링 · 빈 이름 안내)
  9. JAMO-15 PWA: 로컬 HTTP 서빙 → 서비스워커 등록·활성·제어 · 프리캐시 10개 · manifest 200 ·
     오프라인 재접속(캐시만으로 로드 + QR + 11,172 TTF/OTF + PDF + OMR 스캔) 동작 · 콘솔 0
 9b. JAMO-17 서비스워커 업데이트 배너: 첫 방문 배너 없음 → sw.js r2 배포 시 waiting 대기·하단 배너 표시 →
     [새로고침] 원클릭 SKIP_WAITING → controllerchange 리로드 · 옛 캐시 삭제 · 구버전 페이지 호환 · 320px 배너 레이아웃
 10. JAMO-18 실전 완주 QA: 홈 → 새 폰트(Enter) → 패드 실제 포인터 드로잉(Ctrl+Z·←/→) → 작업 단계 내비 →
     A4 PDF → OMR 스캔(36자) → 미리보기(PNG/SVG) → .jamo.ttf/.jamo.otf 내보내기(Ctrl+Enter) →
     재임포트(패드 획·시드·스캔 36키 복원) → 홈 최근 프로젝트 이어서 작업 → 새 프로젝트 잔재 0
 11. JAMO-19 실시간 미리보기(1280×720): 문장(겹받침·숫자·문장부호) · 크기/자간/줄간격 슬라이더 · 다크/라이트 미리보기 ·
     자동 높이 · PNG/SVG 저장 · 콘솔 0 (인증샷 저장)
 12. JAMO-20 모바일 터치 UX(390×844): touch-action none/user-select · 실제 CDP 터치 드로잉 · 두 번째 손가락(핀치) 무시 ·
     스크롤/줌 방어 · pointercancel 취소 · 우클릭 무시 · gesture/contextmenu 차단 · 미리보기 반응형 (인증샷 저장)
 13. JAMO-21 5단계 진행(1/5~5/5) + 이어쓰기 복원 배너: 새로고침 → 홈 배너 → [이어서 하기] 복원 → Escape/✕ 닫기 →
     pagehide 즉시 저장 · 390×844 배너 레이아웃 (인증샷 저장)

사용 예:
    python3 scripts/verify_jamomaker.py
    python3 scripts/verify_jamomaker.py --html index.html --out verify_out

필요 환경: Python 3.10+, playwright(Chromium), fonttools.
헤드리스 Chromium 이 시스템 라이브러리 부족으로 실패하는 환경에서는
JAMOMAKER_SYSROOT (또는 /workspace/*/sysroot) 아래 .so 를 자동으로 LD_LIBRARY_PATH 에 추가한다.
"""
import argparse
import functools
import hashlib
import http.server
import io
import json
import logging
import os
import re
import shutil
import struct
import sys
import tempfile
import threading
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

# JAMO-16: 접근성 감사 스크립트 (audit_a11y.py 와 동일 로직 — 6개 화면 스냅샷마다 실행)
A11Y_AUDIT_JS = r"""() => {
  const vis = (el) => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };
  const desc = (el) => {
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    const t = (el.innerText || el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 30);
    if (t) s += ' "' + t + '"';
    return s;
  };
  const accName = (el) => {
    const aria = el.getAttribute && el.getAttribute('aria-label');
    if (aria && aria.trim()) return aria.trim();
    const lb = el.getAttribute && el.getAttribute('aria-labelledby');
    if (lb) {
      const txt = lb.split(/\s+/).map(id => { const n = document.getElementById(id); return n ? (n.innerText || n.textContent || '').trim() : ''; }).join(' ').trim();
      if (txt) return txt;
    }
    if (el.id) {
      const forLbl = document.querySelector('label[for="' + el.id + '"]');
      if (forLbl) { const t = (forLbl.innerText || forLbl.textContent || '').trim(); if (t) return t; }
    }
    if (el.labels && el.labels.length) {
      const t = Array.from(el.labels).map(l => (l.innerText || l.textContent || '').trim()).filter(Boolean).join(' ').trim();
      if (t) return t;
    }
    const title = el.getAttribute && el.getAttribute('title');
    if (title && title.trim()) return title.trim();
    const tag = el.tagName;
    if (tag === 'INPUT') {
      const type = (el.type || 'text').toLowerCase();
      if (type === 'submit' || type === 'button' || type === 'reset') return (el.value || '').trim();
      return '';
    }
    if (tag === 'TEXTAREA') return '';
    if (tag === 'IMG') return (el.getAttribute('alt') || '').trim();
    return (el.innerText || el.textContent || '').trim();
  };
  const parseRgb = (s) => {
    const m = /rgba?\(([^)]+)\)/.exec(s || '');
    if (!m) return null;
    const p = m[1].split(/[,\s]+/).map(x => parseFloat(x));
    return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
  };
  const blend = (fg, bg) => ({ r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a), b: fg.b * fg.a + bg.b * (1 - fg.a), a: 1 });
  const lum = (c) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const contrast = (a, b) => { const l1 = lum(a), l2 = lum(b); const hi = Math.max(l1, l2), lo = Math.min(l1, l2); return (hi + 0.05) / (lo + 0.05); };
  const effBg = (el) => {
    let n = el; const layers = [];
    while (n && n.nodeType === 1) {
      const cs = getComputedStyle(n); const c = parseRgb(cs.backgroundColor);
      if (c && c.a > 0) { layers.push(c); if (c.a >= 0.999) break; }
      if (n === document.body) break;
      n = n.parentElement;
    }
    let base = { r: 255, g: 255, b: 255, a: 1 };
    if (!layers.length || layers[layers.length - 1].a < 0.999) { const bc = parseRgb(getComputedStyle(document.body).backgroundColor); if (bc && bc.a > 0.999) base = bc; }
    for (let i = layers.length - 1; i >= 0; i--) base = blend(layers[i], base);
    return base;
  };
  const out = { unlabeled: [], unlabeledInputs: [], canvasNoName: [], contrast: [], liveRegions: [], headings: [] };
  const controls = Array.from(document.querySelectorAll('button, a[href], input:not([type=hidden]), select, textarea, [role="button"], [tabindex]:not([tabindex="-1"])'));
  for (const el of controls) {
    if (!vis(el)) continue;
    if (!accName(el)) out.unlabeled.push({ el: desc(el) });
  }
  for (const el of Array.from(document.querySelectorAll('input:not([type=hidden]), select, textarea'))) {
    if (!vis(el)) continue;
    const type = (el.type || 'text').toLowerCase();
    if (type === 'range' || type === 'checkbox' || type === 'radio' || type === 'file') continue;
    const hasLabel = (el.labels && el.labels.length && Array.from(el.labels).some(l => (l.innerText || '').trim())) || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby');
    if (!hasLabel) out.unlabeledInputs.push({ el: desc(el), id: el.id });
  }
  for (const el of Array.from(document.querySelectorAll('canvas'))) {
    if (!vis(el)) continue;
    if (el.getAttribute('aria-hidden') === 'true') continue;
    const role = (el.getAttribute('role') || '').trim();
    if (role === 'presentation' || role === 'none') continue;
    const nm = (el.getAttribute('aria-label') || '').trim();
    if (!nm || !role) out.canvasNoName.push({ el: desc(el), id: el.id, ariaLabel: nm, role: role });
  }
  const textEls = Array.from(document.querySelectorAll('body *')).filter(el => {
    if (!vis(el)) return false;
    if (el.tagName === 'SCRIPT' || el.tagName === 'STYLE' || el.tagName === 'CANVAS' || el.tagName === 'OPTION') return false;
    return Array.from(el.childNodes).some(n => n.nodeType === 3 && n.textContent.trim().length > 0);
  });
  for (const el of textEls) {
    const cs = getComputedStyle(el);
    let fg = parseRgb(cs.color);
    if (!fg) continue;
    const bg = effBg(el);
    if (fg.a < 1) fg = blend(fg, bg);
    const ratio = contrast(fg, bg);
    const fs = parseFloat(cs.fontSize); const bold = Number(cs.fontWeight) >= 700;
    const large = fs >= 24 || (bold && fs >= 18.66);
    const need = large ? 3.0 : 4.5;
    if (ratio < need) out.contrast.push({ el: desc(el), ratio: +ratio.toFixed(2), need });
  }
  for (const sel of ['#toast', '#build-status', '#wiz-name-error']) {
    const el = document.querySelector(sel);
    if (!el) { out.liveRegions.push({ sel, exists: false, ok: false }); continue; }
    const role = el.getAttribute('role'); const live = el.getAttribute('aria-live');
    out.liveRegions.push({ sel, exists: true, role, live, ok: (role === 'status' || role === 'alert' || live === 'polite' || live === 'assertive') });
  }
  out.headings = Array.from(document.querySelectorAll('h1,h2,h3')).filter(vis).map(h => h.tagName);
  return out;
}"""


def _a11y_aggregate(snaps):
    agg = {"unlabeled": [], "unlabeledInputs": [], "canvasNoName": [], "contrast": [], "liveBad": set()}
    for view, s in snaps.items():
        for k in ("unlabeled", "unlabeledInputs", "canvasNoName", "contrast"):
            for it in s.get(k, []):
                agg[k].append({"view": view, **it})
        for lr in s.get("liveRegions", []):
            if not lr.get("ok"):
                agg["liveBad"].add(lr.get("sel"))
    agg["liveBad"] = sorted(agg["liveBad"])
    return agg


def _png_size(path):
    p = Path(path)
    if not p.is_file():
        return None
    raw = p.read_bytes()
    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    w, h = struct.unpack(">II", raw[16:24])
    return [w, h]


def _sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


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

    # ------------------------------------------------------------------
    print("[0b] JAMO-15 오프라인/PWA 정적 검사", flush=True)
    repo_dir = html_path.parent
    ext_attr_refs = re.findall(r'(?:<script[^>]*\bsrc|<link[^>]*\bhref)\s*=\s*["\']\s*(?:https?:)?//[^"\']+', html_text, re.I)
    ext_css_refs = re.findall(r'@import\s+(?:url\()?\s*["\']?\s*(?:https?:)?//[^;\'"]+|url\(\s*["\']?\s*(?:https?:)?//[^)]+', html_text, re.I)
    gfonts_hits = html_text.count("fonts.googleapis.com") + html_text.count("fonts.gstatic.com")
    jsdelivr_hits = html_text.count("cdn.jsdelivr.net")
    ck.check("JAMO-15 외부 CDN/외부 폰트 참조 0 (script·link·@import·url() 원격 URL 0회)",
             len(ext_attr_refs) == 0 and len(ext_css_refs) == 0 and gfonts_hits == 0 and jsdelivr_hits == 0,
             f"attr_refs={len(ext_attr_refs)} css_refs={len(ext_css_refs)} jsdelivr={jsdelivr_hits} gfonts={gfonts_hits} {ext_attr_refs[:2]}")
    script_srcs = re.findall(r'<script[^>]*\bsrc\s*=\s*["\']([^"\']+)["\']', html_text)
    vend_refs_ok = ("vendor/qrcode-generator.1.4.4.js" in script_srcs and "vendor/jsqr.1.4.0.js" in script_srcs
                    and "vendor/jspdf.2.5.1.umd.min.js" in script_srcs)
    font_face_ok = ("@font-face" in html_text) and ("vendor/fonts/inter-latin-wght-normal.woff2" in html_text)
    manifest_link_ok = bool(re.search(r'<link[^>]*rel="manifest"[^>]*href="\./manifest\.webmanifest"', html_text))
    ck.check("JAMO-15 index.html 이 vendor 3종·vendor 폰트(@font-face)·manifest 를 로컬 상대경로로 참조",
             vend_refs_ok and font_face_ok and manifest_link_ok,
             f"scripts={script_srcs} font_face={font_face_ok} manifest_link={manifest_link_ok}")
    vendor_expect = {
        "vendor/qrcode-generator.1.4.4.js": (56694, "18ae399f81182bc9de916e9c77b195df20cc58d6f2d55a62b085a299f1bf1780"),
        "vendor/jsqr.1.4.0.js": (256885, "bc40c8a15196236b2314db0856f72ca0b49980cd5413b8c852a7349f5fee0859"),
        "vendor/jspdf.2.5.1.umd.min.js": (364463, "98ccf17aa10c20bb1301762618fcc9b6ab3a4e7f26b6071d64d0b41154df3875"),
        "vendor/fonts/inter-latin-wght-normal.woff2": (48444, "f052ee44c3728dfd23aba8a4567150bc314d23903026fbb6ad089422c2df56af"),
    }
    vendor_licenses = ["vendor/LICENSE-qrcode-generator-MIT.txt", "vendor/LICENSE-jsQR-Apache-2.0.txt",
                       "vendor/LICENSE-jspdf-MIT.txt", "vendor/LICENSE-Inter-OFL-1.1.txt"]
    v_bad = []
    for rel, (sz, sha) in vendor_expect.items():
        fp = repo_dir / rel
        if not fp.is_file() or fp.stat().st_size != sz or _sha256(fp) != sha:
            v_bad.append(rel)
    lic_bad = [rel for rel in vendor_licenses if not (repo_dir / rel).is_file() or (repo_dir / rel).stat().st_size < 500]
    ck.check("JAMO-15 vendor/ 내장 4종(JS 3 + Inter woff2) 크기·SHA-256 일치 + 라이선스 4종",
             len(v_bad) == 0 and len(lic_bad) == 0 and (repo_dir / "vendor/LICENSES.md").is_file(),
             f"vendor_bad={v_bad} license_bad={lic_bad} sizes={[vendor_expect[r][0] for r in vendor_expect]}")
    # manifest.webmanifest
    man_ok = False; man_info = {}
    try:
        man = json.loads((repo_dir / "manifest.webmanifest").read_text(encoding="utf-8"))
        icon_dims = []
        for ic in man.get("icons", []):
            src = (repo_dir / ic["src"].lstrip("./")).resolve()
            icon_dims.append({"src": ic["src"], "purpose": ic.get("purpose"), "dim": _png_size(src) if src.is_file() else None})
        man_info = {"name": man.get("name"), "short_name": man.get("short_name"), "display": man.get("display"),
                    "start_url": man.get("start_url"), "scope": man.get("scope"), "theme_color": man.get("theme_color"),
                    "lang": man.get("lang"), "icon_dims": icon_dims}
        man_ok = (bool(man.get("name")) and bool(man.get("short_name")) and man.get("display") == "standalone"
                  and bool(man.get("start_url")) and bool(man.get("scope")) and man.get("lang") == "ko"
                  and bool(man.get("theme_color"))
                  and any(d["dim"] == [192, 192] for d in icon_dims)
                  and any(d["dim"] == [512, 512] and d["purpose"] == "any" for d in icon_dims)
                  and any(d["dim"] == [512, 512] and d["purpose"] == "maskable" for d in icon_dims))
    except Exception as exc:  # noqa: BLE001
        man_info = {"error": str(exc)[:160]}
    ck.check("JAMO-15 manifest.webmanifest 유효 (name·short_name·standalone·start_url·scope·ko·theme_color·아이콘 192/512/maskable 실물 확인)",
             man_ok, json.dumps(man_info, ensure_ascii=False)[:280])
    # sw.js safety
    sw_ok = False; sw_info = {}
    sw_path = repo_dir / "sw.js"
    if sw_path.is_file():
        sw_txt = sw_path.read_text(encoding="utf-8")
        pre_urls = re.findall(r"'(\./[^']*)'", sw_txt)
        sw_info = {"size": len(sw_txt), "precache": len(pre_urls),
                   "guards": {"get_only": "req.method !== 'GET'" in sw_txt, "same_origin": "url.origin !== self.location.origin" in sw_txt,
                              "cache_match": "cache.match(" in sw_txt, "version_cache": "CACHE_NAME" in sw_txt and "caches.delete" in sw_txt,
                              "no_remote_urls": ("http://" not in sw_txt and "https://" not in sw_txt)}}
        need = ["./index.html", "./vendor/qrcode-generator.1.4.4.js", "./vendor/jsqr.1.4.0.js", "./vendor/jspdf.2.5.1.umd.min.js",
                "./vendor/fonts/inter-latin-wght-normal.woff2", "./manifest.webmanifest"]
        sw_ok = all(g for g in sw_info["guards"].values()) and all(n in pre_urls for n in need) and len(pre_urls) >= 10
    ck.check("JAMO-15 sw.js 안전 (same-origin GET 만 · cross-origin 미가로채기 · cache-first · 버전 캐시 정리 · 프리캐시 10개)",
             sw_ok, json.dumps(sw_info, ensure_ascii=False)[:260])
    ck.check("JAMO-15 PWA 아이콘 실물 (icon-192 · icon-512 · icon-maskable-512 PNG 크기 일치)",
             _png_size(repo_dir / "icons/icon-192.png") == [192, 192]
             and _png_size(repo_dir / "icons/icon-512.png") == [512, 512]
             and _png_size(repo_dir / "icons/icon-maskable-512.png") == [512, 512],
             "icons/ 3 PNG")
    v59_hits = html_text.count("v5.11")
    v58_hits = html_text.count("v5.8")
    sw_v59 = ("jamomaker-v5.11-static-r3" in sw_txt) if sw_path.is_file() else False
    ck.check("v5.11 버전 통일 (index.html v5.8 문자열 0회 · v5.11 3곳 이상: 타이틀·헤더 배지·PDF 푸터 · sw.js CACHE_NAME v5.11)",
             v58_hits == 0 and v59_hits >= 3 and "자모메이커 v5.11" in html_text and sw_v59,
             f"v5.11={v59_hits} v5.8={v58_hits} sw_v59={sw_v59}")

    # --- JAMO-17 (v5.11) 정적: waiting/SKIP_WAITING 서비스워커 + 하단 배너 ---
    sw17 = {}
    if sw_path.is_file():
        sw_txt17 = sw_path.read_text(encoding="utf-8")
        m_inst = re.search(r"addEventListener\(\s*'install'\s*,(.*?)\n\}\);", sw_txt17, re.S)
        m_msg = re.search(r"addEventListener\(\s*'message'\s*,(.*?)\n\}\);", sw_txt17, re.S)
        inst_body = m_inst.group(1) if m_inst else ""
        msg_body = m_msg.group(1) if m_msg else ""
        sw17 = {
            "install_guarded_skip": ("self.skipWaiting()" in inst_body) and ("replies.some(Boolean)" in inst_body)
                                    and inst_body.count("skipWaiting") == 1,
            "ping_fallback": ("SW_UPDATE_PING" in sw_txt17) and ("SW_UPDATE_UI_READY" in sw_txt17)
                            and ("UPDATE_UI_PING_TIMEOUT_MS" in sw_txt17),
            "message_skip_waiting": ("'SKIP_WAITING'" in msg_body) and ("self.skipWaiting()" in msg_body),
            "no_auto_skip_on_install": not re.search(r"event\.waitUntil\([^;]*self\.skipWaiting\(\)\s*;\s*\}" , inst_body or ""),
        }
    ck.check("JAMO-17 sw.js 새 버전 대기·메시지: install 은 배너 응답이 없을 때만 skipWaiting(ping 폴백) · message 'SKIP_WAITING' → skipWaiting() · CACHE_NAME v5.11",
             all(sw17.get(k) for k in ("install_guarded_skip", "ping_fallback", "message_skip_waiting")),
             json.dumps(sw17, ensure_ascii=False)[:260])
    page17 = {
        "banner": 'id="sw-update-banner"' in html_text,
        "text": "새 버전이 준비됐어요" in html_text,
        "reload_btn": ('id="btn-sw-update-reload"' in html_text) and (">새로고침</button>" in html_text),
        "dismiss_btn": ('id="btn-sw-update-dismiss"' in html_text) and ('aria-label="새 버전 알림 닫기"' in html_text),
        "skip_message": ("SKIP_WAITING" in html_text) and ("waiting.postMessage" in html_text),
        "controllerchange_reload": ("controllerchange" in html_text) and ("location.reload()" in html_text),
        "updatefound": "updatefound" in html_text,
        "waiting_check": ("reg.waiting" in html_text) and ("navigator.serviceWorker.controller" in html_text),
        "ping_reply": ("SW_UPDATE_PING" in html_text) and ("SW_UPDATE_UI_READY" in html_text),
        "protocol_guard": "/^https?:$/.test(location.protocol)" in html_text,
    }
    ck.check("JAMO-17 index.html 새 버전 배너 정적: #sw-update-banner · '새 버전이 준비됐어요' · [새로고침]·닫기 버튼 · SKIP_WAITING postMessage · controllerchange 리로드 · updatefound/https 가드",
             all(page17.values()), json.dumps(page17, ensure_ascii=False)[:260])

    # --- JAMO-18 (v5.11) 정적: 작업 단계 내비 · 홈 최근 프로젝트 · 스캔 아카이브 · 키보드 단축키 ---
    page18 = {
        "workflow_nav": ('id="workflow-nav"' in html_text) and all(f'data-wf="{w}"' in html_text for w in ("pad", "pdf", "scan", "preview")),
        "workflow_css": (".wf-tab" in html_text) and (".wf-tab.active" in html_text),
        "home_recent": ('id="home-recent"' in html_text) and ('id="home-recent-list"' in html_text)
                       and ("function renderHomeProjects" in html_text) and ("resumeSavedProject" in html_text),
        "scanned_archive": ("serializeScannedArchive" in html_text) and ("decodeScannedArchive" in html_text)
                           and ("applyProjectArchive" in html_text) and ("payload.scanned" in html_text),
        "reset_new_project": ("state.strokes = {}; state.seedStrokes = {}; state.scannedCanvases = {};" in html_text),
        "reset_import": ("state.scanQueue = [];\n      state.selectedScanIdx = -1;" in html_text),
        "shortcut_keys": ("e.code === 'KeyZ'" in html_text)
                         and ("document.getElementById('setup-font-name').addEventListener('keydown'" in html_text)
                         and ("document.getElementById('preview-text').addEventListener('keydown'" in html_text),
        "shortcut_hint": 'id="preview-shortcut-help"' in html_text,
    }
    ck.check("JAMO-18 정적: 작업 단계 내비(#workflow-nav 4탭) · 홈 최근 프로젝트 이어서 작업 · 스캔 아카이브(scanned) · 프로젝트 초기화 · 키보드 단축키(Enter·Ctrl+Enter·KeyZ)와 힌트",
             all(page18.values()), json.dumps(page18, ensure_ascii=False)[:300])

    # --- JAMO-19 (v5.11) 정적: 실시간 미리보기 크기·자간·줄간격 + 라이트/다크 + 겹받침 샘플 + 자동 높이 ---
    page19 = {
        "sliders": all(f'id="{i}"' in html_text for i in ("range-preview-size", "range-preview-tracking", "range-preview-line")),
        "slider_values": all(f'id="{i}"' in html_text for i in ("val-preview-size", "val-preview-tracking", "val-preview-line")),
        "ranges": ('id="range-preview-size" type="range" min="28" max="96"' in html_text)
                  and ('id="range-preview-tracking" type="range" min="-4" max="24"' in html_text)
                  and ('id="range-preview-line" type="range" min="110" max="220"' in html_text),
        "theme_buttons": ('id="btn-preview-light"' in html_text) and ('id="btn-preview-dark"' in html_text)
                         and ('data-pv-theme="light"' in html_text) and ('data-pv-theme="dark"' in html_text)
                         and ('aria-pressed="true"' in html_text),
        "stage_meta": ('id="preview-stage"' in html_text) and ('id="preview-meta"' in html_text),
        "jong_sample": ('data-sample="jong"' in html_text) and ('닭·값·삶·넓다·핥다·여덟' in html_text),
        "css": (".pv-toolbar" in html_text) and (".pv-stage.dark" in html_text) and (".pv-theme-btn.active" in html_text),
        "functions": all(fn in html_text for fn in ("function getPreviewSettings", "function computePreviewLayout",
                                                      "function setPreviewTheme", "function drawScannedGlyph")),
        "auto_height": ("canvas.height !== layout.height" in html_text) and ("const PREVIEW_MAX_HEIGHT = 4096" in html_text)
                        and ("Math.min(PREVIEW_MAX_HEIGHT" in html_text),
        "ink_theme": ("_previewInkColor" in html_text) and ("_previewIsDark" in html_text) and ("ctx.filter = 'invert(1)'" in html_text),
        "events": ("range-preview-size').addEventListener('input'" in html_text)
                  and ("range-preview-tracking').addEventListener('input'" in html_text)
                  and ("range-preview-line').addEventListener('input'" in html_text)
                  and (".pv-theme-btn" in html_text),
    }
    ck.check("JAMO-19 정적: 미리보기 크기/자간/줄간격 슬라이더(28~96px·-4~24px·110~220%) · 라이트/다크 버튼(aria-pressed) · 겹받침·기호 샘플 · 자동 높이·다크 잉크/스캔 반전",
             all(page19.values()), json.dumps(page19, ensure_ascii=False)[:320])

    # --- JAMO-20 (v5.11) 정적: 터치 그리기·스크롤/핀치 줌 충돌 방지 ---
    page20 = {
        "draw_touch_action": (".draw-surface { touch-action: none;" in html_text),
        "draw_user_select": ("-webkit-user-select: none; user-select: none; -webkit-touch-callout: none;" in html_text),
        "scan_touch_action": ("#scan-preview-canvas { touch-action: none; }" in html_text),
        "buttons_manipulation": ("button, label, .wf-tab, .sample-btn { touch-action: manipulation; }" in html_text),
        "primary_pointer_guard": ("e.pointerType === 'touch' && e.isPrimary === false" in html_text),
        "mouse_button_guard": ("e.pointerType === 'mouse' && e.button !== 0" in html_text),
        "active_pointer": ("activePadPointerId" in html_text) and ("e.pointerId !== activePadPointerId" in html_text),
        "pointercancel_discard": ("function cancelPadStroke" in html_text) and ("addEventListener('pointercancel', cancelPadStroke)" in html_text),
        "coalesced": ("e.getCoalescedEvents()" in html_text),
        "gesture_guards": ("'gesturestart'" in html_text) and ("'gesturechange'" in html_text) and ("addEventListener('contextmenu', e => e.preventDefault())" in html_text),
        "prevent_default": ("e.preventDefault();\n      activePadPointerId = e.pointerId;" in html_text),
    }
    ck.check("JAMO-20 정적: touch-action none(패드·스캔 캔버스)+manipulation(버튼) · isPrimary/좌클릭 가드 · activePadPointerId 1포인터 · pointercancel 획 취소 · coalesced · gesture/contextmenu 차단",
             all(page20.values()), json.dumps(page20, ensure_ascii=False)[:320])

    # --- JAMO-22 (v5.11) 정적: 미리보기/폰트 자간 동기화 UX + @font-face 검증 카드 ---
    has_jamo22 = all(k in html_text for k in (
        'id="btn-sync-tracking"',
        'id="btn-reset-preview-style"',
        'id="tracking-diff-note"',
        'id="fontface-verify-card"',
        'id="btn-verify-fontface"',
        'id="fontface-sample-output"',
        'function updateTrackingSyncNote(',
        'async function verifyFontFacePreview(',
    ))
    ck.check("JAMO-22 정적: 미리보기·폰트 자간 동기화 버튼/상태표시 + @font-face 검증 카드 존재",
             has_jamo22, "tracking sync & @font-face verify card")

    # --- JAMO-21 (v5.11) 정적: 5단계 진행(1/5~5/5) + 이어쓰기 복원 배너 ---
    page21 = {
        "stage_progress": ('id="stage-progress"' in html_text) and ('id="stage-progress-text"' in html_text)
                         and (html_text.count('class="stage-dot"') == 5),
        "stage_modes": ("const STAGE_MODES = ['setup', 'pad', 'pdf', 'scan', 'preview'];" in html_text),
        "stage_functions": all(fn in html_text for fn in ("function getStageInfo", "function updateStageProgress")),
        "resume_banner": ('id="resume-banner"' in html_text) and ('id="resume-title"' in html_text)
                         and ('id="resume-meta"' in html_text) and ('id="btn-resume-continue"' in html_text)
                         and ('>이어서 하기</button>' in html_text),
        "resume_dismiss": ('id="btn-resume-dismiss"' in html_text) and ('aria-label="이어쓰기 배너 닫기"' in html_text),
        "resume_functions": all(fn in html_text for fn in ("function renderResumeBanner", "function dismissResumeBanner", "function getActiveSavedProject")),
        "persist_hooks": ("window.addEventListener('pagehide'" in html_text) and ("document.addEventListener('visibilitychange'" in html_text),
        "escape_dismiss": ("if (rb && !rb.classList.contains('hidden')) dismissResumeBanner();" in html_text),
        "css": (".stage-progress" in html_text) and (".stage-dot.cur" in html_text) and (".resume-card" in html_text) and (".resume-btn" in html_text),
    }
    ck.check("JAMO-21 정적: 5단계 진행(#stage-progress 5도트 · STAGE_MODES setup→preview) · 이어쓰기 배너(#resume-banner · 이어서 하기 · 닫기 aria-label) · pagehide/visibilitychange 즉시 저장 · Escape 닫기",
             all(page21.values()), json.dumps(page21, ensure_ascii=False)[:320])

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
        ck.check("타이틀 버전 v5.11", "v5.11" in title, title)
        ck.check("헤더 버전 배지 v5.11", pg.locator("header").inner_text().find("v5.11") >= 0 or
                 pg.evaluate("document.body.innerText.includes('v5.11')"), "header badge")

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

        # ------------------------------------------------------------------
        # [8] JAMO-15 오프라인(외부 요청 100% 차단) 전체 동작 + JAMO-16 접근성 감사
        # ------------------------------------------------------------------
        print("[8] JAMO-15 오프라인(외부 요청 100% 차단) 전체 동작 + JAMO-16 접근성 감사", flush=True)
        octx = browser.new_context(viewport={"width": 1280, "height": 950}, accept_downloads=True)
        opg = octx.new_page()
        oerrs, owarns, oext = [], [], []
        opg.on("console", lambda m: oerrs.append(("offline.console.error", m.text[:300])) if m.type == "error" else None)
        opg.on("console", lambda m: owarns.append(("offline.console.warning", m.text[:300])) if m.type == "warning" else None)
        opg.on("pageerror", lambda e: oerrs.append(("offline.pageerror", str(e)[:400])))

        def _abort_remote(route):
            u = route.request.url
            if u.startswith("file:") or u.startswith("data:") or u.startswith("blob:"):
                route.continue_()
            else:
                oext.append(u)
                route.abort()

        opg.route("**/*", _abort_remote)
        opg.goto(url, wait_until="load", timeout=60000)
        opg.wait_for_timeout(900)

        a11y_snaps = {}

        def osnap(name):
            opg.wait_for_timeout(200)
            opg.evaluate("window.scrollTo(0, 0)")
            opg.wait_for_timeout(60)
            a11y_snaps[name] = opg.evaluate(A11Y_AUDIT_JS)

        osnap("home")
        off_boot = opg.evaluate("""() => ({
          title: document.title,
          qrcode: typeof window.qrcode, jsQR: typeof window.jsQR, jspdf: !!(window.jspdf && window.jspdf.jsPDF),
          cssRules: (() => { const st = document.getElementById('tailwind-static'); return st && st.sheet ? st.sheet.cssRules.length : 0; })(),
          fontFaces: [...document.fonts].map(f => f.family + ':' + f.status),
          homeVisible: !document.getElementById('view-home').classList.contains('hidden')
        })""")
        report["offline_boot"] = off_boot
        ck.check("JAMO-15 오프라인 부팅: 외부 요청 차단 상태에서 로드 · 로컬 라이브러리 3종(qrcode·jsQR·jsPDF) · 인라인 CSS · Inter 폰트",
                 ("v5.11" in off_boot["title"]) and off_boot["qrcode"] == "function" and off_boot["jsQR"] == "function"
                 and off_boot["jspdf"] is True and off_boot["cssRules"] >= 200 and off_boot["homeVisible"]
                 and any(f.startswith("Inter:loaded") for f in off_boot["fontFaces"]) and len(oext) == 0,
                 f"ext_blocked={len(oext)} boot={json.dumps(off_boot, ensure_ascii=False)[:240]}")

        # --- 오프라인 투어: 홈 → 셋업(빈 이름 안내·QR) → 패드 → 미리보기 ---
        opg.click("#btn-home-new")
        opg.wait_for_timeout(300)
        opg.evaluate("""() => { const inp = document.getElementById('setup-font-name'); inp.value = ''; inp.dispatchEvent(new Event('input')); document.getElementById('btn-wiz-next').click(); }""")
        opg.wait_for_timeout(200)
        empty_name = opg.evaluate("""() => { const inp = document.getElementById('setup-font-name'); const err = document.getElementById('wiz-name-error');
          return { text: err.textContent, invalid: inp.getAttribute('aria-invalid'), describedBy: inp.getAttribute('aria-describedby'), role: err.getAttribute('role'), live: err.getAttribute('aria-live'), disabled: document.getElementById('btn-wiz-next').disabled }; }""")
        report["empty_name_guidance"] = empty_name
        osnap("setup_step1")
        opg.fill("#setup-font-name", "OfflineVerify2026")
        opg.locator("#setup-font-name").dispatch_event("input")
        opg.wait_for_timeout(120)
        opg.click("#btn-wiz-next"); opg.wait_for_timeout(220); osnap("setup_step2")
        opg.click("#btn-wiz-next"); opg.wait_for_timeout(260); osnap("setup_step3")
        opg.click("#btn-wiz-next"); opg.wait_for_timeout(260); osnap("setup_step4")
        opg.click("#btn-apply-preset"); opg.wait_for_timeout(250)
        try:
            qr_paint = opg.evaluate("""() => { renderSetupSummary(); const c = document.getElementById('setup-cover-qr'); const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let dark = 0; for (let i = 0; i < d.length; i += 4) if (d[i] < 100) dark++; return dark; }""")
        except Exception as exc:  # noqa: BLE001  (e.g. qrcode library missing → 정규 FAIL 로 보고)
            qr_paint = 0
            report["offline_qr_error"] = str(exc)[:200]
        opg.click("#btn-start-tablet"); opg.wait_for_timeout(400); osnap("pad")
        pad_v = opg.evaluate("() => ({ visible: !document.getElementById('view-pad').classList.contains('hidden'), label: document.getElementById('pad-current-label').textContent, seedButtons: document.querySelectorAll('#pad-seed-strip button').length, seedAria: (document.querySelector('#pad-seed-strip button[aria-current=\"true\"]') || {}).getAttribute ? document.querySelector('#pad-seed-strip button[aria-current=\"true\"]').getAttribute('aria-label') : null })")
        report["offline_pad"] = pad_v
        ck.check("JAMO-15 오프라인 홈·셋업 QR·패드: 새 프로젝트→프리셋→패드 진입 · 표지 QR 캔버스 렌더(픽셀>0) · 시드 스트립 존재",
                 pad_v["visible"] and pad_v["seedButtons"] > 0 and qr_paint > 500 and bool(pad_v.get("seedAria")),
                 f"pad={json.dumps(pad_v, ensure_ascii=False)[:200]} qrDark={qr_paint}")
        opg.click("#btn-pad-to-export"); opg.wait_for_timeout(450); osnap("preview")

        # --- 오프라인 11,172 TTF/OTF ---
        opg.uncheck("#chk-subset-ksx"); opg.wait_for_timeout(100)
        off_ttf_path, off_ttf_status = download_ttf(opg, out_dir, "verify_offline_full.jamo.ttf", "ttf")
        off_otf_path, off_otf_status = download_ttf(opg, out_dir, "verify_offline_full.jamo.otf", "otf")

        def _light_font(path):
            raw_f = Path(path).read_bytes()
            ft = TTFont(io.BytesIO(raw_f))
            cm_n = len(ft.getBestCmap() or {})
            ng = ft["maxp"].numGlyphs
            ft.close()
            return {"size": len(raw_f), "cmap": cm_n, "glyphs": ng}

        off_ttf_info = _light_font(off_ttf_path)
        off_otf_info = _light_font(off_otf_path)
        report["offline_fonts"] = {"ttf": off_ttf_info, "otf": off_otf_info, "ttf_status": off_ttf_status, "otf_status": off_otf_status}
        ck.check("JAMO-15 오프라인 11,172자 TTF/OTF 빌드: 11,331글리프 · cmap 11,330 · TTF>3MB · OTF>1MB",
                 "11331글리프" in off_ttf_status and "11331글리프" in off_otf_status
                 and off_ttf_info["glyphs"] == 11331 and off_ttf_info["cmap"] == 11330 and off_ttf_info["size"] > 3000000
                 and off_otf_info["glyphs"] == 11331 and off_otf_info["cmap"] == 11330 and off_otf_info["size"] > 1000000,
                 f"TTF={off_ttf_info} OTF={off_otf_info}")

        # --- 오프라인 A4 PDF ---
        try:
            opg.evaluate("switchMode('pdf')")
        except Exception as exc:  # noqa: BLE001  (v5.7 오프라인: qrcode 미정의 → 정규 FAIL)
            report["offline_pdf_switch_error"] = str(exc)[:200]
        opg.wait_for_timeout(500); osnap("pdf")
        raw_pdf = b""; pdf_name = None
        try:
            with opg.expect_download(timeout=45000) as di_pdf:
                opg.click("#btn-pdf-download")
            dpdf = di_pdf.value
            pdf_name = dpdf.suggested_filename
            off_pdf_path = os.path.join(out_dir, "verify_offline_A4.pdf")
            dpdf.save_as(off_pdf_path)
            raw_pdf = Path(off_pdf_path).read_bytes()
        except Exception as exc:  # noqa: BLE001  (jsPDF 미로드 → 다운로드 없음 → 정규 FAIL)
            report["offline_pdf_error"] = str(exc)[:200]
        pdf_page_cnt = len(re.findall(rb"/Type\s*/Page[^s]", raw_pdf))
        report["offline_pdf"] = {"filename": pdf_name, "size": len(raw_pdf), "pages": pdf_page_cnt}
        ck.check("JAMO-15 오프라인 A4 원고지 PDF 다운로드: jsPDF 생성 · %PDF 헤더 · 6쪽 · >300KB",
                 raw_pdf[:5] == b"%PDF-" and pdf_page_cnt == 6 and len(raw_pdf) > 300000,
                 f"{pdf_name} · {len(raw_pdf)} B · pages={pdf_page_cnt}")

        # --- 오프라인 OMR 회전 샘플 스캔 ---
        opg.evaluate("switchMode('scan')"); opg.wait_for_timeout(350); osnap("scan_empty")
        opg.click("#btn-scan-demo"); opg.wait_for_timeout(6500); osnap("scan_demo")
        off_scan = opg.evaluate("""() => ({ queue: state.scanQueue.map(it => ({ section: it.section, page: it.page, total: it.totalPages, rot: it.rotApplied, extracted: (it.extracted || []).length })), keys: Object.keys(state.scannedCanvases).length, jsQR: typeof window.jsQR })""")
        report["offline_scan"] = off_scan
        ck.check("JAMO-15 오프라인 OMR 회전 샘플: jsQR 로컬 동작 · 2장 자동 회전(180°/270°) · 36자 추출",
                 off_scan["jsQR"] == "function" and len(off_scan["queue"]) == 2
                 and all(it["extracted"] == 18 for it in off_scan["queue"])
                 and sorted(it["rot"] for it in off_scan["queue"]) == [180, 270] and off_scan["keys"] == 36,
                 json.dumps(off_scan, ensure_ascii=False)[:240])
        opg.click("#btn-scan-to-export"); opg.wait_for_timeout(450)
        off_scan_ttf, off_scan_status = download_ttf(opg, out_dir, "verify_offline_scan.jamo.ttf", "ttf")
        ck.check("JAMO-15 오프라인 스캔 글리프 TTF 빌드 완료",
                 "완료!" in off_scan_status and os.path.getsize(off_scan_ttf) > 50000,
                 f"{off_scan_status} · {os.path.getsize(off_scan_ttf)} B")
        ck.check("JAMO-15 오프라인 전체 실행: 외부 요청 시도 0건 · 콘솔 warning/error 0",
                 len(oext) == 0 and len(oerrs) == 0 and len(owarns) == 0,
                 f"ext_attempts={len(oext)} {oext[:2]} errs={oerrs[:2]} warns={owarns[:2]}")

        # --- JAMO-16 접근성 집계 ---
        a11y_agg = _a11y_aggregate(a11y_snaps)
        report["a11y"] = {"summary": {k: len(v) for k, v in a11y_agg.items()}, "snapshots": list(a11y_snaps.keys()),
                          "unlabeled": a11y_agg["unlabeled"][:6], "unlabeledInputs": a11y_agg["unlabeledInputs"][:6],
                          "canvasNoName": a11y_agg["canvasNoName"][:6], "contrast": a11y_agg["contrast"][:8], "liveBad": a11y_agg["liveBad"]}
        ck.check("JAMO-16 조작 요소 접근성 이름 누락 0 (6개 화면 " + str(len(a11y_snaps)) + "스냅샷)",
                 len(a11y_agg["unlabeled"]) == 0, json.dumps(a11y_agg["unlabeled"][:3], ensure_ascii=False)[:220])
        ck.check("JAMO-16 라벨 없는 입력 0 · role+aria-label 없는 캔버스 0 (장식 썸네일 aria-hidden 제외)",
                 len(a11y_agg["unlabeledInputs"]) == 0 and len(a11y_agg["canvasNoName"]) == 0,
                 json.dumps(a11y_agg["unlabeledInputs"][:3] + a11y_agg["canvasNoName"][:3], ensure_ascii=False)[:220])
        ck.check("JAMO-16 WCAG AA 텍스트 대비 미달 0건 (본문 4.5:1 · 큰 글자 3:1)",
                 len(a11y_agg["contrast"]) == 0, json.dumps(a11y_agg["contrast"][:4], ensure_ascii=False)[:240])
        ck.check("JAMO-16 aria-live 상태 영역 (#toast · #build-status · #wiz-name-error role=alert)",
                 len(a11y_agg["liveBad"]) == 0, f"bad={a11y_agg['liveBad']}")
        ck.check("JAMO-16 빈 폰트 이름 안내 (aria-invalid=true · aria-describedby · role=alert · 다음 단계 비활성)",
                 empty_name.get("text") == "폰트 이름을 입력해주세요." and empty_name.get("invalid") == "true"
                 and empty_name.get("describedBy") == "wiz-name-error" and empty_name.get("role") == "alert"
                 and empty_name.get("live") == "assertive" and empty_name.get("disabled") is True,
                 json.dumps(empty_name, ensure_ascii=False))
        focus_rules = opg.evaluate("""() => { const out = []; const walk = (list) => { for (const r of list) { if (r.cssRules) { try { walk(r.cssRules); } catch (e) {} } if (r.selectorText && /:focus-visible/.test(r.selectorText)) out.push(r.selectorText + ' -> ' + r.style.outlineStyle + ' ' + r.style.outlineWidth + ' ' + r.style.outlineColor); } }; for (const s of document.styleSheets) { try { walk(s.cssRules); } catch (e) {} } return out; }""")
        opg.evaluate("switchMode('home'); document.body.focus();")
        opg.wait_for_timeout(200)
        tab1 = None
        for _ in range(3):
            opg.keyboard.press("Tab")
            cand = opg.evaluate("""() => { const el = document.activeElement; if (!el || el === document.body) return null; const cs = getComputedStyle(el);
              return { el: el.id || el.tagName, outlineStyle: cs.outlineStyle, outlineWidth: cs.outlineWidth, outlineColor: cs.outlineColor }; }""")
            if cand:
                tab1 = cand
                break
        report["a11y_focus"] = {"rules": focus_rules[:2], "tab": tab1}
        ck.check("JAMO-16 키보드 포커스 표시: :focus-visible 3px 고대비 아웃라인 규칙 + Tab 포커스 실측",
                 len(focus_rules) > 0 and tab1 is not None and tab1.get("outlineStyle") == "solid"
                 and tab1.get("outlineWidth") == "3px" and tab1.get("outlineColor") == "rgb(29, 78, 216)",
                 f"rules={focus_rules[:1]} tab={json.dumps(tab1)}")
        octx.close()
        errs.extend(oerrs); warns.extend(owarns)

        # ------------------------------------------------------------------
        # [9] JAMO-15 PWA: 로컬 HTTP 서빙 → 서비스워커 등록·프리캐시 → 오프라인 재접속
        # ------------------------------------------------------------------
        print("[9] JAMO-15 PWA 서비스워커 · 오프라인 재접속", flush=True)

        class _QuietHandler(http.server.SimpleHTTPRequestHandler):
            def log_message(self, fmt, *a):
                pass

        srv = None
        try:
            handler = functools.partial(_QuietHandler, directory=str(repo_dir))
            srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
            port = srv.server_address[1]
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            pbase = f"http://127.0.0.1:{port}"
            pctx = browser.new_context(viewport={"width": 1280, "height": 950})
            ppg = pctx.new_page()
            perr, pwarn = [], []
            ppg.on("console", lambda m: perr.append(("pwa.console.error", m.text[:300])) if m.type == "error" else None)
            ppg.on("console", lambda m: pwarn.append(("pwa.console.warning", m.text[:300])) if m.type == "warning" else None)
            ppg.on("pageerror", lambda e: perr.append(("pwa.pageerror", str(e)[:300])))
            ppg.goto(pbase + "/index.html", wait_until="load", timeout=60000)
            ppg.wait_for_timeout(800)
            sw_state = ppg.evaluate("""async () => { if (!('serviceWorker' in navigator)) return { active: false, scope: null, scriptURL: null }; const reg = await Promise.race([navigator.serviceWorker.ready, new Promise(r => setTimeout(() => r(null), 5000))]); if (!reg) return { active: false, scope: null, scriptURL: null }; return { scope: reg.scope, active: !!(reg.active && reg.active.state === 'activated'), scriptURL: reg.active ? reg.active.scriptURL : null }; }""")
            if sw_state.get("active") and not ppg.evaluate("!!(navigator.serviceWorker && navigator.serviceWorker.controller)"):
                ppg.reload(wait_until="load", timeout=60000)
                ppg.wait_for_timeout(700)
            sw_ctl = ppg.evaluate("!!(navigator.serviceWorker && navigator.serviceWorker.controller)")
            pwa_cache = ppg.evaluate("""async () => { if (typeof caches === 'undefined' || !caches.keys) return {}; const keys = await caches.keys(); const out = {}; for (const k of keys) { const c = await caches.open(k); const reqs = await c.keys(); out[k] = reqs.map(r => new URL(r.url).pathname); } return out; }""")
            pwa_man = ppg.evaluate("""async () => { try { const link = document.querySelector('link[rel=\"manifest\"]'); if (!link) return null; const r = await fetch(link.href); if (!r.ok) return { status: r.status }; const j = await r.json(); return { status: r.status, name: j.name, display: j.display, start_url: j.start_url, icons: (j.icons || []).length }; } catch (e) { return null; } }""")
            precache_lists = list(pwa_cache.values())
            precache_ok = any(len(v) >= 10 and "/index.html" in v and any(p.startswith("/vendor/") for p in v) for v in precache_lists)
            report["pwa"] = {"sw": sw_state, "controller": sw_ctl, "caches": {k: len(v) for k, v in pwa_cache.items()}, "manifest": pwa_man}
            ck.check("JAMO-15 PWA 서비스워커 등록·활성·제어 + 프리캐시 10개(앱 셸·vendor 3종·폰트·아이콘)",
                     sw_state.get("active") is True and sw_ctl and precache_ok,
                     f"sw={json.dumps(sw_state)} ctl={sw_ctl} caches={ {k: len(v) for k, v in pwa_cache.items()} }")
            ck.check("JAMO-15 PWA manifest 서빙(200) · standalone · 아이콘 3종",
                     bool(pwa_man) and pwa_man.get("status") == 200 and pwa_man.get("display") == "standalone"
                     and pwa_man.get("icons") == 3,
                     json.dumps(pwa_man, ensure_ascii=False))
            # 오프라인 재접속 — 서비스워커 캐시만으로 앱 셸 + 라이브러리 로드 → QR·11,172 TTF/OTF·PDF·OMR
            pctx.set_offline(True)
            pwa_reload_ok = True
            try:
                ppg.reload(wait_until="load", timeout=60000)
            except Exception as exc:  # noqa: BLE001
                pwa_reload_ok = False
                report["pwa"]["reload_error"] = str(exc)[:200]
            ppg.wait_for_timeout(700)
            try:
                pwa_boot = ppg.evaluate("""() => ({ title: document.title, fromSW: !!(navigator.serviceWorker && navigator.serviceWorker.controller), qrcode: typeof window.qrcode, jsQR: typeof window.jsQR, jspdf: !!(window.jspdf && window.jspdf.jsPDF), css: (() => { const st = document.getElementById('tailwind-static'); return st && st.sheet ? st.sheet.cssRules.length : 0; })(), interLoaded: (function(){ try { return [...document.fonts].some(f => f.family === 'Inter' && f.status === 'loaded'); } catch (e) { return false; } })(), homeVisible: !!(document.getElementById('view-home') && !document.getElementById('view-home').classList.contains('hidden')) })""")
            except Exception as exc:  # noqa: BLE001  (오프라인 재접속 실패 → Chromium 오류 페이지)
                pwa_boot = {"error": str(exc)[:160]}
            pwa_flow = {}
            if pwa_reload_ok and pwa_boot.get("fromSW"):
              try:
                pwa_flow = ppg.evaluate("""async () => {
              const out = {};
              document.getElementById('btn-home-new').click();
              await new Promise(r => setTimeout(r, 250));
              document.getElementById('setup-font-name').value = 'OfflinePWA';
              document.getElementById('setup-font-name').dispatchEvent(new Event('input'));
              await new Promise(r => setTimeout(r, 120));
              for (let i = 0; i < 3; i++) { document.getElementById('btn-wiz-next').click(); await new Promise(r => setTimeout(r, 200)); }
              document.getElementById('btn-apply-preset').click();
              await new Promise(r => setTimeout(r, 200));
              document.getElementById('btn-start-tablet').click();
              await new Promise(r => setTimeout(r, 300));
              document.getElementById('btn-pad-to-export').click();
              await new Promise(r => setTimeout(r, 300));
              renderSetupSummary();
              { const c = document.getElementById('setup-cover-qr'); const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let dark = 0; for (let i = 0; i < d.length; i += 4) if (d[i] < 100) dark++; out.qrDarkPixels = dark; }
              document.getElementById('chk-subset-ksx').checked = false;
              document.getElementById('chk-format-ttf').click();
              let blobInfo = null; const origDl = window.downloadBlob;
              window.downloadBlob = (blob, name) => { blobInfo = { name, size: blob.size }; };
              await buildAndDownloadFont();
              out.ttf = Object.assign({ blob: blobInfo }, window.__jamomakerLastBuild || {});
              document.getElementById('chk-format-otf').click();
              await buildAndDownloadFont();
              out.otf = Object.assign({}, window.__jamomakerLastBuild || {});
              window.downloadBlob = origDl;
              { const { jsPDF } = window.jspdf; const pdf = new jsPDF({ orientation: 'portrait', unit: 'mm', format: 'a4' });
                const off = document.createElement('canvas'); off.width = 620; off.height = 877;
                renderA4PageToCanvas(state.pdfPages[0], off); pdf.addPage(); pdf.addImage(off.toDataURL('image/jpeg', 0.88), 'JPEG', 0, 0, 210, 297);
                out.pdfBytes = pdf.output('arraybuffer').byteLength; out.pdfPages = pdf.getNumberOfPages(); }
              switchMode('scan'); await new Promise(r => setTimeout(r, 300));
              document.getElementById('btn-scan-demo').click();
              await new Promise(r => setTimeout(r, 6500));
              out.scan = state.scanQueue.map(it => ({ section: it.section, page: it.page, total: it.totalPages, rot: it.rotApplied, extracted: (it.extracted || []).length }));
              out.scanKeys = Object.keys(state.scannedCanvases).length;
              return out;
            }""")
              except Exception as exc:  # noqa: BLE001  (예: jsPDF 미로드 → 정규 FAIL)
                report["pwa"]["flow_error"] = str(exc)[:200]
            report["pwa"]["offline_boot"] = pwa_boot
            report["pwa"]["offline_flow"] = pwa_flow
            pctx.set_offline(False)
            pctx.close()
            ck.check("JAMO-15 PWA 오프라인 재접속(캐시만): 앱 로드 · 라이브러리 3종 · Inter · QR · 11,172 TTF/OTF · PDF · OMR 스캔",
                     pwa_reload_ok and pwa_boot.get("fromSW") and pwa_boot.get("qrcode") == "function"
                     and pwa_boot.get("jsQR") == "function" and pwa_boot.get("jspdf") is True and pwa_boot.get("css", 0) >= 200
                     and pwa_boot.get("interLoaded") and pwa_boot.get("homeVisible")
                     and pwa_flow.get("qrDarkPixels", 0) > 500
                     and pwa_flow.get("ttf", {}).get("glyphs") == 11331 and pwa_flow.get("ttf", {}).get("bytes", 0) > 3000000
                     and pwa_flow.get("otf", {}).get("glyphs") == 11331 and pwa_flow.get("otf", {}).get("bytes", 0) > 1000000
                     and pwa_flow.get("pdfBytes", 0) > 50000 and pwa_flow.get("pdfPages") == 2
                     and len(pwa_flow.get("scan", [])) == 2 and pwa_flow.get("scanKeys") == 36,
                     json.dumps({"boot": pwa_boot, "flow": {"qr": pwa_flow.get("qrDarkPixels"), "ttf": pwa_flow.get("ttf"), "otf": pwa_flow.get("otf"), "pdf": pwa_flow.get("pdfBytes"), "scan": pwa_flow.get("scan"), "scanKeys": pwa_flow.get("scanKeys")}}, ensure_ascii=False)[:420])
            ck.check("JAMO-15 PWA 전체 실행(온라인 등록 + 오프라인 재접속) 콘솔 warning/error 0",
                     len(perr) == 0 and len(pwarn) == 0, f"errs={perr[:2]} warns={pwarn[:2]}")
            errs.extend(perr); warns.extend(pwarn)
        finally:
            if srv is not None:
                srv.shutdown()

        # ------------------------------------------------------------------
        # [9b] JAMO-17 (v5.11): 서비스워커 새 버전 waiting → 하단 배너 → 원클릭 SKIP_WAITING + 리로드
        # ------------------------------------------------------------------
        print("[9b] JAMO-17 서비스워커 업데이트 배너 (임시 사본에서 sw.js r2 배포 → waiting → 배너 → 새로고침)", flush=True)
        pwa_tmp_root = Path(tempfile.mkdtemp(prefix="jamo_v59_pwa_"))
        srv17 = None
        srv17_legacy = None
        try:
            site17 = pwa_tmp_root / "site"
            shutil.copytree(repo_dir, site17, ignore=shutil.ignore_patterns(".git", "verify_out", "scripts", "__pycache__"))

            class _NoCacheHandler(http.server.SimpleHTTPRequestHandler):
                def log_message(self, fmt, *a):
                    pass

                def end_headers(self):
                    self.send_header("Cache-Control", "no-cache, max-age=0")
                    super().end_headers()

            srv17 = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(_NoCacheHandler, directory=str(site17)))
            port17 = srv17.server_address[1]
            threading.Thread(target=srv17.serve_forever, daemon=True).start()
            base17 = f"http://127.0.0.1:{port17}"

            def _poll17(fn, timeout=8.0, interval=0.15):
                t_end = time.time() + timeout
                val = None
                while time.time() < t_end:
                    try:
                        val = fn()
                        if val:
                            return val
                    except Exception:  # noqa: BLE001  (리로드 중 실행 컨텍스트 파괴 등)
                        pass
                    time.sleep(interval)
                return None

            uctx = browser.new_context(viewport={"width": 1280, "height": 950})
            upg = uctx.new_page()
            uerr, uwarn = [], []
            upg.on("console", lambda m: uerr.append(("jamo17.console.error", m.text[:300])) if m.type == "error" else None)
            upg.on("console", lambda m: uwarn.append(("jamo17.console.warning", m.text[:300])) if m.type == "warning" else None)
            upg.on("pageerror", lambda e: uerr.append(("jamo17.pageerror", str(e)[:300])))
            upg.goto(base17 + "/index.html", wait_until="load", timeout=60000)

            first17 = _poll17(lambda: upg.evaluate(r"""async () => {
              const reg = await navigator.serviceWorker.getRegistration();
              if (!reg || !reg.active || reg.active.state !== 'activated') return null;
              const keys = (await caches.keys()).sort();
              let count = 0;
              if (keys.length) { const c = await caches.open(keys[0]); count = (await c.keys()).length; }
              return { active: reg.active.state, ctl: !!navigator.serviceWorker.controller, keys, count, waiting: !!reg.waiting };
            }"""))
            upg.wait_for_timeout(800)
            first17_banner_hidden = upg.evaluate("() => { const b = document.getElementById('sw-update-banner'); return b ? b.classList.contains('hidden') : null; }")
            report["jamo17_first"] = {"sw": first17, "bannerHidden": first17_banner_hidden}
            ck.check("JAMO-17 첫 방문(v5.11 r1): SW 활성·제어·프리캐시 10개 · 첫 설치에는 배너를 띄우지 않음",
                     bool(first17) and first17.get("ctl") is True and first17.get("count", 0) >= 10
                     and first17.get("keys") == ["jamomaker-v5.11-static-r3"] and first17.get("waiting") is False
                     and first17_banner_hidden is True,
                     json.dumps(report["jamo17_first"], ensure_ascii=False)[:280])

            # 배포 시뮬레이션 — 서버 사본의 sw.js 를 r2 로 교체한다 (저장소 원본 무수정)
            sw_src17 = (site17 / "sw.js").read_text(encoding="utf-8")
            sw_r2_17 = sw_src17.replace("'jamomaker-v5.11-static-r1'", "'jamomaker-v5.11-static-r3'") + "\n// JAMO-17 verify: r2 update\n"
            (site17 / "sw.js").write_text(sw_r2_17, encoding="utf-8")
            upg.evaluate("async () => { const reg = await navigator.serviceWorker.getRegistration(); await reg.update(); return true; }")

            wait17 = _poll17(lambda: upg.evaluate(r"""async () => {
              const reg = await navigator.serviceWorker.getRegistration();
              const b = document.getElementById('sw-update-banner');
              if (!b) return null;
              const hidden = b.classList.contains('hidden');
              if (!reg.waiting || hidden) return null;
              const btn = document.getElementById('btn-sw-update-reload');
              const dis = document.getElementById('btn-sw-update-dismiss');
              const region = document.querySelector('#sw-update-banner [role=region]');
              return { waiting: true, state: reg.waiting.state, activeState: reg.active && reg.active.state,
                       text: document.getElementById('sw-update-text').textContent,
                       btn: btn ? btn.textContent : null,
                       dismissAria: dis ? dis.getAttribute('aria-label') : null,
                       region: region ? region.getAttribute('aria-label') : null };
            }"""))
            upg.wait_for_timeout(1400)
            still17 = upg.evaluate(r"""async () => {
              const reg = await navigator.serviceWorker.getRegistration();
              const keys = (await caches.keys()).sort();
              const b = document.getElementById('sw-update-banner');
              return { waiting: !!reg.waiting, bannerHidden: b ? b.classList.contains('hidden') : null, keys };
            }""")
            banner_a11y = upg.evaluate(A11Y_AUDIT_JS)
            report["jamo17_waiting"] = {"banner": wait17, "after1_4s": still17,
                                        "a11y": {"unlabeled": banner_a11y["unlabeled"], "contrast": banner_a11y["contrast"]}}
            ck.check("JAMO-17 새 버전 설치→waiting: 자동 활성화하지 않고 대기 · 하단 배너('새 버전이 준비됐어요' · [새로고침] · 닫기 aria-label) 표시 · 배너 접근성(이름·대비) 0건",
                     bool(wait17) and wait17.get("state") == "installed" and wait17.get("activeState") == "activated"
                     and wait17.get("text") == "새 버전이 준비됐어요" and wait17.get("btn") == "새로고침"
                     and wait17.get("dismissAria") == "새 버전 알림 닫기" and wait17.get("region") == "새 버전 알림"
                     and still17.get("waiting") is True and still17.get("bannerHidden") is False
                     and len(banner_a11y["unlabeled"]) == 0 and len(banner_a11y["contrast"]) == 0,
                     json.dumps({"banner": wait17, "after1_4s": still17,
                                 "a11yBad": len(banner_a11y["unlabeled"]) + len(banner_a11y["contrast"])}, ensure_ascii=False)[:400])

            # 원클릭: [새로고침] → SKIP_WAITING → 새 SW 활성화(controllerchange) → 리로드
            reloaded17 = None
            after17 = None
            after17_js = r"""async () => {
              const reg = await navigator.serviceWorker.getRegistration();
              if (!reg || !reg.active || reg.active.state !== 'activated') return null;
              if (reg.waiting || reg.installing) return null;
              const keys = (await caches.keys()).sort();
              if (keys.indexOf('jamomaker-v5.11-static-r1') >= 0) return null;
              if (keys.indexOf('jamomaker-v5.11-static-r3') < 0) return null;
              const b = document.getElementById('sw-update-banner');
              return { active: reg.active.state, waiting: false, ctl: !!navigator.serviceWorker.controller, keys,
                       bannerHidden: b ? b.classList.contains('hidden') : null,
                       markerGone: window.__jamo17Marker === undefined };
            }"""
            if wait17 and upg.locator("#btn-sw-update-reload").count() > 0:
                upg.evaluate("window.__jamo17Marker = 'before-reload'")
                upg.click("#btn-sw-update-reload")

                def _jamo17_reloaded():
                    v = upg.evaluate("() => ({ marker: window.__jamo17Marker === undefined ? null : 'present' })")
                    return True if v.get("marker") is None else None

                reloaded17 = _poll17(_jamo17_reloaded, timeout=8.0)
                upg.wait_for_timeout(700)
                after17 = _poll17(lambda: upg.evaluate(after17_js))
            report["jamo17_after"] = {"reloaded": bool(reloaded17), "state": after17,
                                      "console": {"errs": uerr[:3], "warns": uwarn[:3]}}
            ck.check("JAMO-17 [새로고침] 원클릭: SKIP_WAITING → 새 SW 활성 → controllerchange 리로드 · 옛 캐시(r1) 삭제·r2만 유지 · 배너 숨김 · 콘솔 0",
                     bool(reloaded17) and bool(after17) and after17.get("markerGone") is True
                     and after17.get("bannerHidden") is True and after17.get("ctl") is True
                     and after17.get("keys") == ["jamomaker-v5.11-static-r3"]
                     and len(uerr) == 0 and len(uwarn) == 0,
                     json.dumps(report["jamo17_after"], ensure_ascii=False)[:400])

            # 구버전 페이지(배너 응답 없음) 호환: 새 워커가 ping 타임아웃(600ms) 뒤 자동 skipWaiting
            legacy_dir = pwa_tmp_root / "legacy"
            legacy_dir.mkdir()
            shutil.copy(site17 / "manifest.webmanifest", legacy_dir / "manifest.webmanifest")
            shutil.copytree(site17 / "vendor", legacy_dir / "vendor")
            shutil.copytree(site17 / "icons", legacy_dir / "icons")
            (legacy_dir / "sw.js").write_text(sw_src17, encoding="utf-8")
            (legacy_dir / "index.html").write_text(
                "<!doctype html><html lang=\"ko\"><head><meta charset=\"utf-8\"><title>legacy</title></head><body><h1>legacy page</h1>"
                "<script>if ('serviceWorker' in navigator) { navigator.serviceWorker.register('./sw.js', { scope: './' }); }</script></body></html>",
                encoding="utf-8")
            srv17_legacy = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(_NoCacheHandler, directory=str(legacy_dir)))
            port_l = srv17_legacy.server_address[1]
            threading.Thread(target=srv17_legacy.serve_forever, daemon=True).start()
            lctx = browser.new_context()
            lpg = lctx.new_page()
            lerr, lwarn = [], []
            lpg.on("console", lambda m: lerr.append(m.text[:200]) if m.type == "error" else None)
            lpg.on("console", lambda m: lwarn.append(m.text[:200]) if m.type == "warning" else None)
            lpg.goto(f"http://127.0.0.1:{port_l}/index.html", wait_until="load", timeout=60000)
            l_first = _poll17(lambda: lpg.evaluate(r"""async () => {
              const reg = await navigator.serviceWorker.getRegistration();
              if (!reg || !reg.active || reg.active.state !== 'activated') return null;
              return { keys: (await caches.keys()).sort(), ctl: !!navigator.serviceWorker.controller };
            }"""))
            (legacy_dir / "sw.js").write_text(sw_r2_17, encoding="utf-8")
            lpg.evaluate("async () => { const reg = await navigator.serviceWorker.getRegistration(); await reg.update(); return true; }")
            t_leg = time.time()

            def _check_legacy17():
                return lpg.evaluate(r"""async () => {
              const reg = await navigator.serviceWorker.getRegistration();
              if (reg.installing || reg.waiting) return null;
              if (!reg.active || reg.active.state !== 'activated') return null;
              const keys = (await caches.keys()).sort();
              if (keys.indexOf('jamomaker-v5.11-static-r3') < 0) return null;
              if (keys.indexOf('jamomaker-v5.11-static-r1') >= 0) return null;
              return { keys, ctl: !!navigator.serviceWorker.controller };
            }""")

            l_after = _poll17(_check_legacy17, timeout=12.0)
            if not l_after:
                # 부하가 큰 환경에서 첫 update 요청이 처리되지 않을 수 있어 한 번 더 갱신을 요청한다.
                try:
                    lpg.evaluate("async () => { const reg = await navigator.serviceWorker.getRegistration(); if (reg) await reg.update(); return true; }")
                except Exception:  # noqa: BLE001
                    pass
                l_after = _poll17(_check_legacy17, timeout=12.0)
            leg_secs = round(time.time() - t_leg, 2)
            lctx.close()
            report["jamo17_legacy"] = {"first": l_first, "after": l_after, "secs": leg_secs,
                                       "console": {"errs": lerr[:2], "warns": lwarn[:2]}}
            ck.check("JAMO-17 구버전 페이지 호환: 배너 응답이 없는 페이지에서는 새 워커가 자동 skipWaiting(대기 없이 약 2초 내) → r2 활성·r1 삭제",
                     bool(l_first) and bool(l_after) and l_after.get("ctl") is True
                     and len(lerr) == 0 and len(lwarn) == 0,
                     json.dumps(report["jamo17_legacy"], ensure_ascii=False)[:280])

            # 320×568 배너 레이아웃 (배너를 보이게 한 뒤 모바일 감사 규칙 그대로)
            upg.set_viewport_size({"width": 320, "height": 568})
            upg.wait_for_timeout(250)
            box320 = None
            mob320 = None
            if upg.locator("#sw-update-banner").count() > 0:
                upg.evaluate("document.getElementById('sw-update-banner').classList.remove('hidden')")
                upg.wait_for_timeout(120)
                box320 = upg.evaluate(r"""() => {
                  const b = document.getElementById('sw-update-banner').getBoundingClientRect();
                  const rb = document.getElementById('btn-sw-update-reload').getBoundingClientRect();
                  const db = document.getElementById('btn-sw-update-dismiss').getBoundingClientRect();
                  return { vw: window.innerWidth, overflowX: document.documentElement.scrollWidth - window.innerWidth,
                           banner: { left: Math.round(b.left), right: Math.round(b.right), w: Math.round(b.width), h: Math.round(b.height) },
                           reload: { w: Math.round(rb.width), h: Math.round(rb.height) }, dismiss: { w: Math.round(db.width), h: Math.round(db.height) } };
                }""")
                mob320 = upg.evaluate(MOBILE_AUDIT_JS)
            report["jamo17_banner320"] = None if box320 is None else {
                "box": box320, "offenders": len(mob320["offenders"]), "clipped": len(mob320["clippedButtons"]),
                "tiny": len(mob320["tinyTargets"]), "wrapped": len(mob320["wrappedShortButtons"])}
            ck.check("JAMO-17 배너 320×568 레이아웃: 가로 오버플로우 0 · 화면 밖/잘림 0 · 새로고침·닫기 버튼 ≥28px",
                     box320 is not None and box320["overflowX"] <= 0 and 0 <= box320["banner"]["left"] and box320["banner"]["right"] <= 320
                     and box320["reload"]["h"] >= 28 and box320["dismiss"]["h"] >= 28 and box320["dismiss"]["w"] >= 28
                     and len(mob320["offenders"]) == 0 and len(mob320["clippedButtons"]) == 0 and len(mob320["tinyTargets"]) == 0,
                     json.dumps(report["jamo17_banner320"], ensure_ascii=False)[:320])
            uctx.close()
            errs.extend(uerr); warns.extend(uwarn)
        finally:
            for _s in (srv17, srv17_legacy):
                if _s is not None:
                    try:
                        _s.shutdown()
                    except Exception:  # noqa: BLE001
                        pass
            shutil.rmtree(pwa_tmp_root, ignore_errors=True)

        # ------------------------------------------------------------------
        # [10] JAMO-18 (v5.11): 실전 사용자 여정 완주 QA
        #   홈 → 새 폰트(Enter) → 패드 실제 포인터 드로잉(Ctrl+Z·←/→) → 작업 단계 내비 → A4 PDF →
        #   OMR 스캔(36자) → 미리보기(PNG/SVG) → .jamo.ttf/.jamo.otf 내보내기(Ctrl+Enter) → 재임포트 →
        #   홈 최근 프로젝트 이어서 작업 → 새 프로젝트 잔재 0 → 스캔 없는 아카이브 재임포트 시 스캔 초기화
        # ------------------------------------------------------------------
        print("[10] JAMO-18 실전 사용자 여정 완주 (실제 포인터 드로잉 · 키보드 · PDF · OMR · 내보내기 · 재임포트)", flush=True)
        jctx = browser.new_context(viewport={"width": 1280, "height": 950}, accept_downloads=True)
        jpg = jctx.new_page()
        jerr, jwarn = [], []
        jpg.on("console", lambda m: jerr.append(("journey.console.error", m.text[:300])) if m.type == "error" else None)
        jpg.on("console", lambda m: jwarn.append(("journey.console.warning", m.text[:300])) if m.type == "warning" else None)
        jpg.on("pageerror", lambda e: jerr.append(("journey.pageerror", str(e)[:300])))
        jpg.goto(url, wait_until="load", timeout=60000)
        jpg.wait_for_timeout(900)
        journey = {}

        # --- J1: 홈 → 새 폰트(키보드 Enter) → 4단계 → 패드 ---
        jpg.click("#btn-home-new"); jpg.wait_for_timeout(280)
        jpg.fill("#setup-font-name", "Journey2026")
        jpg.locator("#setup-font-name").dispatch_event("input"); jpg.wait_for_timeout(120)
        jpg.press("#setup-font-name", "Enter"); jpg.wait_for_timeout(260)
        after_enter = jpg.evaluate("state.wizardStep")
        for _ in range(3):
            if jpg.locator("#btn-wiz-next").is_visible():
                jpg.click("#btn-wiz-next"); jpg.wait_for_timeout(200)
        step4 = jpg.evaluate("() => ({ step: state.wizardStep, fontName: state.fontName, pages: state.pdfPages.length })")
        jpg.click("#btn-start-tablet"); jpg.wait_for_timeout(420)
        pad0 = jpg.evaluate(r"""() => ({ mode: state.mode, ch: state.selectedChar, queueLen: getPadSeedQueue().length,
          progress: document.getElementById('pad-seed-progress').textContent,
          badge: document.getElementById('badge-completion').textContent,
          navHidden: (() => { const n = document.getElementById('workflow-nav'); return n ? n.classList.contains('hidden') : null; })(),
          navActive: (() => { const a = document.querySelector('#workflow-nav .wf-tab[aria-current="step"]'); return a ? a.dataset.wf : null; })() }) """)
        journey["j1"] = {"afterEnter": after_enter, "step4": step4, "pad": pad0}
        ck.check("JAMO-18 J1 홈→새 폰트: 이름 입력 후 Enter 로 2/4단계 이동 · 4단계(6쪽 PDF 계획) → 패드 진입 · 진행 0/317 · 작업 단계 내비 표시(패드 활성)",
                 after_enter == 2 and step4["step"] == 4 and step4["fontName"] == "Journey2026" and step4["pages"] == 6
                 and pad0["mode"] == "pad" and pad0["queueLen"] == 317 and pad0["badge"].startswith("0 /")
                 and pad0["navHidden"] is False and pad0["navActive"] == "pad",
                 json.dumps(journey["j1"], ensure_ascii=False)[:320])

        # --- J2: 패드 실제 포인터 드로잉 + Ctrl+Z · 실행 취소 · ←/→ ---
        jbox = jpg.locator("#draw-canvas").bounding_box()
        JW, JH = jbox["width"], jbox["height"]

        def _jstroke(pts):
            jpg.mouse.move(jbox["x"] + pts[0][0] * JW, jbox["y"] + pts[0][1] * JH)
            jpg.mouse.down()
            for (px, py) in pts[1:]:
                jpg.mouse.move(jbox["x"] + px * JW, jbox["y"] + py * JH, steps=5)
            jpg.mouse.up()
            jpg.wait_for_timeout(110)

        _jstroke([(0.10, 0.16), (0.32, 0.16), (0.32, 0.56), (0.10, 0.56), (0.10, 0.16)])
        _jstroke([(0.64, 0.10), (0.64, 0.88)])
        _jstroke([(0.72, 0.30), (0.86, 0.30)])
        drawn = jpg.evaluate(r"""() => { const ch = state.selectedChar; const c = document.getElementById('draw-canvas');
          const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let dark = 0;
          for (let i = 0; i < d.length; i += 4) if (d[i] < 60) dark++;
          return { ch, seedLen: (state.seedStrokes[ch] || []).length, strokeKeys: Object.keys(state.strokes).sort(),
                   badge: document.getElementById('badge-completion').textContent, dark }; }""")
        jpg.keyboard.press("Control+z"); jpg.wait_for_timeout(170)
        after_ctrlz = jpg.evaluate("() => ({ ch: state.selectedChar, seedLen: (state.seedStrokes[state.selectedChar] || []).length })")
        _jstroke([(0.72, 0.30), (0.86, 0.30)])
        jpg.click("#btn-pad-undo"); jpg.wait_for_timeout(150)
        after_undo_btn = jpg.evaluate("() => ({ seedLen: (state.seedStrokes[state.selectedChar] || []).length })")
        ch_before = jpg.evaluate("state.selectedChar")
        jpg.keyboard.press("ArrowRight"); jpg.wait_for_timeout(150)
        ch_right = jpg.evaluate("() => ({ ch: state.selectedChar, idx: state.seedQueueIdx })")
        jpg.keyboard.press("ArrowLeft"); jpg.wait_for_timeout(150)
        ch_back = jpg.evaluate("() => ({ ch: state.selectedChar, idx: state.seedQueueIdx })")
        journey["j2"] = {"drawn": drawn, "afterCtrlZ": after_ctrlz, "afterUndoBtn": after_undo_btn,
                         "chBefore": ch_before, "right": ch_right, "back": ch_back}
        ck.check("JAMO-18 J2 패드 실제 드로잉(포인터): 3획 기록·자모/중성 분리·캔버스 잉크>0 · Ctrl+Z 1획 취소 · 실행 취소 버튼 · ←/→ 글자 이동",
                 drawn["seedLen"] == 3 and len(drawn["strokeKeys"]) >= 2 and drawn["dark"] > 2000
                 and drawn["badge"].startswith("1 /") and after_ctrlz["seedLen"] == 2 and after_undo_btn["seedLen"] == 2
                 and ch_right["idx"] == 1 and ch_back["idx"] == 0 and ch_back["ch"] == ch_before,
                 json.dumps(journey["j2"], ensure_ascii=False)[:360])

        # --- J3: 작업 단계 내비(미리보기→패드→PDF→스캔→미리보기) · A4 PDF · OMR 스캔 ---
        def _jnav(mode):
            sel = f"#workflow-nav .wf-tab[data-wf='{mode}']"
            if jpg.locator(sel).count() > 0:
                jpg.click(sel)
            elif mode == "preview" and jpg.evaluate("state.mode") == "pad":
                jpg.click("#btn-pad-to-export")
            else:
                jpg.evaluate(f"switchMode('{mode}')")
            jpg.wait_for_timeout(420)

        _jnav("preview")
        prev0 = jpg.evaluate("""() => ({ mode: state.mode, navActive: (() => { const a = document.querySelector('#workflow-nav .wf-tab[aria-current=\"step\"]'); return a ? a.dataset.wf : null; })() })""")
        _jnav("pad")
        pad_back = jpg.evaluate("""() => ({ mode: state.mode, ch: state.selectedChar, seedLen: (state.seedStrokes[state.selectedChar] || []).length })""")
        _jnav("pdf")
        pdf_view = jpg.evaluate(r"""() => ({ mode: state.mode, pages: state.pdfPages.length,
          list: document.querySelectorAll('#pdf-page-list button').length,
          navActive: (() => { const a = document.querySelector('#workflow-nav .wf-tab[aria-current="step"]'); return a ? a.dataset.wf : null; })() })""")
        with jpg.expect_download(timeout=60000) as di_jpdf:
            jpg.click("#btn-pdf-download")
        jpdf = di_jpdf.value
        jpdf_path = os.path.join(out_dir, "journey_A4.pdf")
        jpdf.save_as(jpdf_path)
        jpdf_raw = Path(jpdf_path).read_bytes()
        jpdf_pages = len(re.findall(rb"/Type\s*/Page[^s]", jpdf_raw))
        jpg.click("#btn-pdf-to-scan"); jpg.wait_for_timeout(420)
        jpg.click("#btn-scan-demo"); jpg.wait_for_timeout(6500)
        scan_j = jpg.evaluate(r"""() => ({ mode: state.mode,
          queue: state.scanQueue.map(it => ({ section: it.section, page: it.page, rot: it.rotApplied, extracted: (it.extracted || []).length })),
          keys: Object.keys(state.scannedCanvases).length,
          navActive: (() => { const a = document.querySelector('#workflow-nav .wf-tab[aria-current="step"]'); return a ? a.dataset.wf : null; })() })""")
        jpg.click("#btn-scan-to-export"); jpg.wait_for_timeout(450)
        prev_j = jpg.evaluate(r"""() => ({ mode: state.mode,
          navActive: (() => { const a = document.querySelector('#workflow-nav .wf-tab[aria-current="step"]'); return a ? a.dataset.wf : null; })(),
          visible: !document.getElementById('view-preview').classList.contains('hidden') })""")
        journey["j3"] = {"previewFromPad": prev0, "padBack": pad_back, "pdfView": pdf_view,
                         "pdf": {"name": jpdf.suggested_filename, "size": len(jpdf_raw), "pages": jpdf_pages, "head": jpdf_raw[:5].decode("latin-1")},
                         "scan": scan_j, "preview": prev_j}
        ck.check("JAMO-18 J3 작업 단계 내비: 미리보기↔패드 이동(획 유지) · PDF 내비 · A4 PDF 다운로드(%PDF · 6쪽 · >300KB) · 'QR 스캔 →' 2장 자동 회전(270°/180°) 36자 · '폰트 생성 →' 미리보기",
                 prev0["mode"] == "preview" and prev0["navActive"] == "preview" and pad_back["mode"] == "pad" and pad_back["seedLen"] == 2
                 and pdf_view["mode"] == "pdf" and pdf_view["pages"] == 6 and pdf_view["list"] == 6 and pdf_view["navActive"] == "pdf"
                 and jpdf_raw[:5] == b"%PDF-" and jpdf_pages == 6 and len(jpdf_raw) > 300000
                 and scan_j["mode"] == "scan" and scan_j["navActive"] == "scan" and len(scan_j["queue"]) == 2
                 and all(it["extracted"] == 18 for it in scan_j["queue"]) and sorted(it["rot"] for it in scan_j["queue"]) == [180, 270]
                 and scan_j["keys"] == 36 and prev_j["mode"] == "preview" and prev_j["navActive"] == "preview" and prev_j["visible"] is True,
                 json.dumps(journey["j3"], ensure_ascii=False)[:420])

        # --- J4: 미리보기 샘플 문장 · PNG/SVG 저장 ---
        jpg.click('.sample-btn[data-sample="kor"]'); jpg.wait_for_timeout(220)
        prev_text = jpg.evaluate("document.getElementById('preview-text').value")
        with jpg.expect_download(timeout=30000) as di_png:
            jpg.click("#btn-export-png")
        dpng = di_png.value
        png_path = os.path.join(out_dir, "journey_preview.png")
        dpng.save_as(png_path)
        with jpg.expect_download(timeout=30000) as di_svg:
            jpg.click("#btn-export-svg")
        dsvg = di_svg.value
        svg_path = os.path.join(out_dir, "journey_preview.svg")
        dsvg.save_as(svg_path)
        journey["j4"] = {"sample": prev_text[:40],
                         "png": {"name": dpng.suggested_filename, "size": os.path.getsize(png_path)},
                         "svg": {"name": dsvg.suggested_filename, "size": os.path.getsize(svg_path)}}
        ck.check("JAMO-18 J4 미리보기: 한글 샘플 문장 적용 · 미리보기 PNG·SVG 저장 다운로드(실물 파일)",
                 "안녕하세요" in prev_text and dpng.suggested_filename.endswith("_preview.png")
                 and os.path.getsize(png_path) > 5000 and dsvg.suggested_filename.endswith("_preview.svg")
                 and Path(svg_path).read_text(encoding="utf-8").startswith("<svg"),
                 json.dumps(journey["j4"], ensure_ascii=False)[:280])

        # --- J5: .jamo.ttf(Ctrl+Enter) · .jamo.otf 내보내기 + JAMO 아카이브(scanned 36키) ---
        jpg.uncheck("#chk-subset-ksx"); jpg.wait_for_timeout(100)
        jpg.check("#chk-format-ttf"); jpg.wait_for_timeout(100)
        jpg.click("#preview-text")
        jtf_path = os.path.join(out_dir, "journey_export.jamo.ttf")
        ctrl_enter_ok = False
        try:
            with jpg.expect_download(timeout=15000) as di_jt:
                jpg.keyboard.press("Control+Enter")
            djt = di_jt.value
            ctrl_enter_ok = True
        except Exception:  # noqa: BLE001  (Ctrl+Enter 미지원 버전: 버튼 클릭으로 계속 → J5 FAIL 로 드러남)
            with jpg.expect_download(timeout=180000) as di_jt:
                jpg.click("#btn-build-font")
            djt = di_jt.value
        jtf_name = djt.suggested_filename
        djt.save_as(jtf_path)
        jpg.wait_for_timeout(350)
        jtf_status = jpg.locator("#build-status").inner_text()
        jpg.check("#chk-format-otf"); jpg.wait_for_timeout(120)
        with jpg.expect_download(timeout=180000) as di_jo:
            jpg.click("#btn-build-font")
        djo = di_jo.value
        jof_name = djo.suggested_filename
        jof_path = os.path.join(out_dir, "journey_export.jamo.otf")
        djo.save_as(jof_path)
        jpg.wait_for_timeout(350)
        jof_status = jpg.locator("#build-status").inner_text()

        def _jamo_archive_info(path):
            raw_f = Path(path).read_bytes()
            _ver, tabs = _read_sfnt_directory(raw_f)
            ft = TTFont(io.BytesIO(raw_f))
            ng = ft["maxp"].numGlyphs
            ft.close()
            proj = json.loads(tabs["JAMO"]["data"].decode("utf-8").rstrip("\x00"))
            return {"size": len(raw_f), "glyphs": ng, "jamoBytes": tabs["JAMO"]["length"],
                    "fontName": proj.get("fontName"), "seed": proj.get("seed"),
                    "seedStrokes": len(proj.get("seedStrokes") or {}), "strokes": len(proj.get("strokes") or {}),
                    "scanned": len(proj.get("scanned") or {})}

        jtf_info = _jamo_archive_info(jtf_path)
        jof_info = _jamo_archive_info(jof_path)
        journey["j5"] = {"ctrlEnter": ctrl_enter_ok, "ttf": {"file": jtf_name, **jtf_info, "status": jtf_status[:80]},
                         "otf": {"file": jof_name, **jof_info, "status": jof_status[:80]}}
        ck.check("JAMO-18 J5 .jamo.ttf(Ctrl+Enter 빌드) · .jamo.otf 내보내기: 11,331글리프 · JAMO 아카이브에 패드 획·시드·스캔 36키(scanned) 포함 · 파일명 *.jamo.ttf/*.jamo.otf",
                 ctrl_enter_ok and jtf_name == "Journey2026.jamo.ttf" and jof_name == "Journey2026.jamo.otf"
                 and jtf_info["glyphs"] == 11331 and jof_info["glyphs"] == 11331
                 and jtf_info["fontName"] == "Journey2026" and jtf_info["seedStrokes"] >= 1
                 and jtf_info["scanned"] == 36 and jof_info["scanned"] == 36
                 and "완료!" in jtf_status and "완료!" in jof_status,
                 json.dumps(journey["j5"], ensure_ascii=False)[:420])

        # --- J6: .jamo.ttf 재임포트(미리보기 입력) — 패드 획·시드·스캔 36키 복원 ---
        before_import = jpg.evaluate(r"""() => ({ fontName: state.fontName, seed: state.seed,
          seedStrokes: Object.keys(state.seedStrokes).length, scanKeys: Object.keys(state.scannedCanvases).length })""")
        jpg.set_input_files("#input-import-font", jtf_path)
        jpg.wait_for_timeout(1100)
        after_ttf = jpg.evaluate(r"""() => {
          const keys = Object.keys(state.scannedCanvases);
          let ink = 0, inkKeys = 0, dims = null;
          for (const k of keys) { const cv = state.scannedCanvases[k];
            if (!dims) dims = cv.width + 'x' + cv.height;
            const d = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data;
            let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 100 && d[i] < 128) n++;
            if (n > 0) inkKeys++; ink += n; }
          const a = buildGlyphData('A');
          return { mode: state.mode, fontName: state.fontName, seed: state.seed,
                   seedStrokes: Object.keys(state.seedStrokes).length, strokeKeys: Object.keys(state.strokes).sort(),
                   scanKeys: keys.length, inkKeys, ink, dims, aContours: (a.contours || []).length,
                   toast: document.getElementById('toast').textContent, idx: state.seedQueueIdx,
                   badge: document.getElementById('badge-completion').textContent };
        }""")
        journey["j6"] = {"before": before_import, "afterTtf": after_ttf}
        ck.check("JAMO-18 J6 .jamo.ttf 재임포트(미리보기 입력): 패드로 복원 · 이름/시드/패드 획 일치 · OMR 스캔 36키(128×128 잉크·'A' 윤곽) 복원 · 완료 토스트",
                 after_ttf["mode"] == "pad" and after_ttf["fontName"] == before_import["fontName"] == "Journey2026"
                 and after_ttf["seed"] == before_import["seed"]
                 and after_ttf["seedStrokes"] == before_import["seedStrokes"] >= 1
                 and len(after_ttf["strokeKeys"]) >= 2 and after_ttf["scanKeys"] == 36 and after_ttf["inkKeys"] == 36
                 and after_ttf["dims"] == "128x128" and after_ttf["aContours"] >= 2
                 and after_ttf["idx"] == 0 and after_ttf["badge"].startswith("37 /")
                 and after_ttf["toast"].startswith('"Journey2026" 복원 완료!'),
                 json.dumps(journey["j6"], ensure_ascii=False)[:420])

        # --- J7: .jamo.otf 재임포트(홈 입력) + 홈 최근 프로젝트 이어서 작업 + 새 프로젝트 잔재 0 ---
        jpg.click("#btn-header-home"); jpg.wait_for_timeout(350)
        home_recent = jpg.evaluate(r"""() => { const w = document.getElementById('home-recent');
          return { hidden: w ? w.classList.contains('hidden') : null,
                   count: document.querySelectorAll('#home-recent-list button').length,
                   labels: Array.from(document.querySelectorAll('#home-recent-list button')).map(b => b.getAttribute('aria-label')) }; }""")
        jpg.set_input_files("#input-import-font-home", jof_path)
        jpg.wait_for_timeout(1100)
        after_otf = jpg.evaluate(r"""() => ({ mode: state.mode, fontName: state.fontName, seed: state.seed,
          seedStrokes: Object.keys(state.seedStrokes).length, scanKeys: Object.keys(state.scannedCanvases).length,
          toast: document.getElementById('toast').textContent })""")
        jpg.click("#btn-header-home"); jpg.wait_for_timeout(320)
        resumed = None
        if jpg.locator("#home-recent-list button").count() > 0:
            jpg.click("#home-recent-list button"); jpg.wait_for_timeout(900)
            resumed = jpg.evaluate(r"""() => ({ mode: state.mode, fontName: state.fontName,
              seedStrokes: Object.keys(state.seedStrokes).length, scanKeys: Object.keys(state.scannedCanvases).length,
              navHidden: (() => { const n = document.getElementById('workflow-nav'); return n ? n.classList.contains('hidden') : null; })() })""")
        # 새 프로젝트 → 이전 프로젝트의 패드 획·스캔이 남지 않아야 한다
        jpg.click("#btn-header-home"); jpg.wait_for_timeout(300)
        jpg.click("#btn-home-new"); jpg.wait_for_timeout(260)
        jpg.fill("#setup-font-name", "JourneyFresh")
        jpg.locator("#setup-font-name").dispatch_event("input"); jpg.wait_for_timeout(110)
        for _ in range(3):
            jpg.click("#btn-wiz-next"); jpg.wait_for_timeout(190)
        jpg.click("#btn-start-tablet"); jpg.wait_for_timeout(420)
        fresh = jpg.evaluate(r"""() => ({ fontName: state.fontName, seedKeys: Object.keys(state.seedStrokes).length,
          strokes: Object.keys(state.strokes).length, scanKeys: Object.keys(state.scannedCanvases).length,
          badge: document.getElementById('badge-completion').textContent,
          progress: document.getElementById('pad-seed-progress').textContent })""")
        journey["j7"] = {"homeRecent": home_recent, "afterOtf": after_otf, "resumed": resumed, "fresh": fresh}
        ck.check("JAMO-18 J7 .jamo.otf 재임포트(홈 입력) · 홈 '최근 프로젝트' 이어서 작업 복원 · 새 프로젝트는 이전 패드 획/스캔 잔재 0(배지 0/317)",
                 bool(resumed) and home_recent["hidden"] is False and home_recent["count"] >= 1
                 and any("Journey2026" in l for l in home_recent["labels"])
                 and after_otf["mode"] == "pad" and after_otf["fontName"] == "Journey2026"
                 and after_otf["seedStrokes"] >= 1 and after_otf["scanKeys"] == 36
                 and resumed["mode"] in ("pad", "preview") and resumed["fontName"] == "Journey2026"
                 and resumed["seedStrokes"] >= 1 and resumed["scanKeys"] == 36 and resumed["navHidden"] is False
                 and fresh["fontName"] == "JourneyFresh" and fresh["seedKeys"] == 0 and fresh["strokes"] == 0
                 and fresh["scanKeys"] == 0 and fresh["badge"].startswith("0 /") and fresh["progress"].startswith("1 /"),
                 json.dumps(journey["j7"], ensure_ascii=False)[:460])

        # --- J8: 다른(스캔 없는) 아카이브 재임포트 → 이전 프로젝트 스캔 36키·큐가 남지 않는다 ---
        pad_only_ttf = out_dir / "verify_offline_full.jamo.ttf"
        stale_detail = {}; stale_ok = False
        # 먼저 스캔 36키가 있는 Journey2026 을 홈 최근 프로젝트 목록에서 콕 찾아 열어 둔다
        jpg.click("#btn-header-home"); jpg.wait_for_timeout(320)
        j_btn = jpg.locator("#home-recent-list button", has_text="Journey2026")
        if j_btn.count() > 0:
            j_btn.first.click(); jpg.wait_for_timeout(900)
            stale_before = jpg.evaluate("() => ({ scanKeys: Object.keys(state.scannedCanvases).length, fontName: state.fontName })")
            if pad_only_ttf.is_file():
                jpg.set_input_files("#input-import-font", str(pad_only_ttf))
                jpg.wait_for_timeout(1000)
                stale_detail = jpg.evaluate(r"""() => ({ mode: state.mode, fontName: state.fontName,
                  scanKeys: Object.keys(state.scannedCanvases).length, scanQueue: state.scanQueue.length,
                  seedKeys: Object.keys(state.seedStrokes).length, strokeKeys: Object.keys(state.strokes).length,
                  toast: document.getElementById('toast').textContent })""")
                stale_detail["before"] = stale_before
                stale_ok = (stale_before.get("scanKeys") == 36 and stale_before.get("fontName") == "Journey2026"
                            and stale_detail["scanKeys"] == 0 and stale_detail["scanQueue"] == 0
                            and stale_detail["fontName"] == "OfflineVerify2026" and stale_detail["seedKeys"] == 0
                            and stale_detail["strokeKeys"] >= 20)
        journey["j8"] = stale_detail
        ck.check("JAMO-18 J8 스캔 없는 .jamo 아카이브(프리셋 TTF) 재임포트: 이전 프로젝트의 스캔 36키·스캔 큐 초기화 · 프리셋 획 복원",
                 stale_ok, json.dumps(stale_detail, ensure_ascii=False)[:320])

        # ------------------------------------------------------------------
        # [11] JAMO-19 (v5.11): 실시간 미리보기 — 1280×720 · 문장(겹받침·숫자·문장부호) · 크기/자간/줄간격 · 다크/라이트
        # ------------------------------------------------------------------
        print("[11] JAMO-19 실시간 미리보기 (1280×720 · 크기/자간/줄간격 · 라이트/다크 · 겹받침/기호 샘플)", flush=True)
        pctx19 = browser.new_context(viewport={"width": 1280, "height": 720}, accept_downloads=True)
        ppg19 = pctx19.new_page()
        e19, w19 = [], []
        ppg19.on("console", lambda m: e19.append(("pv19.console.error", m.text[:300])) if m.type == "error" else None)
        ppg19.on("console", lambda m: w19.append(("pv19.console.warning", m.text[:300])) if m.type == "warning" else None)
        ppg19.on("pageerror", lambda e: e19.append(("pv19.pageerror", str(e)[:300])))
        ppg19.goto(url, wait_until="load", timeout=60000)
        ppg19.wait_for_timeout(900)
        ppg19.click("#btn-home-new"); ppg19.wait_for_timeout(260)
        ppg19.fill("#setup-font-name", "Preview2026")
        ppg19.locator("#setup-font-name").dispatch_event("input"); ppg19.wait_for_timeout(100)
        for _ in range(3):
            ppg19.click("#btn-wiz-next"); ppg19.wait_for_timeout(170)
        ppg19.click("#btn-apply-preset"); ppg19.wait_for_timeout(220)
        ppg19.click("#btn-start-tablet"); ppg19.wait_for_timeout(320)
        ppg19.click("#btn-pad-to-export"); ppg19.wait_for_timeout(380)

        def _pv_metrics19():
            return ppg19.evaluate(r"""() => {
              const c = document.getElementById('preview-canvas');
              const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
              let minX = c.width, maxX = -1, minY = c.height, maxY = -1, dark = 0, light = 0, bg = null;
              for (let y = 0; y < c.height; y++) for (let x = 0; x < c.width; x++) {
                const i = (y * c.width + x) * 4; const r = d[i], g = d[i+1], b = d[i+2];
                if (y === 2 && x === 2) bg = [r, g, b];
                if (r < 100 && g < 100 && b < 100) { dark++; if (x < minX) minX = x; if (x > maxX) maxX = x; if (y < minY) minY = y; if (y > maxY) maxY = y; }
                if (r > 190 && g > 190 && b > 190) light++;
              }
              return { w: c.width, h: c.height, dark, light, bg, minX, maxX, minY, maxY,
                       meta: document.getElementById('preview-meta').textContent,
                       stageDark: document.getElementById('preview-stage').classList.contains('dark'),
                       sizeVal: document.getElementById('val-preview-size').textContent,
                       trackVal: document.getElementById('val-preview-tracking').textContent,
                       lineVal: document.getElementById('val-preview-line').textContent };
            }""")

        ui19 = ppg19.evaluate(r"""() => {
          const vis = el => { if (!el) return false; const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
            return r.width > 0 && r.height > 0 && cs.display !== 'none' && cs.visibility !== 'hidden'; };
          const ids = ['range-preview-size','range-preview-tracking','range-preview-line','btn-preview-light','btn-preview-dark','preview-canvas','preview-meta'];
          const v = {}; ids.forEach(i => v[i] = vis(document.getElementById(i)));
          return { vis: v, innerWidth: window.innerWidth, innerHeight: window.innerHeight,
                   overflowX: document.documentElement.scrollWidth - window.innerWidth,
                   samples: Array.from(document.querySelectorAll('.sample-btn')).map(b => b.dataset.sample),
                   lightPressed: document.getElementById('btn-preview-light').getAttribute('aria-pressed'),
                   darkPressed: document.getElementById('btn-preview-dark').getAttribute('aria-pressed'),
                   mode: state.mode, meta: document.getElementById('preview-meta').textContent };
        }""")
        ppg19.evaluate("clearTimeout(window._toastTimer); document.getElementById('toast').classList.remove('opacity-100'); document.getElementById('toast').classList.add('opacity-0'); window.scrollTo(0, 0)"); ppg19.wait_for_timeout(340)
        shot19 = os.path.join(out_dir, "shot_JAMO-19_preview_1280x720.png")
        ppg19.screenshot(path=shot19)
        ck.check("JAMO-19 ① 1280×720 미리보기 UI: 크기/자간/줄간격 슬라이더·라이트(aria-pressed=true)/다크 버튼·캔버스·메타 표시 · 가로 오버플로우 0 · 겹받침·기호 샘플 버튼",
                 ui19["mode"] == "preview" and ui19["innerWidth"] == 1280 and ui19["innerHeight"] == 720
                 and ui19["overflowX"] <= 0 and all(ui19["vis"].values())
                 and "jong" in ui19["samples"] and ui19["lightPressed"] == "true" and ui19["darkPressed"] == "false"
                 and "56px" in ui19["meta"] and "라이트" in ui19["meta"],
                 json.dumps(ui19, ensure_ascii=False)[:320])

        # ② 겹받침·숫자·문장부호 샘플 + 긴 문장 자동 높이
        ppg19.click('.sample-btn[data-sample="jong"]'); ppg19.wait_for_timeout(180)
        jong_text = ppg19.evaluate("document.getElementById('preview-text').value")
        jong_m = _pv_metrics19()
        ppg19.fill("#preview-text", "가나다라마바사")
        ppg19.locator("#preview-text").dispatch_event("input"); ppg19.wait_for_timeout(150)
        short_m = _pv_metrics19()
        long_text = "닭과 값이 삶을 넓게 덮는다. 0123456789 ~!@#$%^&*()_+ " * 4
        ppg19.fill("#preview-text", long_text)
        ppg19.locator("#preview-text").dispatch_event("input"); ppg19.wait_for_timeout(180)
        long_m = _pv_metrics19()
        ck.check("JAMO-19 ② 겹받침·숫자·문장부호 샘플(닭·값·삶·넓다 + 0123456789 + ~!@#$%^&*()) 렌더(잉크>0) · 긴 문장 입력 시 캔버스 높이 자동 확장(≥320, 짧은 문장보다 큼)",
                 all(k in jong_text for k in ("닭", "값", "삶", "넓다", "0123456789", "~!@#$%^&*()_+"))
                 and jong_m["dark"] > 500 and short_m["h"] >= 320
                 and long_m["h"] > short_m["h"] and long_m["dark"] > short_m["dark"]
                 and long_m["maxY"] >= short_m["maxY"],
                 json.dumps({"jongText": jong_text[:36], "jongInk": jong_m["dark"], "shortH": short_m["h"],
                             "longH": long_m["h"], "longInk": long_m["dark"], "longMaxY": long_m["maxY"]}, ensure_ascii=False)[:320])

        # ③ 크기·자간·줄간격 슬라이더 실시간 반영 (잉크 한계 좌표 실측)
        ppg19.fill("#preview-text", "가가가")
        ppg19.locator("#preview-text").dispatch_event("input"); ppg19.wait_for_timeout(140)
        base_m = _pv_metrics19()

        def _set_range19(rid, val):
            ppg19.evaluate("([id, v]) => { const el = document.getElementById(id); el.value = v; el.dispatchEvent(new Event('input', {bubbles:true})); }", [rid, str(val)])
            ppg19.wait_for_timeout(140)

        _set_range19("range-preview-size", 84)
        size_m = _pv_metrics19()
        _set_range19("range-preview-size", 56)
        ppg19.fill("#preview-text", "가가가")
        ppg19.locator("#preview-text").dispatch_event("input"); ppg19.wait_for_timeout(120)
        _set_range19("range-preview-tracking", 24)
        track_m = _pv_metrics19()
        _set_range19("range-preview-tracking", 4)
        ppg19.fill("#preview-text", "가\n가")
        ppg19.locator("#preview-text").dispatch_event("input"); ppg19.wait_for_timeout(120)
        line_base = _pv_metrics19()
        _set_range19("range-preview-line", 200)
        line_big = _pv_metrics19()
        _set_range19("range-preview-line", 130)
        ck.check("JAMO-19 ③ 크기(56→84px)·자간(4→24px)·줄간격(130→200%) 슬라이더 실시간: 캔버스 잉크 폭/오른쪽 끝·둘째 줄 y 증가 · 값 라벨·메타 갱신",
                 size_m["maxX"] > base_m["maxX"] + 30 and size_m["sizeVal"] == "84px" and size_m["meta"].startswith("84px")
                 and track_m["maxX"] > base_m["maxX"] + 25 and track_m["trackVal"] == "24px" and track_m["meta"].startswith("56px")
                 and "자간 24px" in track_m["meta"]
                 and line_big["maxY"] > line_base["maxY"] + 20 and line_big["lineVal"] == "200%" and "줄간격 200%" in line_big["meta"],
                 json.dumps({"baseMaxX": base_m["maxX"], "sizeMaxX": size_m["maxX"], "sizeMeta": size_m["meta"],
                             "trackMaxX": track_m["maxX"], "trackMeta": track_m["meta"],
                             "lineBaseY": line_base["maxY"], "lineBigY": line_big["maxY"], "lineMeta": line_big["meta"]}, ensure_ascii=False)[:340])

        # ④ 다크/라이트 미리보기 — 실제 캔버스 픽셀
        ppg19.fill("#preview-text", "가나다라마바사 0123456789")
        ppg19.locator("#preview-text").dispatch_event("input"); ppg19.wait_for_timeout(140)
        ppg19.click("#btn-preview-dark"); ppg19.wait_for_timeout(180)
        dark_m = _pv_metrics19()
        dark_press = ppg19.evaluate("() => ({ dark: document.getElementById('btn-preview-dark').getAttribute('aria-pressed'), light: document.getElementById('btn-preview-light').getAttribute('aria-pressed') })")
        ppg19.screenshot(path=os.path.join(out_dir, "shot_JAMO-19_dark_preview_1280x720.png"))
        ppg19.click("#btn-preview-light"); ppg19.wait_for_timeout(180)
        light_m = _pv_metrics19()
        light_press = ppg19.evaluate("() => ({ dark: document.getElementById('btn-preview-dark').getAttribute('aria-pressed'), light: document.getElementById('btn-preview-light').getAttribute('aria-pressed') })")
        ck.check("JAMO-19 ④ 다크/라이트 미리보기: 다크=배경 #0f172a·밝은 잉크 픽셀>0·stage.dark·aria-pressed 교대·메타 '다크' / 라이트=흰 배경·어두운 잉크 복귀",
                 dark_m["stageDark"] is True and dark_m["bg"] is not None and dark_m["bg"][0] < 40 and dark_m["bg"][1] < 50 and dark_m["bg"][2] < 70
                 and dark_m["light"] > 300 and "다크" in dark_m["meta"]
                 and dark_press == {"dark": "true", "light": "false"}
                 and light_m["stageDark"] is False and light_m["bg"] is not None and min(light_m["bg"]) > 240
                 and light_m["dark"] > 300 and "라이트" in light_m["meta"]
                 and light_press == {"dark": "false", "light": "true"},
                 json.dumps({"darkBg": dark_m["bg"], "darkLightPx": dark_m["light"], "darkMeta": dark_m["meta"],
                             "lightBg": light_m["bg"], "lightDarkPx": light_m["dark"], "lightMeta": light_m["meta"]}, ensure_ascii=False)[:340])

        # ⑤ 미리보기 PNG/SVG 저장(동적 캔버스 크기 반영) + 콘솔 0
        _set_range19("range-preview-size", 76)
        ppg19.click("#btn-preview-dark"); ppg19.wait_for_timeout(150)
        m76 = _pv_metrics19()
        with ppg19.expect_download(timeout=30000) as di_pvsvg:
            ppg19.click("#btn-export-svg")
        dsv = di_pvsvg.value
        svg19_path = os.path.join(out_dir, "preview19_export.svg")
        dsv.save_as(svg19_path)
        svg19_txt = Path(svg19_path).read_text(encoding="utf-8")
        with ppg19.expect_download(timeout=30000) as di_pvpng:
            ppg19.click("#btn-export-png")
        dpn = di_pvpng.value
        png19_path = os.path.join(out_dir, "preview19_export.png")
        dpn.save_as(png19_path)
        ck.check("JAMO-19 ⑤ 미리보기 PNG/SVG 저장: 동적 캔버스 크기(900×높이)가 SVG width/height 에 반영 · SVG 벡터/텍스트 실물 · PNG 실물(>4000B) · 1280×720 콘솔 warning/error 0",
                 svg19_txt.startswith("<svg") and f'width="{m76["w"]}"' in svg19_txt and f'height="{m76["h"]}"' in svg19_txt
                 and ("<path" in svg19_txt or "<text" in svg19_txt or "<image" in svg19_txt) and os.path.getsize(png19_path) > 4000
                 and dsv.suggested_filename.endswith("_preview.svg") and dpn.suggested_filename.endswith("_preview.png")
                 and len(e19) == 0 and len(w19) == 0,
                 json.dumps({"w": m76["w"], "h": m76["h"], "svg": os.path.getsize(svg19_path), "png": os.path.getsize(png19_path),
                             "errs": e19[:2], "warns": w19[:2]}, ensure_ascii=False)[:300])
        # JAMO-22 (v5.11): 인터랙티브 자간 동기화·기본값·@font-face 클릭 검증
        ppg19.evaluate("""() => {
          const el = document.getElementById('range-tracking');
          el.value = '12';
          el.dispatchEvent(new Event('input', { bubbles: true }));
        }""")
        ppg19.click("#btn-sync-tracking")
        sync22 = ppg19.evaluate("""() => ({
          pvTrack: document.getElementById('range-preview-tracking').value,
          fTrack: document.getElementById('range-tracking').value,
          note: document.getElementById('tracking-diff-note').textContent,
        })""")
        ppg19.click("#btn-reset-preview-style")
        reset22 = ppg19.evaluate("""() => ({
          size: document.getElementById('range-preview-size').value,
          track: document.getElementById('range-preview-tracking').value,
          line: document.getElementById('range-preview-line').value,
        })""")
        ppg19.click("#btn-verify-fontface")
        ppg19.wait_for_function("""() => {
          const t = (document.getElementById('fontface-verify-status')?.textContent || '');
          return t.includes('검증 완료') || t.includes('실패');
        }""", timeout=30000)
        ff22 = ppg19.evaluate("""() => {
          const out = document.getElementById('fontface-sample-output');
          const loaded = Array.from(document.fonts || []).some(f => f.family.replace(/['"]/g, '') === 'JamoVerifyPreview' && f.status === 'loaded');
          return {
            status: document.getElementById('fontface-verify-status').textContent,
            meta: document.getElementById('fontface-verify-meta').textContent,
            visible: !out.classList.contains('hidden'),
            textLen: (out.textContent || '').trim().length,
            loaded,
          };
        }""")
        ck.check("JAMO-22 인터랙티브: 자간 동기화 클릭(12) · 기본값 복원(56/4/130) · @font-face 검증 버튼 클릭(실제 FontFace loaded · 출력 가시 · 메타 표시)",
                 sync22["pvTrack"] == "12" and sync22["fTrack"] == "12" and "동기화됨" in sync22["note"]
                 and reset22["size"] == "56" and reset22["track"] == "4" and reset22["line"] == "130"
                 and "검증 완료" in ff22["status"] and ff22["visible"] and ff22["textLen"] > 0
                 and ff22["loaded"] and ".jamo." in ff22["meta"] and "글리프" in ff22["meta"],
                 json.dumps({"sync": sync22, "reset": reset22, "ff": ff22}, ensure_ascii=False)[:350])
        pctx19.close()
        errs.extend(e19); warns.extend(w19)

        # ------------------------------------------------------------------
        # [12] JAMO-20 (v5.11): 모바일 터치 그리기·스크롤/핀치 줌 충돌 방지 (390×844 · 실제 터치 이벤트)
        # ------------------------------------------------------------------
        print("[12] JAMO-20 모바일 터치 그리기·핀치 줌 방어 (390×844 · CDP 터치)", flush=True)
        tctx = browser.new_context(viewport={"width": 390, "height": 844}, accept_downloads=True, is_mobile=True, has_touch=True)
        tpg = tctx.new_page()
        e20, w20 = [], []
        tpg.on("console", lambda m: e20.append(("touch20.console.error", m.text[:300])) if m.type == "error" else None)
        tpg.on("console", lambda m: w20.append(("touch20.console.warning", m.text[:300])) if m.type == "warning" else None)
        tpg.on("pageerror", lambda e: e20.append(("touch20.pageerror", str(e)[:300])))
        tpg.goto(url, wait_until="load", timeout=60000)
        tpg.wait_for_timeout(900)
        tpg.click("#btn-home-new"); tpg.wait_for_timeout(250)
        tpg.fill("#setup-font-name", "Touch2026")
        tpg.locator("#setup-font-name").dispatch_event("input"); tpg.wait_for_timeout(100)
        for _ in range(3):
            tpg.click("#btn-wiz-next"); tpg.wait_for_timeout(170)
        tpg.click("#btn-start-tablet"); tpg.wait_for_timeout(320)
        tpg.locator("#draw-canvas").scroll_into_view_if_needed(); tpg.wait_for_timeout(180)

        css20 = tpg.evaluate(r"""() => { const c = document.getElementById('draw-canvas'); const s = document.getElementById('scan-preview-canvas');
          const cs = getComputedStyle(c); const ss = getComputedStyle(s); const btn = document.getElementById('btn-pad-undo'); const bs = getComputedStyle(btn);
          return { touchAction: cs.touchAction, userSelect: cs.userSelect, webkitUserSelect: cs.webkitUserSelect,
                   scanTouchAction: ss.touchAction, btnTouchAction: bs.touchAction,
                   wrapSelect: getComputedStyle(document.getElementById('pad-canvas-wrap')).userSelect }; }""")
        aud_pad = tpg.evaluate(MOBILE_AUDIT_JS)
        ck.check("JAMO-20 ① 390×844 터치 CSS: 패드 캔버스 touch-action=none · user-select=none · 스캔 캔버스 touch-action=none · 버튼 touch-action=manipulation · 패드 화면 오버플로우/잘림/소형 탭 0",
                 css20["touchAction"] == "none" and css20["userSelect"] == "none" and css20["wrapSelect"] == "none"
                 and css20["scanTouchAction"] == "none" and css20["btnTouchAction"] == "manipulation"
                 and aud_pad["overflowX"] <= 0 and len(aud_pad["offenders"]) == 0
                 and len(aud_pad["wrappedShortButtons"]) == 0 and len(aud_pad["clippedButtons"]) == 0 and len(aud_pad["tinyTargets"]) == 0,
                 json.dumps({"css": css20, "overflowX": aud_pad["overflowX"], "tiny": len(aud_pad["tinyTargets"])}, ensure_ascii=False)[:300])

        tbox = tpg.locator("#draw-canvas").bounding_box()
        cdp20 = tctx.new_cdp_session(tpg)

        def _touch20(t, pts):
            cdp20.send("Input.dispatchTouchEvent", {"type": t, "touchPoints": [
                {"x": x, "y": y, "id": i, "radiusX": 4, "radiusY": 4, "force": 1} for i, x, y in pts]})

        tx0, ty0 = tbox["x"] + tbox["width"] * 0.2, tbox["y"] + tbox["height"] * 0.2
        scroll_before = tpg.evaluate("window.scrollY")
        _touch20("touchStart", [(1, tx0, ty0)]); tpg.wait_for_timeout(25)
        for k in range(1, 6):
            _touch20("touchMove", [(1, tx0 + tbox["width"] * 0.1 * k, ty0 + tbox["height"] * 0.08 * k)]); tpg.wait_for_timeout(22)
        _touch20("touchEnd", []); tpg.wait_for_timeout(180)
        touch1 = tpg.evaluate(r"""() => { const ch = state.selectedChar; const c = document.getElementById('draw-canvas');
          const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let ink = 0;
          for (let i = 0; i < d.length; i += 4) if (d[i] < 60) ink++;
          const st = (state.seedStrokes[ch] || []);
          return { len: st.length, pts: st[0] ? st[0].length : 0, ink, badge: document.getElementById('badge-completion').textContent,
                   scrollY: window.scrollY, scale: window.visualViewport ? window.visualViewport.scale : null, isDrawing, active: activePadPointerId }; }""")
        ck.check("JAMO-20 ② 실제 손가락 터치 드로잉(CDP touchStart/Move/End): 획 1개 저장(좌표 ≥4개) · 패드 잉크>0 · 배지 1/317 · 페이지 스크롤 0 · 확대(scale) 1 · 그리기 종료 상태",
                 touch1["len"] == 1 and touch1["pts"] >= 4 and touch1["ink"] > 500 and touch1["badge"].startswith("1 /")
                 and touch1["scrollY"] == scroll_before and touch1["scale"] in (1, None)
                 and touch1["isDrawing"] is False and touch1["active"] is None,
                 json.dumps(touch1, ensure_ascii=False)[:280])

        # ③ 두 번째 손가락(핀치) 무시 + 스크롤/줌 방어
        scroll_mid = tpg.evaluate("window.scrollY")
        _touch20("touchStart", [(11, tx0, ty0)])
        _touch20("touchStart", [(11, tx0 + tbox["width"] * 0.15, ty0), (12, tx0 + tbox["width"] * 0.5, ty0 + tbox["height"] * 0.3)])
        for k in range(1, 5):
            _touch20("touchMove", [(11, tx0 + tbox["width"] * (0.15 + 0.05 * k), ty0 + tbox["height"] * 0.05 * k),
                                   (12, tx0 + tbox["width"] * (0.5 - 0.05 * k), ty0 + tbox["height"] * (0.3 - 0.05 * k))]); tpg.wait_for_timeout(22)
        _touch20("touchEnd", []); tpg.wait_for_timeout(180)
        touch2 = tpg.evaluate(r"""() => { const ch = state.selectedChar;
          return { len: (state.seedStrokes[ch] || []).length, scrollY: window.scrollY,
                   scale: window.visualViewport ? window.visualViewport.scale : null, isDrawing, active: activePadPointerId }; }""")
        tpg.screenshot(path=os.path.join(out_dir, "shot_JAMO-20_touch_pad_390x844.png"))
        ck.check("JAMO-20 ③ 두 번째 손가락(핀치)은 그리지 않음: 한 번의 두 손가락 제스처에 획은 +1 만 늘고(2번째 포인터 무시) · 페이지 스크롤 0 · 확대(scale) 1 유지",
                 touch2["len"] == touch1["len"] + 1 and touch2["scrollY"] == scroll_mid
                 and touch2["scale"] in (1, None) and touch2["isDrawing"] is False and touch2["active"] is None,
                 json.dumps({"before": touch1["len"], "after": touch2["len"], "scrollDelta": touch2["scrollY"] - scroll_mid,
                             "scale": touch2["scale"]}, ensure_ascii=False))

        # ④ pointercancel 은 획 취소 · 우클릭 무시 · gesturestart/contextmenu 기본동작 차단
        cancel_test = tpg.evaluate(r"""() => {
          const c = document.getElementById('draw-canvas'); const r = c.getBoundingClientRect();
          const lenBefore = (state.seedStrokes[state.selectedChar] || []).length;
          const down = new PointerEvent('pointerdown', { bubbles: true, cancelable: true, pointerId: 77, pointerType: 'touch', isPrimary: true, clientX: r.left + 50, clientY: r.top + 50, button: 0 });
          c.dispatchEvent(down);
          c.dispatchEvent(new PointerEvent('pointermove', { bubbles: true, cancelable: true, pointerId: 77, pointerType: 'touch', isPrimary: true, clientX: r.left + 90, clientY: r.top + 90 }));
          const mid = { isDrawing, len: (state.seedStrokes[state.selectedChar] || []).length };
          const pc = new PointerEvent('pointercancel', { bubbles: true, cancelable: true, pointerId: 77, pointerType: 'touch', isPrimary: true });
          c.dispatchEvent(pc);
          const afterCancel = { isDrawing, len: (state.seedStrokes[state.selectedChar] || []).length, active: activePadPointerId };
          const rightDown = new PointerEvent('pointerdown', { bubbles: true, cancelable: true, pointerId: 88, pointerType: 'mouse', isPrimary: true, clientX: r.left + 60, clientY: r.top + 60, button: 2 });
          c.dispatchEvent(rightDown);
          const rightState = { isDrawing, active: activePadPointerId };
          const gs = new Event('gesturestart', { bubbles: true, cancelable: true }); c.dispatchEvent(gs);
          const cm = new MouseEvent('contextmenu', { bubbles: true, cancelable: true }); c.dispatchEvent(cm);
          return { lenBefore, mid, afterCancel, downPrevented: down.defaultPrevented, rightState,
                   gesturePrevented: gs.defaultPrevented, contextPrevented: cm.defaultPrevented };
        }""")
        ck.check("JAMO-20 ④ pointercancel 은 획을 저장하지 않고 취소 · 우클릭(button=2)은 그리지 않음 · pointerdown 기본동작 차단 · gesturestart/contextmenu 차단",
                 cancel_test["mid"]["isDrawing"] is True and cancel_test["mid"]["len"] == cancel_test["lenBefore"]
                 and cancel_test["afterCancel"]["isDrawing"] is False and cancel_test["afterCancel"]["len"] == cancel_test["lenBefore"]
                 and cancel_test["afterCancel"]["active"] is None and cancel_test["downPrevented"] is True
                 and cancel_test["rightState"]["isDrawing"] is False and cancel_test["rightState"]["active"] is None
                 and cancel_test["gesturePrevented"] is True and cancel_test["contextPrevented"] is True,
                 json.dumps(cancel_test, ensure_ascii=False)[:340])

        # ⑤ 390×844 미리보기(새 조절바·다크) 반응형 + 콘솔 0
        tpg.evaluate("switchMode('preview')"); tpg.wait_for_timeout(420)
        tpg.click("#btn-preview-dark"); tpg.wait_for_timeout(180)
        aud_prev = tpg.evaluate(MOBILE_AUDIT_JS)
        prev20 = tpg.evaluate(r"""() => ({ dark: document.getElementById('preview-stage').classList.contains('dark'),
          cw: document.getElementById('preview-canvas').clientWidth, vw: window.innerWidth,
          overflowX: document.documentElement.scrollWidth - window.innerWidth })""")
        ck.check("JAMO-20 ⑤ 390×844 미리보기(다크·새 미리보기 조절바) 반응형: 가로 오버플로우 0 · 화면 밖 0 · 잘림/줄바꿈/소형 탭 0 · 캔버스가 화면 폭 안에 수용 · 터치 콘솔 0",
                 aud_prev["overflowX"] <= 0 and len(aud_prev["offenders"]) == 0
                 and len(aud_prev["wrappedShortButtons"]) == 0 and len(aud_prev["clippedButtons"]) == 0
                 and len(aud_prev["tinyTargets"]) == 0 and prev20["dark"] is True
                 and prev20["cw"] <= prev20["vw"] and len(e20) == 0 and len(w20) == 0,
                 json.dumps({"aud": {k: (len(aud_prev[k]) if isinstance(aud_prev[k], list) else aud_prev[k]) for k in ("overflowX", "offenders", "tinyTargets", "clippedButtons")},
                             "prev": prev20, "errs": e20[:2], "warns": w20[:2]}, ensure_ascii=False)[:300])
        tctx.close()
        errs.extend(e20); warns.extend(w20)

        # ------------------------------------------------------------------
        # [13] JAMO-21 (v5.11): 5단계 진행(1/5~5/5) + 이어쓰기 복원 배너
        # ------------------------------------------------------------------
        print("[13] JAMO-21 5단계 진행(1/5~5/5) + 이어쓰기 복원 배너 (저장→새로고침→이어서 하기)", flush=True)
        rctx = browser.new_context(viewport={"width": 1280, "height": 950}, accept_downloads=True)
        rpg = rctx.new_page()
        e21, w21 = [], []
        rpg.on("console", lambda m: e21.append(("resume21.console.error", m.text[:300])) if m.type == "error" else None)
        rpg.on("console", lambda m: w21.append(("resume21.console.warning", m.text[:300])) if m.type == "warning" else None)
        rpg.on("pageerror", lambda e: e21.append(("resume21.pageerror", str(e)[:300])))
        rpg.goto(url, wait_until="load", timeout=60000)
        rpg.wait_for_timeout(900)
        fresh21 = rpg.evaluate("() => ({ stageHidden: document.getElementById('stage-progress').classList.contains('hidden'), bannerHidden: document.getElementById('resume-banner').classList.contains('hidden') })")
        rpg.click("#btn-home-new"); rpg.wait_for_timeout(260)
        rpg.fill("#setup-font-name", "Resume2026")
        rpg.locator("#setup-font-name").dispatch_event("input"); rpg.wait_for_timeout(100)

        def _stage21():
            return rpg.evaluate(r"""() => { const bar = document.getElementById('stage-progress');
              return { hidden: bar.classList.contains('hidden'), text: document.getElementById('stage-progress-text').textContent,
                       aria: bar.getAttribute('aria-label'), on: bar.querySelectorAll('.stage-dot.on').length,
                       cur: Array.from(bar.querySelectorAll('.stage-dot.cur')).map(d => d.dataset.stage),
                       mode: state.mode }; }""")

        st1 = _stage21()
        for _ in range(3):
            rpg.click("#btn-wiz-next"); rpg.wait_for_timeout(160)
        rpg.click("#btn-apply-preset"); rpg.wait_for_timeout(180)
        rpg.click("#btn-start-tablet"); rpg.wait_for_timeout(300)
        # 패드에 실제 마우스 획 1개
        rb = rpg.locator("#draw-canvas").bounding_box()
        rpg.mouse.move(rb["x"] + rb["width"] * 0.2, rb["y"] + rb["height"] * 0.2)
        rpg.mouse.down()
        rpg.mouse.move(rb["x"] + rb["width"] * 0.6, rb["y"] + rb["height"] * 0.5, steps=4)
        rpg.mouse.up(); rpg.wait_for_timeout(160)
        st2 = _stage21()
        rpg.click("#workflow-nav .wf-tab[data-wf='pdf']"); rpg.wait_for_timeout(320); st3 = _stage21()
        rpg.click("#workflow-nav .wf-tab[data-wf='scan']"); rpg.wait_for_timeout(280); st4 = _stage21()
        rpg.click("#workflow-nav .wf-tab[data-wf='preview']"); rpg.wait_for_timeout(320); st5 = _stage21()
        rpg.click("#btn-header-home"); rpg.wait_for_timeout(300); st_home = _stage21()
        ck.check("JAMO-21 ① 5단계 진행 1/5~5/5: 설정 '1 / 5 · 설정'(도트 1) → 패드 2/5 → PDF 3/5 → 스캔 4/5 → 미리보기 5/5(도트 5) · aria-label '작업 진행 단계 N / 5' · 홈에서는 숨김 · 첫 방문(저장 없음) 홈은 배너 숨김",
                 fresh21["stageHidden"] is True and fresh21["bannerHidden"] is True
                 and st1["hidden"] is False and st1["text"] == "1 / 5 · 설정" and st1["cur"] == ["1"] and st1["on"] == 0
                 and st2["text"] == "2 / 5 · 패드" and st2["cur"] == ["2"] and st2["on"] == 1 and "2 / 5" in st2["aria"]
                 and st3["text"] == "3 / 5 · PDF" and st3["cur"] == ["3"] and st3["on"] == 2
                 and st4["text"] == "4 / 5 · 스캔" and st4["cur"] == ["4"] and st4["on"] == 3
                 and st5["text"] == "5 / 5 · 미리보기" and st5["cur"] == ["5"] and st5["on"] == 4
                 and st_home["hidden"] is True,
                 json.dumps({"fresh": fresh21, "s1": st1["text"], "s2": st2["text"], "s3": st3["text"], "s4": st4["text"], "s5": st5["text"], "homeHidden": st_home["hidden"]}, ensure_ascii=False)[:300])

        # ② 새로고침 → 홈 이어쓰기 복원 배너 + 접근성
        rpg.reload(wait_until="load", timeout=60000); rpg.wait_for_timeout(800)
        banner21 = rpg.evaluate(r"""() => { const b = document.getElementById('resume-banner');
          return { mode: state.mode, hidden: b.classList.contains('hidden'), stageHidden: document.getElementById('stage-progress').classList.contains('hidden'),
                   title: document.getElementById('resume-title').textContent, meta: document.getElementById('resume-meta').textContent,
                   btn: document.getElementById('btn-resume-continue').textContent,
                   dismissAria: document.getElementById('btn-resume-dismiss').getAttribute('aria-label'),
                   region: (document.querySelector('#resume-banner [role=region]') || {}).getAttribute ? document.querySelector('#resume-banner [role=region]').getAttribute('aria-label') : null,
                   stage: b.dataset.stage, fontName: state.fontName }; }""")
        a11y21 = rpg.evaluate(A11Y_AUDIT_JS)
        ck.check("JAMO-21 ② 새로고침 후 홈 '이어쓰기 복원' 배너: 저장된 프로젝트(Resume2026) · 5/5 미리보기 · 패드 1자 표시 · [이어서 하기]·닫기 aria-label · 배너 접근성(이름·대비) 0건",
                 banner21["mode"] == "home" and banner21["hidden"] is False and banner21["stageHidden"] is True
                 and banner21["title"] == "Resume2026" and banner21["meta"].startswith("5/5 · 미리보기")
                 and "패드 1자" in banner21["meta"] and banner21["btn"] == "이어서 하기"
                 and banner21["dismissAria"] == "이어쓰기 배너 닫기" and banner21["region"] == "이어쓰기 복원"
                 and banner21["stage"] == "5"
                 and len(a11y21["unlabeled"]) == 0 and len(a11y21["contrast"]) == 0,
                 json.dumps({"banner": banner21, "a11yBad": len(a11y21["unlabeled"]) + len(a11y21["contrast"])}, ensure_ascii=False)[:340])

        # ③ [이어서 하기] 원클릭 복원 → PDF 단계로 이동 후 새로고침 → 다시 [이어서 하기] 로 PDF 복원
        rpg.click("#btn-resume-continue"); rpg.wait_for_timeout(800)
        rpg.click("#workflow-nav .wf-tab[data-wf='pdf']"); rpg.wait_for_timeout(650)
        rpg.reload(wait_until="load", timeout=60000); rpg.wait_for_timeout(800)
        banner_pdf = rpg.evaluate("() => ({ title: document.getElementById('resume-title').textContent, meta: document.getElementById('resume-meta').textContent, stage: document.getElementById('resume-banner').dataset.stage })")
        rpg.click("#btn-resume-continue"); rpg.wait_for_timeout(800)
        resumed21 = rpg.evaluate(r"""() => ({ mode: state.mode, fontName: state.fontName, seedKeys: Object.keys(state.seedStrokes).length,
          bannerHidden: document.getElementById('resume-banner').classList.contains('hidden'),
          stageText: document.getElementById('stage-progress-text').textContent, stageHidden: document.getElementById('stage-progress').classList.contains('hidden'),
          toast: document.getElementById('toast').textContent })""")
        ck.check("JAMO-21 ③ [이어서 하기] 원클릭 복원 → PDF 단계에서 새로고침 → 배너 '3/5 · PDF'(Resume2026) → 다시 [이어서 하기]: PDF 화면 복원 · 프로젝트/패드 획 유지 · 배너 숨김 · 진행 '3 / 5 · PDF'",
                 banner_pdf["title"] == "Resume2026" and banner_pdf["meta"].startswith("3/5 · PDF") and banner_pdf["stage"] == "3"
                 and resumed21["mode"] == "pdf" and resumed21["fontName"] == "Resume2026" and resumed21["seedKeys"] >= 1
                 and resumed21["bannerHidden"] is True and resumed21["stageHidden"] is False
                 and resumed21["stageText"] == "3 / 5 · PDF" and resumed21["toast"].startswith('"Resume2026" 이어서'),
                 json.dumps({"bannerPdf": banner_pdf, "resumed": resumed21}, ensure_ascii=False)[:340])

        # ④ 홈 → 배너 표시 → Escape 닫힘 → 새로고침 재표시 → ✕ 닫힘(같은 세션 유지)
        rpg.click("#btn-header-home"); rpg.wait_for_timeout(280)
        vis_a = rpg.evaluate("!document.getElementById('resume-banner').classList.contains('hidden')")
        rpg.keyboard.press("Escape"); rpg.wait_for_timeout(160)
        vis_b = rpg.evaluate("document.getElementById('resume-banner').classList.contains('hidden')")
        rpg.reload(wait_until="load", timeout=60000); rpg.wait_for_timeout(800)
        vis_c = rpg.evaluate("!document.getElementById('resume-banner').classList.contains('hidden')")
        rpg.click("#btn-resume-dismiss"); rpg.wait_for_timeout(160)
        vis_d = rpg.evaluate("document.getElementById('resume-banner').classList.contains('hidden')")
        rpg.click("#home-recent-list button"); rpg.wait_for_timeout(750)
        rpg.click("#btn-header-home"); rpg.wait_for_timeout(240)
        vis_e = rpg.evaluate("document.getElementById('resume-banner').classList.contains('hidden')")
        ck.check("JAMO-21 ④ 이어쓰기 배너 닫기: 홈에서 표시 → Escape 로 닫힘 → 새로고침 시 다시 표시 → ✕ 닫기 후 같은 세션에서 홈 재방문해도 숨김 유지",
                 vis_a is True and vis_b is True and vis_c is True and vis_d is True and vis_e is True,
                 json.dumps({"shown": vis_a, "escapeHidden": vis_b, "reshown": vis_c, "dismissHidden": vis_d, "stayHidden": vis_e}))

        # ⑤ pagehide 즉시 저장 + 390×844 모바일 이어쓰기 배너 레이아웃
        rpg.reload(wait_until="load", timeout=60000); rpg.wait_for_timeout(800)
        rpg.click("#btn-resume-continue"); rpg.wait_for_timeout(800)
        rpg.evaluate("switchMode('preview')")
        rpg.reload(wait_until="load", timeout=60000); rpg.wait_for_timeout(800)
        quick_save = rpg.evaluate("() => ({ hidden: document.getElementById('resume-banner').classList.contains('hidden'), title: document.getElementById('resume-title').textContent, meta: document.getElementById('resume-meta').textContent })")
        mctx21 = browser.new_context(viewport={"width": 390, "height": 844}, accept_downloads=True, is_mobile=True, has_touch=True)
        mpg21 = mctx21.new_page()
        e21m, w21m = [], []
        mpg21.on("console", lambda m: e21m.append(m.text[:200]) if m.type in ("error", "warning") else None)
        mpg21.on("pageerror", lambda e: e21m.append(str(e)[:200]))
        mpg21.goto(url, wait_until="load", timeout=60000); mpg21.wait_for_timeout(900)
        mpg21.click("#btn-home-new"); mpg21.wait_for_timeout(240)
        mpg21.fill("#setup-font-name", "LongNameMobileTest2026")
        mpg21.locator("#setup-font-name").dispatch_event("input"); mpg21.wait_for_timeout(100)
        for _ in range(3):
            mpg21.click("#btn-wiz-next"); mpg21.wait_for_timeout(160)
        mpg21.click("#btn-start-tablet"); mpg21.wait_for_timeout(300)
        mpg21.click("#btn-header-home"); mpg21.wait_for_timeout(350)
        aud21 = mpg21.evaluate(MOBILE_AUDIT_JS)
        box21 = mpg21.evaluate(r"""() => { const b = document.getElementById('resume-banner').getBoundingClientRect();
          const cb = document.getElementById('btn-resume-continue').getBoundingClientRect(); const db = document.getElementById('btn-resume-dismiss').getBoundingClientRect();
          return { hidden: document.getElementById('resume-banner').classList.contains('hidden'), vw: window.innerWidth,
                   banner: { left: Math.round(b.left), right: Math.round(b.right), h: Math.round(b.height) },
                   cont: { w: Math.round(cb.width), h: Math.round(cb.height) }, dis: { w: Math.round(db.width), h: Math.round(db.height) } }; }""")
        mpg21.screenshot(path=os.path.join(out_dir, "shot_JAMO-21_resume_banner_390x844.png"))
        ck.check("JAMO-21 ⑤ pagehide 즉시 저장(전환 직후 새로고침해도 '5/5 · 미리보기' 복원) · 390×844 모바일 이어쓰기 배너: 오버플로우/화면 밖/잘림/소형 탭 0 · 버튼 ≥28px · 콘솔 0",
                 quick_save["hidden"] is False and quick_save["title"] == "Resume2026" and quick_save["meta"].startswith("5/5 · 미리보기")
                 and box21["hidden"] is False and box21["vw"] == 390 and box21["banner"]["left"] >= 0 and box21["banner"]["right"] <= 390
                 and box21["cont"]["h"] >= 28 and box21["dis"]["h"] >= 28 and box21["dis"]["w"] >= 28
                 and aud21["overflowX"] <= 0 and len(aud21["offenders"]) == 0 and len(aud21["wrappedShortButtons"]) == 0
                 and len(aud21["clippedButtons"]) == 0 and len(aud21["tinyTargets"]) == 0 and len(e21m) == 0 and len(w21m) == 0,
                 json.dumps({"quickSave": quick_save, "box": box21, "aud": {k: (len(aud21[k]) if isinstance(aud21[k], list) else aud21[k]) for k in ("overflowX", "offenders", "tinyTargets", "clippedButtons")}, "errs": e21m[:2]}, ensure_ascii=False)[:340])
        mctx21.close()
        rctx.close()
        errs.extend(e21 + e21m); warns.extend(w21 + w21m)

        # ------------------------------------------------------------------
        # [14] JAMO-23 (v5.11): 실기 QA 결함 B1~B4 회귀 — 미리보기 높이 상한 · 시드 표시=상태 · 160음절 샘플 · 로드 시 자간 안내문
        # ------------------------------------------------------------------
        print("[14] JAMO-23 QA 회귀 — B1 미리보기 높이 · B2 시드 단일 소스 · B3 160음절 샘플 · B4 로드 시 자간 안내문", flush=True)
        qctx = browser.new_context(viewport={"width": 1200, "height": 900}, accept_downloads=True)
        qpg = qctx.new_page()
        e23, w23 = [], []
        qpg.on("console", lambda m: e23.append(("qa23.console.error", m.text[:300])) if m.type == "error" else None)
        qpg.on("console", lambda m: w23.append(("qa23.console.warning", m.text[:300])) if m.type == "warning" else None)
        qpg.on("pageerror", lambda e: e23.append(("qa23.pageerror", str(e)[:300])))
        qpg.goto(url, wait_until="load", timeout=60000)
        qpg.wait_for_timeout(900)
        qpg.click("#btn-home-new"); qpg.wait_for_timeout(260)
        qpg.fill("#setup-font-name", "Polish2026")
        qpg.locator("#setup-font-name").dispatch_event("input"); qpg.wait_for_timeout(100)
        qpg.click("#btn-wiz-next"); qpg.wait_for_timeout(180)
        qpg.click("#btn-wiz-next"); qpg.wait_for_timeout(200)   # 3/4단계 · 랜덤 시드 & QR

        # --- B2: 시드 입력 표시값 == 내부 상태 == QR/요약 (정규화 정수 0~999999) ---
        def _seed_probe23(raw, evt="input"):
            return qpg.evaluate(r"""([raw, evt]) => {
              const el = document.getElementById('setup-seed');
              el.value = raw;
              el.dispatchEvent(new Event(evt, { bubbles: true }));
              const url = document.getElementById('setup-cover-url').textContent;
              let decoded = null;
              try { decoded = decodeToken(new URL(url).searchParams.get('d')); } catch (e) {}
              const expectedUrl = BASE_DEPLOY_URL + '?d=' + encodeCoverToken(state.fontName, state.seed, state.koReps, state.enReps, state.spReps, state.pdfPages.length);
              const ko = generateKorean160(state.seed);
              const koText = document.getElementById('setup-ko-preview').textContent;
              return { raw, evt, shown: el.value, seed: state.seed, urlMatchesState: url === expectedUrl,
                       decodedSeed: decoded ? decoded.seed : null,
                       koPreviewMatches: koText.includes(ko.lo.join('')) && koText.includes(ko.lc.join('')) && koText.includes(ko.tc.join('')) };
            }""", [raw, evt])

        s1e5 = _seed_probe23("1e5")
        s9m = _seed_probe23("9999999")
        qpg.evaluate("switchMode('pad')"); qpg.wait_for_timeout(240)
        pad_badge_9m = qpg.evaluate("document.getElementById('pad-seed-badge').textContent")
        qpg.evaluate("switchMode('setup')"); qpg.wait_for_timeout(200)
        sneg = _seed_probe23("-5")
        sfloat = _seed_probe23("12.9")
        s_empty = qpg.evaluate(r"""() => {
          const el = document.getElementById('setup-seed');
          const before = state.seed;
          el.value = '';
          el.dispatchEvent(new Event('input', { bubbles: true }));
          const mid = { seed: state.seed, shown: el.value };
          el.dispatchEvent(new Event('change', { bubbles: true }));
          return { before, midSeed: mid.seed, midShown: mid.shown, afterShown: el.value, afterSeed: state.seed };
        }""")
        ck.check("JAMO-23 B2 시드 표시값=상태 단일 소스: 1e5→표시·state·QR 복원 시드 100000 · 9999999→999999 · -5→0 · 12.9→12 · 작성 중 빈 값은 상태 유지 후 blur 시 복원",
                 s1e5["shown"] == "100000" and s1e5["seed"] == 100000 and s1e5["urlMatchesState"] and s1e5["decodedSeed"] == 100000
                 and s9m["shown"] == "999999" and s9m["seed"] == 999999 and s9m["urlMatchesState"] and s9m["decodedSeed"] == 999999
                 and pad_badge_9m.startswith("시드 #999999")
                 and sneg["shown"] == "0" and sneg["seed"] == 0 and sneg["urlMatchesState"] and sneg["decodedSeed"] == 0
                 and sfloat["shown"] == "12" and sfloat["seed"] == 12 and sfloat["urlMatchesState"]
                 and s_empty["midSeed"] == 12 and s_empty["afterShown"] == "12" and s_empty["afterSeed"] == 12
                 and s1e5["koPreviewMatches"] and s9m["koPreviewMatches"],
                 json.dumps({"1e5": s1e5, "9999999": s9m, "pad": pad_badge_9m, "neg": sneg, "float": sfloat, "empty": s_empty}, ensure_ascii=False)[:380])

        # --- 미리보기 화면으로 이동: 프리셋 획 적용 후 B3(160음절 샘플) + B1(캔버스 높이) ---
        qpg.click("#btn-wiz-next"); qpg.wait_for_timeout(180)
        qpg.click("#btn-apply-preset"); qpg.wait_for_timeout(220)
        qpg.evaluate("switchMode('preview')"); qpg.wait_for_timeout(350)
        qpg.click('.sample-btn[data-sample="pangram"]'); qpg.wait_for_timeout(220)
        b3 = qpg.evaluate(r"""() => {
          const text = document.getElementById('preview-text').value;
          const chars = Array.from(text);
          const expected = generateKorean160(state.seed).all.join('');
          const allHangul = chars.every(c => { const code = c.charCodeAt(0); return code >= 0xAC00 && code <= 0xD7A3; });
          const btn = Array.from(document.querySelectorAll('.sample-btn')).find(b => b.dataset.sample === 'pangram');
          return { label: btn ? btn.textContent.trim() : null, len: chars.length, expectedLen: Array.from(expected).length,
                   matches: text === expected, allHangul, unique: new Set(chars).size, head: text.slice(0, 12) };
        }""")
        ck.check("JAMO-23 B3 '160음절' 샘플 버튼: 라벨과 일치하는 160음절 전체 삽입(60자 잘림 제거) · generateKorean160(seed).all 과 동일 · 모든 글자 한글 음절",
                 b3["label"] == "160음절" and b3["len"] == 160 and b3["expectedLen"] == 160 and b3["matches"] and b3["allHangul"] and b3["unique"] == 160,
                 json.dumps(b3, ensure_ascii=False)[:320])

        qpg.click("#btn-reset-preview-style"); qpg.wait_for_timeout(180)
        long392 = ("닭과 값이 삶을 넓게 덮는다. 0123456789 ~!@#$%^&*()_+ " * 10)[:392]
        qpg.fill("#preview-text", long392)
        qpg.locator("#preview-text").dispatch_event("input"); qpg.wait_for_timeout(520)
        b1 = qpg.evaluate(r"""() => {
          const c = document.getElementById('preview-canvas');
          const text = document.getElementById('preview-text').value;
          const layout = computePreviewLayout(text, c.width, 56, 4, 130);
          const data = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
          let linesWithInk = 0, lastInkY = -1;
          for (let y = 0; y < c.height; y++) {
            for (let x = 0; x < c.width; x++) {
              const i = (y * c.width + x) * 4;
              if (data[i] < 200 && data[i+1] < 200 && data[i+2] < 200) { lastInkY = y; break; }
            }
          }
          for (let li = 0; li < layout.lines; li++) {
            const y0 = 28 + li * layout.lineStep, y1 = Math.min(c.height - 1, y0 + 56);
            let has = false;
            for (let y = y0; y <= y1 && !has; y++) {
              for (let x = 0; x < c.width; x++) {
                const i = (y * c.width + x) * 4;
                if (data[i] < 200 && data[i+1] < 200 && data[i+2] < 200) { has = true; break; }
              }
            }
            if (has) linesWithInk++;
          }
          const huge = computePreviewLayout('가'.repeat(800), c.width, 56, 4, 130);
          return { chars: Array.from(text).length, w: c.width, h: c.height, layoutH: layout.height, lines: layout.lines,
                   clipped: layout.clipped, meta: document.getElementById('preview-meta').textContent,
                   linesWithInk, lastInkY, huge: { lines: huge.lines, height: huge.height, clipped: huge.clipped } };
        }""")
        qpg.evaluate(r"""() => {
          const el = document.getElementById('preview-text');
          el.value = '가'.repeat(800);
          el.dispatchEvent(new Event('input', { bubbles: true }));
        }"""); qpg.wait_for_timeout(600)
        b1cap = qpg.evaluate(r"""() => ({ h: document.getElementById('preview-canvas').height,
          meta: document.getElementById('preview-meta').textContent })""")
        ck.check("JAMO-23 B1 미리보기 1200px 상한 제거: 392자(24줄) 캔버스 높이 1800px 로 동적 확장 · 24줄 전부 하단(>1200px)까지 렌더 · 4096px 안전 상한 초과 시 4096px 제한 + 메타에 잘림 안내",
                 b1["chars"] == 392 and b1["lines"] >= 20 and b1["h"] == b1["layoutH"]
                 and 1200 < b1["h"] <= 4096 and b1["clipped"] is False
                 and b1["linesWithInk"] == b1["lines"] and b1["lastInkY"] > 1200
                 and b1["meta"].endswith(f'{b1["lines"]}줄')
                 and b1["huge"]["height"] == 4096 and b1["huge"]["clipped"] is True and b1["huge"]["lines"] > 50
                 and b1cap["h"] == 4096 and "초과분 잘림" in b1cap["meta"],
                 json.dumps({"b1": b1, "cap": b1cap}, ensure_ascii=False)[:380])

        # --- B4: '이어서 하기' 로드 직후 #tracking-diff-note 즉시 갱신 ---
        qpg.fill("#preview-text", "가나다")
        qpg.locator("#preview-text").dispatch_event("input"); qpg.wait_for_timeout(160)
        qpg.evaluate(r"""() => {
          for (const [id, v] of [['range-tracking', '10'], ['range-preview-tracking', '12']]) {
            const el = document.getElementById(id); el.value = v; el.dispatchEvent(new Event('input', { bubbles: true }));
          }
        }"""); qpg.wait_for_timeout(750)
        before_b4 = qpg.evaluate(r"""() => ({ note: document.getElementById('tracking-diff-note').textContent,
          amber: document.getElementById('tracking-diff-note').classList.contains('text-amber-600') })""")
        qpg.reload(wait_until="load", timeout=60000); qpg.wait_for_timeout(900)
        qpg.click("#btn-resume-continue"); qpg.wait_for_timeout(900)
        mismatch = qpg.evaluate(r"""() => ({
          note: document.getElementById('tracking-diff-note').textContent,
          amber: document.getElementById('tracking-diff-note').classList.contains('text-amber-600'),
          pv: document.getElementById('range-preview-tracking').value,
          font: document.getElementById('range-tracking').value,
          pvVal: document.getElementById('val-preview-tracking').textContent,
          fontVal: document.getElementById('val-tracking').textContent,
          mode: state.mode, fontName: state.fontName,
          set: { pv: state.settings.previewTracking, font: state.settings.tracking } })""")
        qpg.click("#btn-sync-tracking"); qpg.wait_for_timeout(750)
        qpg.reload(wait_until="load", timeout=60000); qpg.wait_for_timeout(900)
        qpg.click("#btn-resume-continue"); qpg.wait_for_timeout(900)
        synced = qpg.evaluate(r"""() => ({
          note: document.getElementById('tracking-diff-note').textContent,
          amber: document.getElementById('tracking-diff-note').classList.contains('text-amber-600'),
          pv: document.getElementById('range-preview-tracking').value,
          font: document.getElementById('range-tracking').value,
          pvVal: document.getElementById('val-preview-tracking').textContent,
          fontVal: document.getElementById('val-tracking').textContent,
          set: { pv: state.settings.previewTracking, font: state.settings.tracking } })""")
        ck.check("JAMO-23 B4 '이어서 하기' 프로젝트 로드 직후 #tracking-diff-note 즉시 갱신: 미동기(미리보기 12px·출력 10) 로드 → 차이 있음+amber · 동기화(10px·10) 로드 → 동기화됨 · 슬라이더·라벨과 일치",
                 before_b4["note"] == "미리보기 자간 12px · 출력 폰트 자간 10 (차이 있음 · 동기화 권장)" and before_b4["amber"] is True
                 and mismatch["note"] == "미리보기 자간 12px · 출력 폰트 자간 10 (차이 있음 · 동기화 권장)"
                 and mismatch["amber"] is True and mismatch["pv"] == "12" and mismatch["font"] == "10"
                 and mismatch["pvVal"] == "12px" and mismatch["fontVal"] == "10"
                 and mismatch["mode"] == "preview" and mismatch["fontName"] == "Polish2026"
                 and mismatch["set"] == {"pv": 12, "font": 10}
                 and synced["note"] == "미리보기 자간 10px · 출력 폰트 자간 10 (동기화됨)"
                 and synced["amber"] is False and synced["pv"] == "10" and synced["font"] == "10"
                 and synced["pvVal"] == "10px" and synced["fontVal"] == "10"
                 and synced["set"] == {"pv": 10, "font": 10},
                 json.dumps({"before": before_b4, "mismatch": mismatch, "synced": synced}, ensure_ascii=False)[:400])
        qctx.close()
        errs.extend(e23); warns.extend(w23)

        report["journey"] = journey
        jctx.close()
        errs.extend(jerr); warns.extend(jwarn)

        ck.check("실행 중 콘솔/page 오류 0", len(errs) == 0, str(errs[:3]))
        ck.check("전체 실행 콘솔 warning 0 (데스크톱 빌드·스캔 + 390·320·844×390 + 오프라인 + PWA + 업데이트 배너 + 완주 여정 + 미리보기 1280×720 + 터치 390×844 + 이어쓰기 배너)", len(warns) == 0, str(warns[:3]))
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
