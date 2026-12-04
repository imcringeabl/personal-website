"""Shared fixtures: build the site once, serve public/ on a free port, one Chromium per session."""
from __future__ import annotations

import functools
import http.server
import json
import subprocess
import sys
import threading
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
CONTENT = ROOT / "content"
TESTS = Path(__file__).resolve().parent
AXE_JS = TESTS / "node_modules" / "axe-core" / "axe.min.js"
SCREENSHOTS = TESTS / "screenshots"


def _load(name: str) -> dict:
    return json.loads((CONTENT / name).read_text(encoding="utf-8"))


SITE = _load("site.json")
LANGS = [l["code"] for l in SITE["languages"]]
LABELS = {l["code"]: l["label"] for l in SITE["languages"]}
PAGES = SITE["pages"]
TEXT = {code: _load(f"{code}.json") for code in LANGS}
# The 21 language pages as URL paths, plus the root chooser (the "22 generated pages" of NFR-03).
LANG_PAGES = [f"/{code}/{p['file']}" for code in LANGS for p in PAGES]
ALL_PAGES = LANG_PAGES + ["/index.html"]


class _Handler(http.server.SimpleHTTPRequestHandler):
    """Static handler that, like Apache's `ErrorDocument 404 /404.html`, serves the custom 404 page."""

    def log_message(self, *args):  # keep pytest output clean
        pass

    def send_error(self, code, message=None, explain=None):
        page = PUBLIC / "404.html"
        if code == 404 and page.exists():
            body = page.read_bytes()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)
            return
        super().send_error(code, message, explain)


@pytest.fixture(scope="session")
def built_site() -> Path:
    result = subprocess.run([sys.executable, "build.py"], cwd=ROOT, capture_output=True, text=True)
    assert result.returncode == 0, f"build.py failed:\n{result.stdout}\n{result.stderr}"
    return PUBLIC


@pytest.fixture(scope="session")
def base_url(built_site) -> str:
    handler = functools.partial(_Handler, directory=str(built_site))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()
    server.server_close()
    thread.join(timeout=5)


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--no-sandbox"])
        yield b
        b.close()


@pytest.fixture
def new_page(browser):
    """Factory: new_page(width=1280, height=800, **context_options) -> Page; contexts closed after the test."""
    contexts = []

    def make(width: int = 1280, height: int = 800, **opts):
        ctx = browser.new_context(viewport={"width": width, "height": height}, **opts)
        contexts.append(ctx)
        return ctx.new_page()

    yield make
    for ctx in contexts:
        ctx.close()
