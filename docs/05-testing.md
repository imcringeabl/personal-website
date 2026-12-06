# 05 — Testing, security and quality (T6)

## 1. Strategy

| Level | Tool | Where | What |
|---|---|---|---|
| Automated acceptance tests | pytest + Playwright (Chromium) | local build served by `http.server` | AC-01…AC-15, NFR-02/04/05/06/08, broken links |
| Automated accessibility | axe-core 4.14.1 injected by Playwright | every generated page | WCAG 2.1 A/AA rules, critical + serious = fail |
| Build check | `build.py` key checker | every build | missing / empty / wrong-length translations |
| Deployed-site checks | Playwright (AC-11) + built-in browser checks | `https://<subdomain>` | HTTPS redirect, headers, UTF-8, every language, assets, 404, mobile |
| Manual user test | checklist `docs/manual-user-test-checklist.md` | phone + computer | 10 tasks done by another person — 10/10 passed (docs/07 §4) |
| Code review | AI agent (E6) + author verification | repository | requirements, security, accessibility, maintainability (docs/06) |

Command: `python3 -m pytest -q tests` → raw results in `docs/test-results/junit.xml` and `summary.txt`.
Latest local run: **121 passed, 1 skipped** (AC-11 is skipped locally because it needs `SITE_URL`; it is executed against the deployed site — see §3).

## 2. Requirements traceability (acceptance criterion → test → result)

| AC | Requirement(s) | Test (tests/test_site.py) | Cases | Result |
|---|---|---|---|---|
| AC-01 | FR-02, FR-11 | `test_ac01_fr11_navigation_education_and_current_page` | 3 (per language; clicks Education from all 7 pages) | ✅ Pass |
| AC-02 | FR-09, NFR-02, NFR-08 | `test_ac02_switch_language_keeps_page` | 1 (42 switches: 7 pages × 6 directions) | ✅ Pass |
| AC-03a | FR-10 | `test_ac03a_root_redirect_by_browser_language` | 4 (ru, kk, en, de→en) | ✅ Pass |
| AC-03b | FR-10 | `test_ac03b_root_redirect_uses_saved_choice` | 1 | ✅ Pass |
| AC-03 (no JS) | FR-10 | `test_ac03_root_without_javascript_shows_three_links` | 1 | ✅ Pass |
| AC-04 | FR-04 | `test_ac04_projects_and_external_links` | 3 | ✅ Pass |
| AC-05 | NFR-01, FR-01 | `test_ac05_mobile_360_menu_and_no_horizontal_scroll` | 23 (all pages + 404) | ✅ Pass |
| AC-06 | FR-08 | `test_ac06_form_validation_in_current_language` | 3 | ✅ Pass |
| AC-07 | FR-08, NFR-05 | `test_ac07_mailto_is_encoded` | 3 | ✅ Pass |
| AC-08 | NFR-03 | `test_ac08_accessibility_axe_h1_alt_skip_link` | 23 | ✅ Pass (2 failed in first run → fixed, D-01) |
| AC-09 | NFR-04 | `test_ac09_privacy_scan_of_built_site` | 1 (23 files + photo) | ✅ Pass |
| AC-10 | FR-12 | `test_ac10_404_page` | 1 | ✅ Pass |
| AC-11 | NFR-05, NFR-09 | `test_ac11_https_redirect_and_security_headers` | 1 (deployed site) | see §3 |
| AC-12 | FR-01, FR-03, FR-05, FR-06 | `test_ac12_learning_life_plans_content` | 3 | ✅ Pass |
| AC-13 | NFR-01 | `test_ac13_desktop_1920_layout` | 22 | ✅ Pass |
| AC-14 | NFR-04, NFR-06 | `test_ac14_same_origin_and_page_weight` | 23 | ✅ Pass |
| AC-15 | NFR-07 | `test_ac15_build_fails_on_missing_kk_key` | 1 | ✅ Pass |
| — | NFR-02, NFR-08 | `test_nfr02_nfr08_lang_charset_hreflang_unique_titles` | 1 | ✅ Pass |
| — | link integrity | `test_internal_links_resolve` | 1 | ✅ Pass |
| — | evidence | `test_screenshots_home` | 3 (6 screenshots) | ✅ Pass |

Required test areas from the brief: navigation (AC-01), three-language switching (AC-02, AC-03), responsive layouts (AC-05, AC-13), links (AC-04, internal links), forms (AC-06, AC-07), accessibility (AC-08), browser compatibility (§3: Chromium automated, plus manual on other browsers), error handling (AC-10, AC-15, form errors), deployed-site checks (§3). **20 test functions / 122 executed cases ≥ 12 required.**

## 3. Deployed-site checks

See `docs/07-launch-reflection.md` §3 for the results on the live URL (HTTPS redirect, headers, Kazakh/Cyrillic characters, every language, assets, 404, mobile layout, browser compatibility).

## 4. Defects found and corrected

| ID | Found by | Defect | Fix | Commit |
|---|---|---|---|---|
| D-01 | Automated test AC-08 (E3) | Root chooser and 404 page had no skip link — first Tab stop was a content link | Trilingual skip link + `tabindex="-1"` on `<main>` (E4) | `fix: skip link on root and 404 pages` |
| D-02 | Test author (E3) | Home page titles did not follow NFR-02 "Page — Name" pattern | Titles "Home/Главная/Басты бет — Name" | same commit |
| D-03 | Test author (E3) | `.htaccess` headers differed from NFR-05 text | Requirement aligned to the stricter headers (E4 decision, verified by author) | same commit |
| D-04 | Test (E4) | Test for 404 rejected the valid `#main` skip link (test bug) | Test accepts same-page fragments that exist | same commit |
| D-05 | Agentic review R-01 | Student ID written in plain text in the privacy test and AI evidence — would be published on GitHub | SHA-256 comparison in test, redaction in evidence, git history rewritten before first push | `fix: apply agentic review E6` |
| D-06 | Agentic review R-02 | Fresh clone could not run tests (Pillow, axe-core not declared) | `requirements.txt` + `tests/package.json` + lock file | same |
| D-07 | Agentic review R-08 | Switcher links were announced as "ҚАЗ/РУС/ENG" abbreviations | Visible label `aria-hidden`, full language name for screen readers | same |
| D-08 | Agentic review R-13 | Line breaks in mailto body were LF only | CRLF per RFC 6068; AC-07 expectation updated | same |
| D-09 | Author review of AI content | Kazakh terms (болжам/гипотеза, таңдама/іріктеме), "no cookies" claim not true on InfinityFree | Text corrected in kk/ru/en | `fix(content): author review` |
| D-10 | Deployed-site check | `/` showed the host's old welcome page from the browser cache of a pre-launch visit | Server already correct (`Cache-Control: no-cache` on HTML); documented as hosting limitation | — |
| — | Manual user test (06.12.2026) | No defects: 10/10 tasks passed on phone and computer (docs/07 §4); suggestion to polish Kazakh wording → backlog B-13 | — | — |

## 5. Security and dependability review

| Area | Status | Evidence |
|---|---|---|
| HTTPS | `.htaccess` 301 redirect (InfinityFree-recommended `X-Forwarded-Proto` + `HTTPS` conditions); free SSL certificate on the subdomain; HSTS 300 s at launch | AC-11 on live site |
| Security headers | CSP `default-src 'self'` (no inline scripts/styles possible), nosniff, `X-Frame-Options: DENY` + `frame-ancestors 'none'`, Referrer-Policy, Permissions-Policy | AC-11, `src/.htaccess` |
| Input validation | Name/e-mail/message required, e-mail pattern, whitespace-only rejected; output only via `encodeURIComponent` into `mailto:`; DOM updated only with `textContent` (no `innerHTML`) | AC-06, AC-07, review E6 "no issue" list |
| Open redirect | Root redirect only to a whitelisted language code | review E6 |
| Secret handling | No secrets exist (no backend, no API keys, no SMTP); `.gitignore` blocks `.env`/FTP configs; hosting/FTP passwords are never written in the repo, report or demo file | `git grep` check (docs/04 §4) |
| Authentication | Not used (exclusion E-01) — no private content | docs/01 |
| Graceful failure | Works without JavaScript (plain links on root, `mailto:` fallback link); `localStorage` errors caught; custom 404; build stops with a clear message on bad content | AC-03 no-JS, AC-10, AC-15 |
| Privacy | No trackers/CDNs, same-origin requests only, photo without EXIF, hashed ID check | AC-09, AC-14 |
| Backup of source | GitHub repository + release tag `v1.0`; `deploy` branch = exact live files; local copy | docs/07 |
