"""Capture chapter screenshots for sites/nocturne (desktop + mobile, headless Chromium software WebGL)."""
import functools
import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "screenshots" / "nocturne"
SHOTS.mkdir(parents=True, exist_ok=True)

LAUNCH_ARGS = [
    "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
    "--ignore-gpu-blocklist", "--disable-dev-shm-usage",
]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    handler = functools.partial(Quiet, directory=str(ROOT / "sites" / "nocturne"))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port


def main():
    httpd, port = serve()
    url = f"http://127.0.0.1:{port}/index.html"
    errors = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=LAUNCH_ARGS)

        ctx = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        page = ctx.new_page()
        page.on("console", lambda m: errors.append(m.text[:200]) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)[:200]))
        page.goto(url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(2600)
        for name, section, wait in [
            ("desktop-01-hero.png", None, 0),
            ("desktop-02-work.png", "#work", 2600),
            ("desktop-03-motion.png", "#motion", 2600),
            ("desktop-04-studio.png", "#studio", 2600),
        ]:
            if section:
                page.evaluate("(s) => document.querySelector(s).scrollIntoView({ block: 'start' })", section)
                page.wait_for_timeout(wait)
            page.screenshot(path=str(SHOTS / name), timeout=90000)
            print("shot", name)
        print("desktop chapter:", page.evaluate("document.body.dataset.chapter"), "| accent:", page.evaluate("getComputedStyle(document.body).getPropertyValue('--accent')"))
        ctx.close()

        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        page = ctx.new_page()
        page.on("console", lambda m: errors.append(m.text[:200]) if m.type == "error" else None)
        page.goto(url, wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(2600)
        page.screenshot(path=str(SHOTS / "mobile-01-hero.png"), timeout=90000)
        print("shot mobile-01-hero.png")
        page.evaluate("document.querySelector('#work').scrollIntoView({ block: 'start' })")
        page.wait_for_timeout(1400)
        page.screenshot(path=str(SHOTS / "mobile-02-work.png"), timeout=90000)
        print("shot mobile-02-work.png")
        ctx.close()
        browser.close()
    httpd.shutdown()
    print("errors:", errors)


if __name__ == "__main__":
    main()
