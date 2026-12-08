"""Browser smoke checks for the static Ravensbrew portfolio."""
import os
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
from functools import partial

from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root)))
Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
try:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=os.environ.get("RAVENSBREW_BROWSER_CHANNEL") or None)
        for viewport in [{"width": 1280, "height": 800}, {"width": 390, "height": 844}]:
            page = browser.new_page(viewport=viewport)
            # Verify local behavior independently of external maps, fonts and CDNs.
            page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(base + "/") else route.abort())
            for path in ["index.html", "about.html", "services.html", "contact.html"]:
                response = page.goto(f"{base}/{path}")
                assert response and response.ok, path
                assert page.locator("h1").count() >= 1, path
            page.goto(base + "/services.html")
            products = page.locator("[data-roast]")
            expect(products).to_have_count(6)
            for roast, count in [("light", 2), ("medium", 2), ("dark", 2), ("all", 6)]:
                button = page.locator(f'[data-filter="{roast}"]')
                button.click()
                expect(button).to_have_attribute("aria-pressed", "true")
                expect(page.locator("[data-roast]:visible")).to_have_count(count)
                if roast != "all":
                    expect(page.locator(f'[data-roast="{roast}"]:visible')).to_have_count(count)
            page.goto(base + "/contact.html")
            form = page.locator("#contact-form")
            submit = form.locator('button[type="submit"]')
            submit.click()
            assert not form.evaluate("(element) => element.checkValidity()")
            expect(page.locator("#form-status")).to_be_empty()
            form.locator("#fullName").fill("Demo Visitor")
            form.locator("#email").fill("not-an-email")
            form.locator("#message").fill("Testing the demonstration form.")
            submit.click()
            assert not form.evaluate("(element) => element.checkValidity()")
            form.locator("#email").fill("visitor@example.com")
            before = page.url
            submit.click()
            expect(page.locator("#form-status")).to_contain_text("no information has been sent")
            assert page.url == before
            page.close()
            print(f"Passed: {viewport['width']}px browser checks")
        browser.close()
finally:
    server.shutdown()
    server.server_close()
