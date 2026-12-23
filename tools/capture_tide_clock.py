"""Capture screenshots and run browser checks for sites/tide-clock.

Serves the repository over 127.0.0.1, opens the site in Playwright Chromium (software WebGL),
captures desktop and mobile states, and writes screenshots/ and reports/qa-tide-clock.json.
"""
import functools, http.server, json, socketserver, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "screenshots" / "tide-clock"
SHOTS.mkdir(parents=True, exist_ok=True)
(ROOT / "reports").mkdir(exist_ok=True)

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

def serve():
    handler = functools.partial(Quiet, directory=str(ROOT / "sites" / "tide-clock"))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port

LAUNCH_ARGS = [
    "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
    "--ignore-gpu-blocklist", "--disable-dev-shm-usage",
]

def shot(page, name):
    """Pause the render loop while the screenshot is taken, so software GL keeps up."""
    try:
        page.evaluate("window.__qaPause && window.__qaPause()")
        page.wait_for_timeout(120)
        page.screenshot(path=str(SHOTS / name), timeout=90000)
    finally:
        page.evaluate("window.__qaResume && window.__qaResume()")

def canvas_stats(page):
    """Return simple statistics about the rendered canvas pixels."""
    return page.evaluate("""() => {
      const c = document.getElementById('scene');
      if (!c || c.style.display === 'none') return { visible: false };
      const gl = c.getContext('webgl2') || c.getContext('webgl');
      if (!gl) return { visible: true, gl: false };
      const w = gl.drawingBufferWidth, h = gl.drawingBufferHeight;
      const px = new Uint8Array(4 * 64 * 64);
      const xs = [], ys = [];
      for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) { xs.push(Math.floor((i + 0.5) * w / 8)); ys.push(Math.floor((j + 0.5) * h / 8)); }
      // Sample a centred grid using readPixels from the default framebuffer before it is cleared
      let nonEmpty = 0, samples = 0;
      for (const x of xs) for (const y of ys) {
        const p = new Uint8Array(4);
        gl.readPixels(Math.min(x, w - 1), Math.min(y, h - 1), 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, p);
        samples++;
        if (p[3] > 8) nonEmpty++;
      }
      return { visible: true, gl: true, w, h, samples, nonEmpty };
    }""")

def main():
    httpd, port = serve()
    base = f"http://127.0.0.1:{port}/index.html?qa=1"
    result = {"url": base, "desktop": {}, "mobile": {}, "errors": [], "checks": {}}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=LAUNCH_ARGS)

        # ---------- Desktop ----------
        ctx = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        page = ctx.new_page()
        console, failed = [], []
        page.on("console", lambda m: console.append({"type": m.type, "text": m.text}) if m.type in ("error", "warning") else None)
        page.on("pageerror", lambda e: console.append({"type": "pageerror", "text": str(e)}))
        page.on("requestfailed", lambda r: failed.append({"url": r.url, "failure": r.failure}))
        page.goto(base, wait_until="networkidle")
        page.wait_for_timeout(650)
        shot(page, "desktop-01-hero.png")
        result["checks"]["fallback_hidden_on_desktop"] = page.evaluate("document.getElementById('fallback').hidden")
        result["checks"]["h1"] = page.locator("h1").inner_text()

        # Parts chapter
        page.evaluate("document.getElementById('instrument').scrollIntoView({ block: 'start' })")
        page.wait_for_timeout(650)
        shot(page, "desktop-02-parts-dial.png")
        result["checks"]["part_dial_pressed"] = page.locator('.part[data-command-part="dial"]').get_attribute("aria-pressed")
        page.locator('.part[data-command-part="drum"]').click()
        page.wait_for_timeout(650)
        shot(page, "desktop-03-parts-drum.png")
        result["checks"]["part_note_after_drum"] = page.locator("#part-note h3").inner_text()
        page.locator("#explode").check()
        page.wait_for_timeout(650)
        shot(page, "desktop-04-parts-exploded.png")
        result["checks"]["explode_checked"] = page.locator("#explode").is_checked()
        page.locator("#explode").uncheck()

        # Movement chapter
        page.evaluate("document.getElementById('keeping-time').scrollIntoView({ block: 'start' })")
        page.wait_for_timeout(650)
        shot(page, "desktop-05-movement.png")
        page.evaluate("document.getElementById('run').scrollIntoView({ block: 'center' })")
        page.wait_for_timeout(500)
        result["checks"]["run_button_text"] = page.locator("#run").inner_text()
        page.locator('.part[data-command-part="movement"]').click()
        page.wait_for_timeout(650)
        result["checks"]["movement_note"] = page.locator("#part-note h3").inner_text()
        page.locator("#run").click()
        page.wait_for_timeout(300)
        result["checks"]["run_button_after_toggle"] = page.locator("#run").inner_text()

        # Finish chapter
        page.evaluate("document.getElementById('finish').scrollIntoView({ block: 'start' })")
        page.wait_for_timeout(650)
        shot(page, "desktop-06-finish-brass.png")
        page.locator('input[name="finish"][value="steel"]').check()
        page.wait_for_timeout(700)
        shot(page, "desktop-07-finish-steel.png")
        result["checks"]["finish_summary_steel"] = page.locator("#finish-summary").inner_text()
        stored = page.evaluate("localStorage.getItem('orrin-tide-clock-document')")
        result["checks"]["stored_document"] = stored

        # Reload: finish should persist
        page.reload(wait_until="networkidle")
        page.wait_for_timeout(650)
        result["checks"]["finish_after_reload"] = page.locator('input[name="finish"]:checked').get_attribute("value")

        # Record chapter
        page.evaluate("document.getElementById('record').scrollIntoView({ block: 'start' })")
        page.wait_for_timeout(650)
        shot(page, "desktop-08-record-full.png")
        result["checks"]["page_background"] = page.evaluate("getComputedStyle(document.body).backgroundColor")

        # Keyboard path: tab to first part button and activate with Enter
        page.evaluate("document.getElementById('instrument').scrollIntoView({ block: 'start' })")
        page.wait_for_timeout(600)
        page.locator('.part[data-command-part="dial"]').focus()
        page.keyboard.press("Enter")
        page.wait_for_timeout(300)
        result["checks"]["keyboard_part_press"] = page.locator('.part[data-command-part="dial"]').get_attribute("aria-pressed")
        result["checks"]["focus_visible_outline"] = page.evaluate("getComputedStyle(document.activeElement).outlineStyle")

        # Text-only content check with scripting still on: every section has readable content
        result["checks"]["sections"] = page.locator("main section").count()
        result["desktop"]["console"] = console
        result["desktop"]["failed_requests"] = failed
        ctx.close()
        (ROOT / "reports" / "qa-tide-clock.json").write_text(json.dumps(result, indent=2), encoding="utf-8")

        # ---------- Mobile ----------
        mctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1, is_mobile=True, has_touch=True)
        mpage = mctx.new_page()
        mconsole = []
        mpage.on("console", lambda m: mconsole.append({"type": m.type, "text": m.text}) if m.type in ("error", "warning") else None)
        mpage.on("pageerror", lambda e: mconsole.append({"type": "pageerror", "text": str(e)}))
        mpage.goto(base, wait_until="networkidle")
        mpage.wait_for_timeout(650)
        shot(mpage, "mobile-01-hero.png")
        mpage.evaluate("(() => { const m = document.querySelector('main'); m.scrollTop = document.getElementById('instrument').offsetTop; })()")
        mpage.wait_for_timeout(650)
        shot(mpage, "mobile-02-parts.png")
        mpage.evaluate("(() => { const m = document.querySelector('main'); m.scrollTop = document.getElementById('finish').offsetTop; })()")
        mpage.wait_for_timeout(650)
        shot(mpage, "mobile-03-finish.png")
        result["mobile"]["horizontal_overflow"] = mpage.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1")
        result["mobile"]["console"] = mconsole
        mctx.close()
        (ROOT / "reports" / "qa-tide-clock.json").write_text(json.dumps(result, indent=2), encoding="utf-8")

        # ---------- Reduced motion ----------
        rctx = browser.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
        rpage = rctx.new_page()
        rpage.goto(base, wait_until="networkidle")
        rpage.wait_for_timeout(650)
        rpage.evaluate("document.getElementById('keeping-time').scrollIntoView({ block: 'start' })")
        rpage.wait_for_timeout(650)
        result["checks"]["reduced_motion_run_button"] = rpage.locator("#run").inner_text()
        shot(rpage, "desktop-09-reduced-motion.png")
        rctx.close()

        # ---------- No JavaScript ----------
        nctx = browser.new_context(viewport={"width": 1440, "height": 900}, java_script_enabled=False)
        npage = nctx.new_page()
        npage.goto(base, wait_until="load")
        npage.wait_for_timeout(400)
        result["checks"]["nojs_h1_visible"] = npage.locator("h1").is_visible()
        result["checks"]["nojs_noscript_text"] = npage.locator(".noscript-note").inner_text()
        npage.screenshot(path=str(SHOTS / "desktop-10-no-javascript.png"), timeout=90000)
        nctx.close()

        browser.close()
    httpd.shutdown()

    (ROOT / "reports" / "qa-tide-clock.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
