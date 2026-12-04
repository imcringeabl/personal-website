Write an automated test suite for my static personal website. Do not change anything outside `tests/` (if you find a bug in the site, report it, do not fix it).

## Context
- Requirements and acceptance criteria AC-01 … AC-15: /home/claude/site/docs/01-requirements.md
- Repository conventions and commands: /home/claude/site/AGENTS.md
- Site source: /home/claude/site (build with `python3 build.py`, output in `public/`)
- Tools available: Python 3.13, pytest, Playwright for Python with Chromium (launch with `args=["--no-sandbox"]`), axe-core can be installed with `npm install axe-core` into /home/claude/site/tests/node_modules (MPL-2.0, test-only).

## What to build
File `tests/test_site.py` (+ `tests/conftest.py`) that:
1. Runs `python3 build.py` once per session, serves `public/` with Python's `http.server` on a free localhost port in a background thread, and closes it at the end.
2. Contains **at least 12 independent tests**, each named after the AC it verifies (e.g. `test_ac02_switch_language_keeps_page`), covering: navigation (AC-01, FR-11), three-language switching (AC-02), root redirect both cases (AC-03a, AC-03b), projects + links (AC-04), mobile 360 px menu + no horizontal scroll on every page (AC-05), desktop 1920 px (AC-13), form validation in every language (AC-06), mailto encoding (AC-07), accessibility with axe-core on all pages + one h1 + alt + skip link first in tab order (AC-08), privacy scan of all built HTML (AC-09: phone-number regex, "[STUDENT-ID REDACTED]", "gmail.com", "GPA", ".pdf"/".doc" links; photo has no EXIF), 404 page (AC-10, check the file and the links), same-origin requests and page weight ≤ 200 KB (AC-14), build failing on a missing kk key (AC-15, use a temporary copy of the repo), `lang` attribute, UTF-8 meta, hreflang and unique titles (NFR-02/NFR-08), broken internal links (every href/src in every page resolves to an existing file).
3. AC-11 (HTTPS redirect + headers) can only run against the deployed site: implement it as a test that is skipped unless the environment variable `SITE_URL` is set, and then checks the 301 to https and the NFR-05 headers using `urllib`.
4. Saves screenshots of the home page at 360 px and 1280 px for each language into `tests/screenshots/`.

Run the suite with `pytest -q tests` and reply with: the full list of tests, the pass/fail result, and for every failure a short diagnosis (site bug vs. test bug). Do not fix site bugs.
