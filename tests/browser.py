"""Optional end-to-end tests. Run python -m tests.browser from the project root."""

import os
import threading
import unittest

from playwright.sync_api import sync_playwright
from waitress import create_server

from app import app


class BrowserChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = create_server(app, host="127.0.0.1", port=0)
        threading.Thread(target=cls.server.run, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.server.effective_port}/"
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
        cls.server.close()

    def setUp(self):
        self.page = self.browser.new_page(reduced_motion="reduce")
        self.page.set_default_timeout(8000)
        self.page.route("https://*.cloudfront.net/**", lambda route: route.abort())
        self.addCleanup(self.page.close)

    def test_correction(self):
        page = self.page
        for width in [320, 390, 768, 965, 1360]:
            with self.subTest(width=width):
                page.set_viewport_size({"width": width, "height": 880})
                page.goto(self.url)
                page.evaluate("document.fonts.ready")
                page.click("#openChecker")
                self.assertTrue(page.is_disabled("#submit"))
                self.assertLessEqual(page.evaluate("document.querySelector('#workspace').scrollWidth"), width)
                page.click("#sample")
                page.click("#submit")
                page.wait_for_selector("#rows tr")
                self.assertLessEqual(page.evaluate("document.querySelector('#workspace').scrollWidth"), width)
                self.assertEqual(page.inner_text('[data-filter="Valid"]'), "Valid (4)")
                page.click('[data-filter="Invalid"]')
                page.click(".problems button")
                selected = page.locator("#input").evaluate(
                    "t=>t.value.slice(t.selectionStart,t.selectionEnd)"
                )
                self.assertEqual(selected, "ABC-12O4")
                page.keyboard.insert_text("ABC-1204")
                page.keyboard.press("Control+Enter")
                page.wait_for_selector("#rows tr")
                self.assertEqual(page.inner_text('[data-filter="Valid"]'), "Valid (5)")

    def test_mobile_menu_and_guide(self):
        p = self.page
        p.set_viewport_size({"width": 390, "height": 620})
        p.goto(self.url)
        self.assertTrue(p.evaluate("Array.from(document.querySelectorAll('video'))"
                                   ".every(v => v.paused && !v.autoplay)"))
        p.click("#burger")
        p.click("#menu summary >> nth=1")
        p.click("#menu summary >> nth=0")
        self.assertEqual(p.locator("details[open]").count(), 1)
        p.click('#menu [data-guide="llpin"]')
        self.assertTrue(p.is_visible("#guide"))
        p.keyboard.press("Escape")
        p.wait_for_selector("#guide", state="hidden")
        p.click("#burger")
        p.click("#menu [data-example]")
        self.assertEqual(len(p.input_value("#input").splitlines()), 5)
        p.click("#back")
        p.click("#burger")
        p.set_viewport_size({"width": 1280, "height": 780})
        p.wait_for_selector("#menu", state="hidden")
        p.wait_for_selector('#burger[aria-expanded="false"]', state="attached")
        p.click("#openChecker")
        self.assertEqual(len(p.input_value("#input").splitlines()), 5)

    def test_intro_cleanup(self):
        p = self.page
        p.emulate_media(reduced_motion="no-preference")
        p.goto(self.url)
        p.wait_for_function("!document.documentElement.classList.contains('intro')")
        self.assertEqual(p.evaluate("document.getAnimations().length"), 0)
        p.click(".btn-top")
        self.assertEqual(len(p.input_value("#input").splitlines()), 5)

    def test_bulk_paste(self):
        page = self.page
        page.goto(self.url)
        page.evaluate("""() => {
          const clip = new DataTransfer();
          clip.setData("text/plain","AAA-1234\\n".repeat(9999)+"ABC-12O4");
          document.dispatchEvent(
            new ClipboardEvent("paste",{clipboardData:clip,cancelable:true}));
        }""")
        page.click("#submit")
        page.wait_for_selector("#rows tr")
        self.assertEqual(page.inner_text('[data-filter="Valid"]'), "Valid (9999)")
        page.click("#next")
        self.assertEqual(page.inner_text("#range"), "51–100 of 10000")
        page.click('[data-filter="Invalid"]')
        self.assertEqual(page.inner_text(".problems button"), "Fix line 10000")
        with page.expect_download() as download:
            page.click("#export")
        self.assertEqual(
            len(download.value.path().read_text(encoding="utf-8-sig").splitlines()), 10001
        )

    def test_safe_text_and_edit(self):
        p = self.page
        p.goto(self.url)
        p.click("#openChecker")
        p.fill("#input", "<img src=x onerror=alert(1)>\n\n  aaa-0001 ")
        p.click("#submit")
        p.wait_for_selector("#rows tr")
        self.assertEqual(p.locator("#rows img").count(), 0)
        self.assertEqual(p.locator("#rows tr").count(), 2)
        p.fill("#input", "   ")
        self.assertTrue(p.is_hidden("#results"))
        self.assertTrue(p.is_disabled("#submit"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
