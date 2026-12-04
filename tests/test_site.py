"""Automated acceptance tests for the personal website (AC-01 ... AC-15, NFR-02/04/05/08).

Run:  pytest -q tests
Needs: playwright (chromium), axe-core in tests/node_modules (npm install axe-core).
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

import pytest
from PIL import Image

from conftest import (ALL_PAGES, AXE_JS, LABELS, LANG_PAGES, LANGS, PAGES, PUBLIC, ROOT,
                      SCREENSHOTS, SITE, TEXT)

GITHUB = SITE["contact"]["github"]
EMAIL = SITE["contact"]["email"]
NAV_FILES = [p["file"] for p in PAGES]
# Switcher links show ҚАЗ/РУС/ENG but their accessible name is the full language name (review R-08).
LANG_NAMES = {l["code"]: l["name"] for l in SITE["languages"]}
STUDENT_ID_SHA256 = "9c3ae512e4df497f78a07c073712beb8bd9382969c7f40266d9d47f78164bd16"  # sha256(lower-case student ID)


# ------------------------------------------------------------------ helpers
class _Collector(HTMLParser):
    """Collects every start tag with its attributes, the <title> text and the visible text."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags: list[tuple[str, dict]] = []
        self.title = ""
        self.text: list[str] = []
        self._in_title = False
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        if tag == "title":
            self._in_title = True
        if tag in ("script", "style"):
            self._skip += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag in ("script", "style"):
            self._skip -= 1

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if not self._skip:
            self.text.append(data)


def parse(path: Path) -> _Collector:
    c = _Collector()
    c.feed(path.read_text(encoding="utf-8"))
    return c


def built_html_files() -> list[Path]:
    return sorted(PUBLIC.rglob("*.html"))


def goto(page, base_url: str, path: str):
    """Open a page. The root chooser redirects via main.js, so for "/index.html" main.js is blocked
    and the chooser itself (what no-JS visitors see) is tested instead of the redirect target."""
    if path == "/index.html":
        page.route("**/assets/js/main.js*", lambda route: route.abort())
    return page.goto(base_url + path)


def no_horizontal_scroll(page) -> bool:
    return page.evaluate(
        "() => document.documentElement.scrollWidth <= window.innerWidth"
        " && document.body.scrollWidth <= window.innerWidth"
    )


# ------------------------------------------------------------------ AC-01 / FR-11
@pytest.mark.parametrize("lang", LANGS)
def test_ac01_fr11_navigation_education_and_current_page(built_site, base_url, new_page, lang):
    t = TEXT[lang]
    edu = t["pages"]["education"]
    page = new_page(1280, 800)
    for p in PAGES:
        page.goto(f"{base_url}/{lang}/{p['file']}")
        nav = page.locator("#site-nav a")
        # FR-11: same 7 links on every page, current one marked.
        assert nav.count() == 7, p["file"]
        assert [nav.nth(i).get_attribute("href") for i in range(7)] == NAV_FILES
        assert [nav.nth(i).inner_text().strip() for i in range(7)] == [t["nav"][x["nav"]] for x in PAGES]
        current = page.locator('#site-nav a[aria-current="page"]')
        assert current.count() == 1 and current.get_attribute("href") == p["file"]
        # AC-01: clicking "Education" opens Education with the required facts.
        page.locator("#site-nav").get_by_role("link", name=t["nav"]["education"], exact=True).click()
        page.wait_for_url(f"**/{lang}/education.html")
        main = page.locator("main").inner_text()
        for fact in [edu["uni_name"], edu["school_name"], edu["school_city"]] + [r["value"] for r in edu["uni_rows"][:2]]:
            assert fact in main, f"{fact!r} missing on {lang}/education.html"
        assert page.locator('#site-nav a[aria-current="page"]').get_attribute("href") == "education.html"
    if lang == "en":  # literal check of AC-01 wording
        main = page.locator("main").inner_text()
        for fact in ["KBTU", "Information Systems", "3rd year", "School-gymnasium No. 200", "Almaty"]:
            assert fact in main


# ------------------------------------------------------------------ AC-02 / FR-09
def test_ac02_switch_language_keeps_page(built_site, base_url, new_page):
    page = new_page(1280, 800)
    for src in LANGS:
        for p in PAGES:
            for dst in LANGS:
                if dst == src:
                    continue
                page.goto(f"{base_url}/{src}/{p['file']}")
                page.locator(".lang-switch").get_by_role("link", name=LANG_NAMES[dst], exact=True).click()
                page.wait_for_url(f"**/{dst}/{p['file']}")
                assert page.evaluate("document.documentElement.lang") == dst
                assert page.title() == TEXT[dst]["pages"][p["slug"]]["title"]
                assert page.locator('.lang-switch a[aria-current="true"]').get_attribute("data-lang") == dst
    # Literal AC-02 scenario.
    page.goto(f"{base_url}/en/projects.html")
    page.locator(".lang-switch").get_by_text("ҚАЗ", exact=True).click()  # visible label
    page.wait_for_url("**/kk/projects.html")
    assert page.evaluate("document.documentElement.lang") == "kk"
    assert page.title() == TEXT["kk"]["pages"]["projects"]["title"]


# ------------------------------------------------------------------ AC-03 / FR-10
def _lang_of(url: str) -> str:
    return urllib.parse.urlparse(url).path.split("/")[1]


@pytest.mark.parametrize("locale,expected", [("ru-RU", "ru"), ("kk-KZ", "kk"), ("en-US", "en"), ("de-DE", "en")])
def test_ac03a_root_redirect_by_browser_language(built_site, base_url, new_page, locale, expected):
    page = new_page(1280, 800, locale=locale)
    page.goto(f"{base_url}/")
    page.wait_for_url(re.compile(rf"/{expected}/(index\.html)?$"))
    assert _lang_of(page.url) == expected


def test_ac03b_root_redirect_uses_saved_choice(built_site, base_url, new_page):
    page = new_page(1280, 800, locale="ru-RU")
    page.goto(f"{base_url}/ru/projects.html")
    page.locator(".lang-switch").get_by_role("link", name=LANG_NAMES["en"], exact=True).click()
    page.wait_for_url("**/en/projects.html")
    page.goto(f"{base_url}/")
    page.wait_for_url(re.compile(r"/en/(index\.html)?$"))
    assert _lang_of(page.url) == "en"


def test_ac03_root_without_javascript_shows_three_links(built_site, base_url, new_page):
    page = new_page(1280, 800, java_script_enabled=False, locale="ru-RU")
    page.goto(f"{base_url}/")
    assert urllib.parse.urlparse(page.url).path in ("/", "/index.html")
    hrefs = page.locator("main a").evaluate_all("els => els.map(e => e.getAttribute('href'))")
    assert hrefs == [f"{c}/index.html" for c in LANGS]


# ------------------------------------------------------------------ AC-04 / FR-04
@pytest.mark.parametrize("lang", LANGS)
def test_ac04_projects_and_external_links(built_site, base_url, new_page, lang):
    page = new_page(1280, 800)
    page.goto(f"{base_url}/{lang}/projects.html")
    projects = page.locator("article.project")
    assert projects.count() >= 4
    for i in range(projects.count()):
        art = projects.nth(i)
        assert art.locator("h2").inner_text().strip(), f"project {i} has no name"
        assert art.locator(":scope > p:not(.kicker)").first.inner_text().strip(), f"project {i} has no description"
        assert art.locator(".project-meta dd").nth(0).locator("li").count() >= 1, f"project {i} has no stack"
        assert art.locator(".project-meta dd").nth(1).inner_text().strip(), f"project {i} has no role"
    assert page.locator(f'a[href="{GITHUB}"]').count() >= 1
    # Every external link on every built page may point only to the GitHub profile.
    for f in built_html_files():
        for tag, attrs in parse(f).tags:
            href = attrs.get("href") or ""
            if tag == "a" and re.match(r"^(https?:)?//", href):
                assert href.rstrip("/") == GITHUB, f"{f.relative_to(PUBLIC)}: external link {href}"


# ------------------------------------------------------------------ AC-12 / FR-03, FR-05, FR-06 (added by the author)
@pytest.mark.parametrize("lang", LANGS)
def test_ac12_learning_life_plans_content(built_site, base_url, new_page, lang):
    page = new_page(1280, 800)
    page.goto(f"{base_url}/{lang}/learning.html")
    done = page.locator("#completed-title + ul > li")
    assert done.count() == 3, "Learning must list the 3 completed subjects"
    for i in range(3):
        text = done.nth(i).locator("p").inner_text().strip()
        assert text and len(text.split()) <= 40, f"subject {i}: description missing or > 40 words"
    page.goto(f"{base_url}/{lang}/life.html")
    assert page.locator("#interests-title + ul > li").count() >= 2
    assert page.locator("#hobbies-title + ul > li").count() >= 3
    assert page.locator("#activities-title + ul > li").count() >= 2
    page.goto(f"{base_url}/{lang}/plans.html")
    assert page.locator("ol.plans > li").count() >= 2
    page.goto(f"{base_url}/{lang}/index.html")
    intro = " ".join(page.locator(".hero p:not(.kicker):not(.facts)").all_inner_texts())
    assert intro.strip() and len(intro.split()) <= 60, "home introduction missing or > 60 words (FR-01)"


# ------------------------------------------------------------------ AC-05 / NFR-01 / FR-01
@pytest.mark.parametrize("path", ALL_PAGES + ["/404.html"])
def test_ac05_mobile_360_menu_and_no_horizontal_scroll(built_site, base_url, new_page, path):
    page = new_page(360, 740)
    goto(page, base_url, path)
    assert no_horizontal_scroll(page), f"horizontal scroll at 360px on {path}"
    if path not in LANG_PAGES:
        return  # root chooser / 404 have no header navigation
    # FR-01: language selector visible without scrolling.
    for code in LANGS:
        box = page.locator(f'.lang-switch a[data-lang="{code}"]').bounding_box()
        assert box and box["y"] + box["height"] <= 740 and box["x"] + box["width"] <= 360
    button = page.locator(".menu-toggle")
    nav = page.locator("#site-nav")
    assert button.is_visible()
    assert button.get_attribute("aria-expanded") == "false"
    assert not nav.is_visible()
    button.click()
    assert button.get_attribute("aria-expanded") == "true"
    assert nav.is_visible()
    assert page.locator("#site-nav a").nth(6).is_visible()
    assert no_horizontal_scroll(page)
    button.click()
    assert button.get_attribute("aria-expanded") == "false"
    assert not nav.is_visible()


# ------------------------------------------------------------------ AC-13 / NFR-01
@pytest.mark.parametrize("path", ALL_PAGES)
def test_ac13_desktop_1920_layout(built_site, base_url, new_page, path):
    page = new_page(1920, 1080)
    goto(page, base_url, path)
    assert no_horizontal_scroll(page), f"horizontal scroll at 1920px on {path}"
    if path not in LANG_PAGES:
        return
    assert not page.locator(".menu-toggle").is_visible()
    links = page.locator("#site-nav a")
    assert links.count() == 7
    for i in range(7):
        assert links.nth(i).is_visible()
    # Readable content width: no main content block stretches to the full 1920 px.
    widest = page.evaluate(
        "() => Math.max(...Array.from(document.querySelectorAll('main > *'))"
        ".map(e => e.getBoundingClientRect().width))"
    )
    assert widest <= 1400, f"content is {widest}px wide on {path}"


# ------------------------------------------------------------------ AC-06 / FR-08
@pytest.mark.parametrize("lang", LANGS)
def test_ac06_form_validation_in_current_language(built_site, base_url, new_page, lang):
    err = TEXT[lang]["pages"]["contact"]["form"]["errors"]
    send = TEXT[lang]["pages"]["contact"]["form"]["send"]
    page = new_page(1280, 900)
    page.goto(f"{base_url}/{lang}/contact.html")
    submit = page.get_by_role("button", name=send, exact=True)

    # 1) everything empty
    submit.click()
    for field, key in [("name", "name_required"), ("email", "email_required"), ("message", "message_required")]:
        assert page.locator(f"#cf-{field}-error").inner_text().strip() == err[key]
        assert page.locator(f"#cf-{field}").get_attribute("aria-invalid") == "true"
        # the message is under the field
        f_box = page.locator(f"#cf-{field}").bounding_box()
        e_box = page.locator(f"#cf-{field}-error").bounding_box()
        assert e_box["y"] >= f_box["y"] + f_box["height"] - 1
    assert page.evaluate("document.activeElement.id") == "cf-name"

    # 2) wrong e-mail only
    page.fill("#cf-name", "Test")
    page.fill("#cf-email", "not-an-email@")
    page.fill("#cf-message", "Hello")
    submit.click()
    assert page.locator("#cf-email-error").inner_text().strip() == err["email_invalid"]
    assert page.locator("#cf-email").get_attribute("aria-invalid") == "true"
    assert page.locator("#cf-name").get_attribute("aria-invalid") is None
    assert page.locator("#cf-message").get_attribute("aria-invalid") is None
    assert page.evaluate("document.activeElement.id") == "cf-email"

    # 3) whitespace-only message is treated as empty
    page.fill("#cf-email", "visitor@example.com")
    page.fill("#cf-message", "   ")
    submit.click()
    assert page.locator("#cf-message-error").inner_text().strip() == err["message_required"]
    assert page.evaluate("document.activeElement.id") == "cf-message"


# ------------------------------------------------------------------ AC-07 / NFR-05
@pytest.mark.parametrize("lang", LANGS)
def test_ac07_mailto_is_encoded(built_site, base_url, new_page, lang):
    form = TEXT[lang]["pages"]["contact"]["form"]
    page = new_page(1280, 900)
    page.goto(f"{base_url}/{lang}/contact.html")
    name = "Ann & Bob Ұлы"
    email = "visitor+test@example.com"
    message = "Hi? a=1&b=2 #tag 100%\nСәлем, Қазақстан!"
    page.fill("#cf-name", name)
    page.fill("#cf-email", email)
    page.fill("#cf-message", message)
    with page.expect_request(lambda r: r.url.startswith("mailto:"), timeout=5000) as req:
        page.get_by_role("button", name=form["send"], exact=True).click()
    url = req.value.url
    target, _, query = url[len("mailto:"):].partition("?")
    assert target == EMAIL
    # Only the two parameters; every value is percent-encoded the way encodeURIComponent does it.
    parts = query.split("&")
    assert [p.split("=", 1)[0] for p in parts] == ["subject", "body"]
    values = dict(p.split("=", 1) for p in parts)
    js_encode = lambda s: urllib.parse.quote(s, safe="-_.!~*'()")  # noqa: E731  (encodeURIComponent)
    assert values["subject"] == js_encode(f"{form['subject']} — {name}")
    expected_body = f"{message}\n\n{form['from']}: {name} <{email}>".replace("\n", "\r\n")  # RFC 6068 (review R-13)
    assert values["body"] == js_encode(expected_body)
    for raw in ("&", "#", "?", " ", "\n", "Қ"):
        assert raw not in values["subject"] + values["body"]
    assert page.locator("#form-status").inner_text().strip() == form["status"]


# ------------------------------------------------------------------ AC-08 / NFR-03
@pytest.mark.parametrize("path", ALL_PAGES + ["/404.html"])
def test_ac08_accessibility_axe_h1_alt_skip_link(built_site, base_url, new_page, path):
    assert AXE_JS.exists(), "axe-core missing: run `npm install axe-core` in tests/"
    page = new_page(1280, 800, reduced_motion="reduce")
    goto(page, base_url, path)
    assert urllib.parse.urlparse(page.url).path == path
    assert page.locator("h1").count() == 1, f"{path} must have exactly one h1"
    for img in page.locator("img").all():
        assert img.get_attribute("alt") is not None, f"img without alt on {path}"
    if path in LANG_PAGES:
        lang = path.split("/")[1]
        if path.endswith("/index.html"):
            assert page.locator(".hero-photo img").get_attribute("alt") == TEXT[lang]["pages"]["home"]["photo_alt"]

    page.add_script_tag(path=str(AXE_JS))
    result = page.evaluate("async () => await axe.run(document, {resultTypes: ['violations']})")
    bad = [
        f"{v['id']} ({v['impact']}): {v['help']} -> {[n['target'] for n in v['nodes']][:3]}"
        for v in result["violations"] if v["impact"] in ("critical", "serious")
    ]
    assert not bad, f"axe violations on {path}:\n" + "\n".join(bad)

    # First Tab stop is the visible "Skip to content" link pointing to <main>.
    page.goto(base_url + path)
    page.keyboard.press("Tab")
    focused = page.evaluate(
        "() => { const e = document.activeElement; const r = e.getBoundingClientRect();"
        " return {cls: e.className, href: e.getAttribute('href'), text: e.textContent.trim(),"
        " visible: r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight,"
        " outline: getComputedStyle(e).outlineStyle + ' ' + getComputedStyle(e).outlineWidth}; }"
    )
    assert focused["href"] == "#main" and "skip-link" in (focused["cls"] or ""), f"first Tab stop on {path}: {focused}"
    assert focused["visible"], f"skip link not visible when focused on {path}"
    if path in LANG_PAGES:
        assert focused["text"] == TEXT[path.split("/")[1]]["ui"]["skip"]
    assert page.locator("#main").count() == 1


# ------------------------------------------------------------------ AC-09 / NFR-04
PHONE_RE = re.compile(
    r"(?:tel:)"
    r"|(?:\+?[78][\s\-(]*\d{3}[\s\-)]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2})"  # Kazakhstan formats
    r"|(?:\+\d{1,3}[\s\-(]*\d{2,4}[\s\-)]*\d{2,4}[\s\-]*\d{2,4}[\s\-]*\d{0,4})"  # international
)


def test_ac09_privacy_scan_of_built_site(built_site):
    files = built_html_files()
    assert len(files) == 23
    problems = []
    for f in files:
        raw = f.read_text(encoding="utf-8")
        doc = parse(f)
        text = " ".join(doc.text)
        attr_values = " ".join(v or "" for _, a in doc.tags for k, v in a.items() if k != "href" or not re.search(r"\?v=", v or ""))
        rel = f.relative_to(PUBLIC)
        for m in PHONE_RE.finditer(text + " " + attr_values):
            problems.append(f"{rel}: phone-like text {m.group(0)!r}")
        # R-01: the student ID itself must not be in the public repo, so only its SHA-256 is stored.
        if any(hashlib.sha256(tok.encode()).hexdigest() == STUDENT_ID_SHA256
               for tok in re.findall(r"[0-9a-z]+", raw.lower())):
            problems.append(f"{rel}: student ID")
        if "gmail.com" in raw.lower():
            problems.append(f"{rel}: personal Gmail")
        if re.search(r"\bGPA\b", text, re.I):
            problems.append(f"{rel}: GPA")
        for tag, attrs in doc.tags:
            for key in ("href", "src"):
                url = (attrs.get(key) or "").split("?")[0].split("#")[0].lower()
                if re.search(r"\.(pdf|docx?)$", url):
                    problems.append(f"{rel}: document link {attrs.get(key)}")
    assert not problems, "\n".join(problems)

    # Photo has no EXIF / XMP metadata.
    for photo in PUBLIC.rglob("*.webp"):
        data = photo.read_bytes()
        assert b"EXIF" not in data and b"XMP " not in data, f"{photo.name} has metadata chunks"
        with Image.open(photo) as im:
            assert not dict(im.getexif()), f"{photo.name} has EXIF data"
            assert "exif" not in im.info
        assert photo.stat().st_size <= 60 * 1024, "photo larger than 60 KB (NFR-06)"

    # The Contact page shows a privacy statement in every language.
    for lang in LANGS:
        doc = parse(PUBLIC / lang / "contact.html")
        assert any(t == "section" and a.get("id") == "privacy" for t, a in doc.tags)
        text = " ".join(doc.text)
        for para in TEXT[lang]["pages"]["contact"]["privacy"]:
            assert para in text


# ------------------------------------------------------------------ AC-10 / FR-12
def test_ac10_404_page(built_site, base_url, new_page):
    f = PUBLIC / "404.html"
    assert f.exists()
    doc = parse(f)
    hrefs = [a.get("href") for t, a in doc.tags if t == "a"]
    assert sorted(h for h in hrefs if h.endswith("index.html")) == sorted(f"/{c}/index.html" for c in LANGS)
    for h in hrefs:
        if h.startswith("#"):  # same-page anchor (skip link), checked below
            assert any(a.get("id") == h[1:] for t, a in doc.tags), f"404 anchor {h} has no target"
            continue
        assert (PUBLIC / h.lstrip("/")).is_file(), f"404 link {h} points nowhere"
    text = " ".join(doc.text)
    for c in LANGS:
        for key in ("title", "text", "back"):
            assert TEXT[c]["notfound"][key] in text
    # Assets use root-absolute paths, so the page also works at a deep URL.
    for t, a in doc.tags:
        for key in ("href", "src"):
            v = a.get(key)
            if v and t in ("link", "script", "img"):
                assert v.startswith("/"), f"404 asset {v} is not root-absolute"

    page = new_page(1280, 800)
    resp = page.goto(f"{base_url}/no/such/page-{os.getpid()}.html")
    assert resp.status == 404
    assert page.locator("h1").inner_text().startswith("404")
    for c in LANGS:
        link = page.locator(f'a[href="/{c}/index.html"]')
        assert link.is_visible()
    page.locator('a[href="/kk/index.html"]').click()
    page.wait_for_url("**/kk/index.html")
    assert page.evaluate("document.documentElement.lang") == "kk"


# ------------------------------------------------------------------ AC-11 / NFR-05 (deployed site only)
EXPECTED_CSP = {
    "default-src": "'self'", "script-src": "'self'", "style-src": "'self'", "img-src": "'self'",
    "font-src": "'self'", "connect-src": "'self'",
    "object-src": "'none'", "base-uri": "'self'", "form-action": "'self' mailto:", "frame-ancestors": "'none'",
}


def _check_security_headers(h: dict) -> None:
    h = {k.lower(): v for k, v in h.items()}
    csp = h.get("content-security-policy", "")
    got = {d.split()[0]: " ".join(d.split()[1:]) for d in csp.split(";") if d.strip()}
    for directive, value in EXPECTED_CSP.items():
        assert got.get(directive) == value, f"CSP {directive}: got {got.get(directive)!r}, expected {value!r}"
    assert h.get("x-content-type-options", "").lower() == "nosniff"
    assert h.get("referrer-policy", "").lower() == "strict-origin-when-cross-origin"
    assert h.get("x-frame-options", "").upper() == "DENY"
    assert "max-age=" in h.get("strict-transport-security", ""), "HSTS header missing"
    pp = h.get("permissions-policy", "").replace(" ", "")
    for feature in ("camera=()", "microphone=()", "geolocation=()"):
        assert feature in pp, f"Permissions-Policy lacks {feature}"


@pytest.mark.skipif(not os.environ.get("SITE_URL"), reason="set SITE_URL=https://<deployed site>/ to run AC-11")
def test_ac11_https_redirect_and_security_headers(new_page):
    """Runs against the deployed InfinityFree site. A plain HTTP client only gets the host's JavaScript
    "__test" cookie challenge, so a real browser passes the challenge first (review R-04, corrected),
    then the same cookies are reused for a non-following request to check the 301."""
    site = os.environ["SITE_URL"].rstrip("/") + "/"
    parsed = urllib.parse.urlparse(site)
    http_url = urllib.parse.urlunparse(("http",) + parsed[1:])
    https_url = urllib.parse.urlunparse(("https",) + parsed[1:]) + "en/index.html"

    page = new_page(1280, 800)
    page.goto(https_url, wait_until="networkidle", timeout=60000)   # solves the challenge, sets __test
    resp = page.reload(wait_until="networkidle")
    assert resp is not None and resp.url.startswith("https://")
    _check_security_headers(resp.headers)
    assert page.locator("html").get_attribute("lang") == "en"

    r = page.context.request.get(http_url, max_redirects=0, timeout=30000)
    assert r.status in (301, 302, 307, 308), f"http:// answered {r.status}, expected a redirect"
    assert r.headers.get("location", "").startswith("https://")


# ------------------------------------------------------------------ AC-14 / NFR-04 / NFR-06
@pytest.mark.parametrize("path", ALL_PAGES + ["/404.html"])
def test_ac14_same_origin_and_page_weight(built_site, base_url, browser, path):
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    try:
        page = ctx.new_page()
        responses = []
        requests = []
        page.on("request", lambda r: requests.append(r.url))
        page.on("response", lambda r: responses.append(r))
        page.goto(base_url + path, wait_until="networkidle")
        # scroll to the bottom so lazy content would load too
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(200)
        # the root page redirects; only check the URLs actually requested
        foreign = [u for u in requests if not u.startswith(base_url)]
        assert not foreign, f"cross-origin requests from {path}: {foreign}"
        total = 0
        for r in responses:
            try:
                total += len(r.body())
            except Exception:
                pass
        assert total <= 200 * 1024, f"{path} transfers {total} bytes (> 200 KB)"
        assert ctx.cookies() == [], f"{path} sets cookies: {ctx.cookies()}"
        assert page.evaluate("document.querySelectorAll('script:not([src])').length") == 0, "inline script"
    finally:
        ctx.close()


# ------------------------------------------------------------------ AC-15 / NFR-07
def _copy_repo(tmp_path: Path) -> Path:
    dest = tmp_path / "repo"
    shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns(".git", "public", "node_modules", "tests", "__pycache__", "*.pyc"))
    return dest


def test_ac15_build_fails_on_missing_kk_key(tmp_path):
    import json

    repo = _copy_repo(tmp_path)

    ok = subprocess.run([sys.executable, "build.py"], cwd=repo, capture_output=True, text=True)
    assert ok.returncode == 0, ok.stderr
    pages = sorted((repo / "public").rglob("*.html"))
    assert len(pages) == 23
    assert (repo / "public" / "404.html") in pages
    assert len([p for p in pages if p.name != "404.html"]) == 22

    kk_file = repo / "content" / "kk.json"
    data = json.loads(kk_file.read_text(encoding="utf-8"))
    del data["pages"]["home"]["photo_alt"]
    kk_file.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    bad = subprocess.run([sys.executable, "build.py"], cwd=repo, capture_output=True, text=True)
    assert bad.returncode != 0, "build must fail when kk.json misses a key"
    assert "pages.home.photo_alt" in bad.stderr and "kk.json" in bad.stderr, bad.stderr


# ------------------------------------------------------------------ NFR-02 / NFR-08
def test_nfr02_nfr08_lang_charset_hreflang_unique_titles(built_site):
    titles: dict[str, str] = {}
    for path in ALL_PAGES + ["/404.html"]:
        f = PUBLIC / path.lstrip("/")
        raw = f.read_bytes()
        raw.decode("utf-8")  # must be valid UTF-8
        doc = parse(f)
        html_lang = next(a.get("lang") for t, a in doc.tags if t == "html")
        metas = [a for t, a in doc.tags if t == "meta"]
        assert metas and (metas[0].get("charset") or "").lower() == "utf-8", f"{path}: <meta charset=utf-8> must come first"
        head = raw.decode("utf-8").lower()
        assert head.index("<meta charset") < 1024, f"{path}: charset not in first 1024 bytes"
        assert doc.title.strip(), f"{path}: empty title"
        titles[path] = doc.title.strip()
        if path not in LANG_PAGES:
            assert html_lang in LANGS
            continue
        lang = path.split("/")[1]
        slug = next(p["slug"] for p in PAGES if path.endswith("/" + p["file"]))
        assert html_lang == lang, f"{path}: lang={html_lang!r}"
        assert doc.title.strip() == TEXT[lang]["pages"][slug]["title"]
        assert TEXT[lang]["meta"]["name"] in doc.title, f"{path}: title lacks the name"
        desc = next(a["content"] for a in metas if a.get("name") == "description")
        assert desc == TEXT[lang]["pages"][slug]["description"]
        alts = {a["hreflang"]: a["href"] for t, a in doc.tags if t == "link" and a.get("rel") == "alternate"}
        assert set(alts) == set(LANGS) | {"x-default"}, f"{path}: hreflang {sorted(alts)}"
        for code in LANGS:
            href = alts[code]
            base = SITE.get("base_url", "").rstrip("/")
            if base and href.startswith(base + "/"):  # absolute hreflang once base_url is set (review R-10)
                href = str(PUBLIC) + href[len(base):]
            target = (f.parent / href).resolve()
            assert target == (PUBLIC / code / Path(path).name).resolve(), f"{path}: hreflang {code} -> {alts[code]}"
    dupes = {t for t in titles.values() if list(titles.values()).count(t) > 1}
    assert not dupes, f"duplicate titles: {dupes}"


# ------------------------------------------------------------------ broken internal links
def test_internal_links_resolve(built_site):
    ids_cache: dict[Path, set[str]] = {}

    def ids(p: Path) -> set[str]:
        if p not in ids_cache:
            ids_cache[p] = {a["id"] for _, a in parse(p).tags if a.get("id")}
        return ids_cache[p]

    broken = []
    for f in built_html_files():
        for tag, attrs in parse(f).tags:
            for key in ("href", "src"):
                url = attrs.get(key)
                if url is None:
                    continue
                if re.match(r"^[a-z][a-z0-9+.-]*:", url, re.I) or url.startswith("//"):
                    continue  # mailto:, https:, data: ... (external links checked in AC-04)
                no_frag, _, fragment = url.partition("#")
                path_part = no_frag.split("?")[0]
                if path_part == "":
                    target = f
                elif path_part.startswith("/"):
                    target = PUBLIC / path_part.lstrip("/")
                else:
                    target = (f.parent / path_part).resolve()
                if target.is_dir():
                    target = target / "index.html"
                rel = f.relative_to(PUBLIC)
                if not target.is_file() or PUBLIC.resolve() not in target.resolve().parents:
                    broken.append(f"{rel}: {tag}[{key}]={url}")
                elif fragment and target.suffix == ".html" and fragment not in ids(target):
                    broken.append(f"{rel}: {tag}[{key}]={url} (no #{fragment})")
    assert not broken, "broken internal links:\n" + "\n".join(broken)


# ------------------------------------------------------------------ screenshots (evidence)
@pytest.mark.parametrize("lang", LANGS)
def test_screenshots_home(built_site, base_url, new_page, lang):
    SCREENSHOTS.mkdir(exist_ok=True)
    for width in (360, 1280):
        page = new_page(width, 800, reduced_motion="reduce")
        page.goto(f"{base_url}/{lang}/index.html", wait_until="networkidle")
        out = SCREENSHOTS / f"home-{lang}-{width}.png"
        page.screenshot(path=str(out), full_page=True)
        assert out.stat().st_size > 1000
