"""One-pass headless browser QA for a web page or 3D site.

Usage:
  python qa_check.py --url http://127.0.0.1:8137/ --out reports/qa.json --shots screenshots/site

Checks: console and page errors, failed requests, document metadata and heading order,
accessible names, label coverage, text contrast (simple opaque backgrounds), keyboard focus
indicator, canvas drawing, horizontal overflow, lab LCP/CLS and transfer size, mobile tap
target size, reduced-motion load, and readability with JavaScript disabled.

Exit code 0 = no failed check; 2 = at least one failed check; 1 = script error.
This is a partial automated check. It does not prove accessibility conformance,
real-device performance, or correct visual design.
"""
import argparse
import io
import json
import re
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

LAUNCH_ARGS = [
    "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
    "--ignore-gpu-blocklist", "--disable-dev-shm-usage",
]
DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}

VITALS_INIT = """
window.__qaVitals = { lcp: 0, cls: 0, lcpEl: '' };
try {
  new PerformanceObserver((l) => {
    for (const e of l.getEntries()) {
      window.__qaVitals.lcp = e.startTime;
      window.__qaVitals.lcpEl = (e.element && (e.element.tagName + (e.element.className ? '.' + String(e.element.className).split(' ')[0] : ''))) || e.url || '';
    }
  }).observe({ type: 'largest-contentful-paint', buffered: true });
} catch (e) {}
try {
  new PerformanceObserver((l) => {
    for (const e of l.getEntries()) if (!e.hadRecentInput) window.__qaVitals.cls += e.value;
  }).observe({ type: 'layout-shift', buffered: true });
} catch (e) {}
"""

DOCUMENT_JS = r"""
() => {
  const q = (s) => Array.from(document.querySelectorAll(s));
  const headings = q('h1,h2,h3,h4,h5,h6').filter(h => h.getClientRects().length);
  const levels = headings.map(h => +h.tagName[1]);
  const jumps = [];
  for (let i = 1; i < levels.length; i++) {
    if (levels[i] - levels[i - 1] > 1) jumps.push(headings[i - 1].tagName + ' -> ' + headings[i].tagName + ' (' + headings[i].textContent.trim().slice(0, 30) + ')');
  }
  const ids = q('[id]').map(e => e.id);
  const dupIds = [...new Set(ids.filter((id, i) => ids.indexOf(id) !== i))];
  const firstLink = document.querySelector('a[href^="#"]');
  return {
    lang: document.documentElement.lang || '',
    title: document.title || '',
    metaDescription: (document.querySelector('meta[name="description"]') || {}).content || '',
    h1: q('h1').map(h => h.textContent.trim()),
    headingCount: headings.length,
    headingJumps: jumps,
    duplicateIds: dupIds,
    skipLink: firstLink ? firstLink.textContent.trim().slice(0, 40) : '',
  };
}
"""

LABELS_JS = r"""
() => {
  const visible = (el) => el.getClientRects().length > 0;
  const nameOf = (el) => {
    const al = el.getAttribute('aria-label');
    if (al && al.trim()) return al.trim();
    const lb = el.getAttribute('aria-labelledby');
    if (lb) { const t = lb.split(/\s+/).map(id => (document.getElementById(id) || {}).textContent || '').join(' ').trim(); if (t) return t; }
    if ((el.textContent || '').trim()) return el.textContent.trim();
    const img = el.querySelector('img[alt]'); if (img && img.alt.trim()) return img.alt.trim();
    const svgT = el.querySelector('svg title'); if (svgT && svgT.textContent.trim()) return svgT.textContent.trim();
    if ((el.getAttribute('title') || '').trim()) return el.getAttribute('title').trim();
    if (el.tagName === 'INPUT') { const v = (el.value || '').trim(); if (v) return v; const ph = (el.getAttribute('placeholder') || '').trim(); if (ph) return ph; }
    return '';
  };
  const controls = Array.from(document.querySelectorAll('a[href], button, [role="button"], input[type="button"], input[type="submit"], input[type="reset"]')).filter(visible);
  const nameless = [];
  for (const c of controls) if (!nameOf(c)) nameless.push(c.outerHTML.slice(0, 90));
  const fields = Array.from(document.querySelectorAll('input:not([type="hidden"]), select, textarea')).filter(visible);
  const unlabeled = [];
  for (const f of fields) {
    const id = f.id;
    const hasFor = id && document.querySelector('label[for="' + CSS.escape(id) + '"]');
    const wrapped = f.closest('label');
    const aria = f.getAttribute('aria-label') || f.getAttribute('aria-labelledby') || f.getAttribute('title');
    if (!hasFor && !wrapped && !aria) unlabeled.push(f.outerHTML.slice(0, 90));
  }
  const imgs = Array.from(document.querySelectorAll('img')).filter(visible);
  const noAlt = imgs.filter(i => !i.hasAttribute('alt')).map(i => (i.getAttribute('src') || '').slice(0, 60));
  return { controls: controls.length, namelessControls: nameless, fields: fields.length, unlabeledFields: unlabeled, images: imgs.length, imagesWithoutAlt: noAlt };
}
"""

CONTRAST_JS = r"""
() => {
  const parse = (c) => {
    const m = /rgba?\(([^)]+)\)/.exec(c || ''); if (!m) return null;
    const p = m[1].split(/[,\s\/]+/).filter(Boolean).map(Number);
    return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
  };
  const lum = ({ r, g, b }) => {
    const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
  };
  const ratio = (a, b) => { const l1 = lum(a), l2 = lum(b); return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05); };
  const bgOf = (el) => {
    let n = el;
    while (n && n.nodeType === 1) {
      const c = parse(getComputedStyle(n).backgroundColor);
      if (c && c.a > 0.5) return c;
      n = n.parentElement;
    }
    return { r: 255, g: 255, b: 255, a: 1 };
  };
  const sels = 'h1,h2,h3,h4,p,a,button,label,dt,dd,th,td,li,legend,output,summary';
  const out = [], seen = new Set();
  let sampled = 0;
  for (const el of document.querySelectorAll(sels)) {
    if (!el.getClientRects().length) continue;
    if (el.closest('.sr-only,[aria-hidden="true"]')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || parseFloat(cs.opacity) < 0.5) continue;
    const direct = Array.from(el.childNodes).filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join(' ').trim();
    if (!direct) continue;
    const fg = parse(cs.color); if (!fg) continue;
    const bg = bgOf(el);
    let n = el, hasImg = false;
    while (n && n.nodeType === 1) { if (getComputedStyle(n).backgroundImage !== 'none') { hasImg = true; break; } n = n.parentElement; }
    const size = parseFloat(cs.fontSize) || 16;
    const weight = parseInt(cs.fontWeight, 10) || 400;
    const large = size >= 24 || (weight >= 700 && size >= 18.66);
    const need = large ? 3 : 4.5;
    const r = ratio(fg, bg);
    sampled++;
    const key = cs.color + '|' + bg.r + ',' + bg.g + ',' + bg.b + '|' + Math.round(size * 10);
    if (r < need && !seen.has(key)) {
      seen.add(key);
      out.push({
        text: direct.slice(0, 42), ratio: Math.round(r * 100) / 100, need,
        fg: cs.color, bg: 'rgb(' + bg.r + ', ' + bg.g + ', ' + bg.b + ')', bgImage: hasImg,
        fontSize: size, fontWeight: weight, tag: el.tagName.toLowerCase(),
        cls: typeof el.className === 'string' ? el.className.slice(0, 36) : '',
      });
    }
  }
  return { sampled, issues: out };
}
"""

TAP_JS = r"""
() => {
  const sels = 'a[href], button, select, textarea, summary, [role="button"], input:not([type="hidden"])';
  const small = [], inlineSkipped = [];
  let tested = 0, uaSkipped = 0;
  for (const el of document.querySelectorAll(sels)) {
    let r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const disp = getComputedStyle(el).display;
    if (el.tagName === 'A' && disp === 'inline' && el.closest('p,li,dd,td')) { inlineSkipped.push((el.textContent || '').trim().slice(0, 30)); continue; }
    // A range slider is a user-agent control; measuring its thin track is not meaningful.
    if (el.tagName === 'INPUT' && el.type === 'range') { uaSkipped++; continue; }
    // A checkbox or radio inside a label: the label is the clickable target area.
    let target = el;
    if (el.tagName === 'INPUT' && (el.type === 'checkbox' || el.type === 'radio')) {
      const lab = el.closest('label') || (el.id && document.querySelector('label[for="' + CSS.escape(el.id) + '"]'));
      if (lab) { r = lab.getBoundingClientRect(); target = lab; }
    }
    tested++;
    const w = Math.round(r.width), h = Math.round(r.height);
    if (w < 24 || h < 24) small.push({ tag: target.tagName.toLowerCase(), text: ((el.getAttribute('aria-label') || el.textContent || target.textContent || '').trim()).slice(0, 34), w, h });
  }
  return { tested, inlineLinksSkipped: inlineSkipped.length, uaControlsSkipped: uaSkipped, small };
}
"""

FOCUS_INFO_JS = r"""
() => {
  const el = document.activeElement;
  if (!el || el === document.body) return null;
  const cs = getComputedStyle(el);
  const outline = cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0;
  const shadow = cs.boxShadow && cs.boxShadow !== 'none';
  return {
    tag: el.tagName.toLowerCase(),
    text: ((el.getAttribute('aria-label') || el.textContent || el.value || '').trim()).slice(0, 34),
    outline: outline ? cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor : 'none',
    boxShadow: shadow ? 'yes' : 'no',
    visibleIndicator: !!(outline || shadow),
  };
}
"""

VITALS_READ_JS = r"""
() => {
  const nav = performance.getEntriesByType('navigation')[0] || {};
  const res = performance.getEntriesByType('resource');
  let transfer = nav.transferSize || 0;
  for (const r of res) transfer += r.transferSize || 0;
  return {
    lcpMs: Math.round(window.__qaVitals ? window.__qaVitals.lcp : 0),
    lcpElement: window.__qaVitals ? window.__qaVitals.lcpEl : '',
    cls: Math.round((window.__qaVitals ? window.__qaVitals.cls : 0) * 1000) / 1000,
    domContentLoadedMs: Math.round(nav.domContentLoadedEventEnd || 0),
    loadMs: Math.round(nav.loadEventEnd || 0),
    requests: res.length + 1,
    transferKiB: Math.round(transfer / 102.4) / 10,
  };
}
"""


class Checker:
    def __init__(self, url, wait_ms):
        self.url = url
        self.wait_ms = wait_ms
        self.checks = []
        self.data = {}

    def add(self, cid, status, detail):
        self.checks.append({"id": cid, "status": status, "detail": detail})
        print(f"[{status.upper():4}] {cid}: {detail if isinstance(detail, str) else json.dumps(detail, ensure_ascii=False)[:300]}")

    def new_page(self, browser, viewport=None, **ctx_kwargs):
        kwargs = {"viewport": viewport or DESKTOP, "device_scale_factor": 1}
        kwargs.update(ctx_kwargs)
        ctx = browser.new_context(**kwargs)
        page = ctx.new_page()
        log = {"console": [], "failed": [], "http_bad": []}
        page.on("console", lambda m: log["console"].append({"type": m.type, "text": m.text[:300]}) if m.type == "error" else None)
        page.on("pageerror", lambda e: log["console"].append({"type": "pageerror", "text": str(e)[:300]}))
        page.on("requestfailed", lambda r: log["failed"].append({"url": r.url[:160], "failure": r.failure}))
        page.on("response", lambda r: log["http_bad"].append({"url": r.url[:160], "status": r.status}) if r.status >= 400 else None)
        return ctx, page, log


def canvas_shot(page, shots_dir, name):
    """Screenshot the largest visible canvas and return pixel statistics (no OpenCV needed)."""
    from PIL import Image, ImageStat
    box = page.evaluate("""() => {
      const cs = Array.from(document.querySelectorAll('canvas')).filter(c => c.getClientRects().length);
      if (!cs.length) return null;
      cs.sort((a, b) => (b.clientWidth * b.clientHeight) - (a.clientWidth * a.clientHeight));
      const c = cs[0]; const r = c.getBoundingClientRect();
      return { x: r.left, y: r.top, width: r.width, height: r.height, backingW: c.width, backingH: c.height };
    }""")
    if not box:
        return {"present": False}
    clip = {"x": max(box["x"], 0), "y": max(box["y"], 0),
            "width": min(box["width"], DESKTOP["width"] - max(box["x"], 0)),
            "height": min(box["height"], DESKTOP["height"] - max(box["y"], 0))}
    info = {"present": True, "box": {k: round(v, 1) for k, v in box.items()}}
    if clip["width"] < 2 or clip["height"] < 2:
        info["flat"] = True
        return info
    # Software WebGL (and slow devices) can need several seconds for the first frame.
    # Retry a few times before calling the canvas flat, so a slow start is not reported as a failure.
    attempts = 6
    for attempt in range(1, attempts + 1):
        png = page.screenshot(clip=clip, timeout=90000)
        im = Image.open(io.BytesIO(png)).convert("RGB").resize((96, 96))
        stat = ImageStat.Stat(im)
        info["stddev"] = [round(v, 1) for v in stat.stddev]
        pixels = im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata()
        info["distinctSampleColors"] = len(set(pixels))
        info["flat"] = max(stat.stddev) < 2.0 or info["distinctSampleColors"] < 4
        info["attempts"] = attempt
        if not info["flat"]:
            break
        if attempt < attempts:
            page.wait_for_timeout(900)
    if shots_dir:
        (Path(shots_dir) / name).write_bytes(png)
    return info


def main():
    ap = argparse.ArgumentParser(description="One-pass headless browser QA for a web page or 3D site.")
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", default="qa-result.json")
    ap.add_argument("--shots", default="")
    ap.add_argument("--wait", type=int, default=1200, help="extra ms to wait after load (default 1200)")
    ap.add_argument("--max-contrast", type=int, default=20)
    args = ap.parse_args()
    if args.shots:
        Path(args.shots).mkdir(parents=True, exist_ok=True)

    c = Checker(args.url, args.wait)
    result = {"url": args.url, "checked_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
              "environment": {"browser": "Playwright Chromium (headless, software WebGL)",
                              "desktop": DESKTOP, "mobile": MOBILE},
              "checks": c.checks}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=LAUNCH_ARGS)

        # ---------- Desktop pass ----------
        ctx, page, log = c.new_page(browser)
        page.add_init_script(VITALS_INIT)
        resp = page.goto(args.url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(args.wait)
        page.evaluate("() => { const h = document.documentElement; h.dataset.qaScrollBehavior = getComputedStyle(h).scrollBehavior; }")
        status = resp.status if resp else 0
        c.add("console", "fail" if log["console"] else "pass",
              log["console"] or "no console errors or page errors on load")
        c.add("requests", "fail" if (log["failed"] or log["http_bad"] or status >= 400) else "pass",
              {"httpStatus": status, "failed": log["failed"], "httpErrors": log["http_bad"]} if (log["failed"] or log["http_bad"] or status >= 400) else f"HTTP {status}; no failed requests")

        doc = page.evaluate(DOCUMENT_JS)
        doc_problems = []
        if not doc["lang"]: doc_problems.append("missing <html lang>")
        if not doc["title"].strip(): doc_problems.append("empty <title>")
        if not doc["metaDescription"].strip(): doc_problems.append("missing meta description")
        if len(doc["h1"]) != 1: doc_problems.append(f"{len(doc['h1'])} h1 elements")
        doc_problems += [f"heading jump {j}" for j in doc["headingJumps"]]
        doc_problems += [f"duplicate id #{i}" for i in doc["duplicateIds"]]
        if not doc["skipLink"]: doc_problems.append("no skip link (first in-page link before main content)")
        c.add("document", "fail" if doc_problems else "pass", doc_problems or {"title": doc["title"][:70], "h1": doc["h1"][0][:70], "headings": doc["headingCount"], "skipLink": doc["skipLink"]})
        c.data["document"] = doc

        lab = page.evaluate(LABELS_JS)
        lab_problems = []
        if lab["namelessControls"]: lab_problems.append({"unnamedControls": lab["namelessControls"]})
        if lab["unlabeledFields"]: lab_problems.append({"unlabeledFields": lab["unlabeledFields"]})
        if lab["imagesWithoutAlt"]: lab_problems.append({"imagesWithoutAlt": lab["imagesWithoutAlt"]})
        c.add("labels", "fail" if lab_problems else "pass",
              lab_problems or f"{lab['controls']} links/buttons named, {lab['fields']} fields labelled, {lab['images']} images with alt")
        c.data["labels"] = lab

        con = page.evaluate(CONTRAST_JS)
        issues = con["issues"]
        hard = [i for i in issues if not i["bgImage"]]
        c.add("contrast", "fail" if hard else ("warn" if issues else "pass"),
              {"sampledTextNodes": con["sampled"], "issues": issues[: args.max_contrast],
               "note": "bgImage=true entries need a manual check"} if issues else f"{con['sampled']} text nodes sampled; none below WCAG AA thresholds")
        c.data["contrast"] = con

        # Keyboard: first ten Tab stops
        page.evaluate("() => { window.scrollTo(0, 0); document.body.focus && document.body.focus(); }")
        stops = []
        for _ in range(10):
            page.keyboard.press("Tab")
            info = page.evaluate(FOCUS_INFO_JS)
            if info:
                stops.append(info)
        no_ring = [s for s in stops if not s["visibleIndicator"]]
        c.add("keyboard", "fail" if (not stops or no_ring) else "pass",
              {"stops": stops, "withoutVisibleIndicator": no_ring} if (not stops or no_ring) else f"{len(stops)} tab stops observed; all show an outline or shadow")
        c.data["keyboard"] = stops

        # Canvas drawing
        cv = canvas_shot(page, args.shots, "desktop.png")
        c.add("canvas", "pass" if (cv.get("present") and not cv.get("flat")) else "warn" if not cv.get("present") else "fail",
              cv if cv.get("present") else "no visible canvas on the desktop page (webgl_canvas_expected may be false for DOM-only pages)")
        c.data["canvas"] = cv

        # Overflow desktop
        ov = page.evaluate("() => ({ scrollW: document.documentElement.scrollWidth, clientW: document.documentElement.clientWidth })")
        c.add("overflow_desktop", "fail" if ov["scrollW"] > ov["clientW"] + 1 else "pass", ov)
        c.data["overflow_desktop"] = ov

        # Lab vitals
        vit = page.evaluate(VITALS_READ_JS)
        v_problems = []
        if vit["lcpMs"] > 2500: v_problems.append(f"LCP {vit['lcpMs']} ms > 2500 ms")
        if vit["cls"] > 0.1: v_problems.append(f"CLS {vit['cls']} > 0.1")
        if vit["transferKiB"] > 5000: v_problems.append(f"transfer {vit['transferKiB']} KiB > 5000 KiB")
        c.add("vitals", "fail" if v_problems else "pass",
              {"observed": vit, "flags": v_problems, "note": "lab values from one headless software-GL run; not field data, INP not measured"})
        c.data["vitals"] = vit
        ctx.close()

        # ---------- Mobile pass ----------
        ctx, page, clog = c.new_page(browser, viewport=MOBILE, is_mobile=True, has_touch=True, device_scale_factor=2)
        page.goto(args.url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(args.wait)
        if args.shots:
            page.screenshot(path=str(Path(args.shots) / "mobile.png"), timeout=90000)
        mov = page.evaluate("() => ({ scrollW: document.documentElement.scrollWidth, clientW: document.documentElement.clientWidth })")
        c.add("overflow_mobile", "fail" if mov["scrollW"] > mov["clientW"] + 1 else "pass", mov)
        tap = page.evaluate(TAP_JS)
        c.add("tap_targets", "warn" if tap["small"] else "pass",
              {"tested": tap["tested"], "inlineLinksSkipped": tap["inlineLinksSkipped"], "uaControlsSkipped": tap["uaControlsSkipped"], "smallerThan24px": tap["small"],
               "note": "checkbox/radio measured by their label; WCAG 2.2 SC 2.5.8 allows an exception when 24px circles around targets do not overlap"} if tap["small"] else f"{tap['tested']} targets measured; none under 24x24 CSS px ({tap['inlineLinksSkipped']} inline links and {tap['uaControlsSkipped']} range sliders skipped)")
        c.data["mobile"] = {"overflow": mov, "tap": tap, "console": clog["console"], "failed": clog["failed"]}
        ctx.close()

        # ---------- Reduced motion ----------
        ctx, page, rlog = c.new_page(browser, reduced_motion="reduce")
        rerr = None
        try:
            page.goto(args.url, wait_until="networkidle", timeout=60000)
            page.wait_for_timeout(args.wait)
            running = page.evaluate("() => document.getAnimations().filter(a => a.playState === 'running').length")
            if args.shots:
                page.screenshot(path=str(Path(args.shots) / "reduced-motion.png"), timeout=90000)
        except Exception as e:  # noqa: BLE001
            rerr, running = str(e)[:200], None
        c.add("reduced_motion", "fail" if (rerr or rlog["console"] or rlog["failed"]) else "pass",
              {"error": rerr, "console": rlog["console"], "failed": rlog["failed"], "runningCssOrWebAnimations": running,
               "note": "a clean load does not prove rAF or WebGL motion stopped; check the screenshot and the code"})
        c.data["reduced_motion"] = {"running": running, "console": rlog["console"], "failed": rlog["failed"]}
        ctx.close()

        # ---------- JavaScript disabled ----------
        ctx = browser.new_context(viewport=DESKTOP, java_script_enabled=False)
        page = ctx.new_page()
        try:
            page.goto(args.url, wait_until="load", timeout=60000)
            page.wait_for_timeout(400)
            # With page JavaScript disabled, Playwright evaluate/inner_text may not run.
            # page.content() and screenshots use browser protocol calls and still work.
            html = page.content()
            h1_match = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
            h1_text = re.sub(r"<[^>]+>", " ", h1_match.group(1)).strip() if h1_match else ""
            h1_text = re.sub(r"\s+", " ", h1_text)
            visible = re.sub(r"<(script|style|noscript|template)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
            visible = re.sub(r"<!--.*?-->", " ", visible, flags=re.S)
            visible = re.sub(r"<[^>]+>", " ", visible)
            words = len(re.sub(r"\s+", " ", visible).split())
            noscript = len(re.findall(r"<noscript[^>]*>", html, re.I))
            h1_visible = bool(h1_text)
            if args.shots:
                page.screenshot(path=str(Path(args.shots) / "no-javascript.png"), timeout=60000)
            ok = h1_visible and words >= 50
            c.add("no_javascript", "pass" if ok else "fail",
                  {"h1Visible": h1_visible, "h1": h1_text[:70], "visibleWords": words, "noscriptElements": noscript})
            c.data["no_javascript"] = {"h1Visible": h1_visible, "words": words}
        except Exception as e:  # noqa: BLE001
            c.add("no_javascript", "fail", f"page with JavaScript disabled failed to render: {str(e)[:200]}")
        ctx.close()

        browser.close()

    result["data"] = c.data
    summary = {s: sum(1 for x in c.checks if x["status"] == s) for s in ("pass", "fail", "warn")}
    result["summary"] = summary
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nSUMMARY: {summary['pass']} pass, {summary['fail']} fail, {summary['warn']} warn -> {args.out}")
    return 2 if summary["fail"] else 0


if __name__ == "__main__":
    sys.exit(main())
