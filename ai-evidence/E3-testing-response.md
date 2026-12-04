I wrote the test suite. `pytest -q tests` gives **116 passed, 2 failed, 1 skipped** in about 60 s. Both failures come from the same site bug: the root chooser page and the 404 page have no skip link. Nothing outside `tests/` was changed by me.

**Files**
- `/home/claude/site/tests/conftest.py` builds the site once per session and serves `public/` with `http.server` on a free port in a background thread, shutting it down at the end. Its handler serves `404.html` with status 404 for missing paths, the way Apache's `ErrorDocument` does. It also launches one Chromium per session with `--no-sandbox`.
- `/home/claude/site/tests/test_site.py` holds 19 test functions, which run as 119 cases because many are repeated per page or language.
- axe-core is installed in `tests/node_modules`.
- Six screenshots are in `tests/screenshots/`: `home-{kk,ru,en}-{360,1280}.png`. Both `node_modules` and the screenshots are already in `.gitignore`.

**Tests**
1. `test_ac01_fr11_navigation_education_and_current_page` (per language): all 7 nav links are the same on every page and exactly one has `aria-current="page"`. Clicking "Education" from every page shows KBTU, the major, the year and School-gymnasium No. 200 in Almaty.
2. `test_ac02_switch_language_keeps_page`: every page is switched to each other language (42 switches). Each one checks the URL, the `lang` attribute and the translated title, plus the literal ENG → ҚАЗ case on Projects.
3. `test_ac03a_root_redirect_by_browser_language`: browser language ru → `/ru/`, kk → `/kk/`, en → `/en/`, de → `/en/`.
4. `test_ac03b_root_redirect_uses_saved_choice`: in a Russian browser, choosing ENG and then opening the root goes to `/en/`.
5. `test_ac03_root_without_javascript_shows_three_links`
6. `test_ac04_projects_and_external_links` (per language): at least 4 projects, each with a name, description, stack and role. The only external link on any built page is the GitHub profile.
7. `test_ac05_mobile_360_menu_and_no_horizontal_scroll` (23 pages): no horizontal scroll. The language switcher is visible without scrolling. The menu button opens and closes the nav and `aria-expanded` changes.
8. `test_ac13_desktop_1920_layout` (22 pages): no horizontal scroll, all 7 links visible, no menu button, and no content block wider than 1400 px.
9. `test_ac06_form_validation_in_current_language` (per language): empty fields, a wrong e-mail and a message of only spaces. Each case checks the translated error text under the field, `aria-invalid="true"` and that focus moves to the first invalid field.
10. `test_ac07_mailto_is_encoded` (per language): the test catches the `mailto:` request and compares the subject and body exactly to `encodeURIComponent` output. The input includes `& # ? %`, a line break and Kazakh letters.
11. `test_ac08_accessibility_axe_h1_alt_skip_link` (23 pages): axe-core finds no critical or serious problems, there is exactly one `h1`, every image has `alt`, and the first Tab stop is a visible "Skip to content" link to `#main`.
12. `test_ac09_privacy_scan_of_built_site`: scans all 23 HTML files for phone numbers, `tel:`, "[STUDENT-ID REDACTED]", "gmail.com", "GPA" and links to `.pdf`/`.doc`/`.docx`. It also checks that the photo has no EXIF or XMP data and is ≤ 60 KB, and that the privacy statement is on Contact in all 3 languages.
13. `test_ac10_404_page`: checks the 404 file's text in all 3 languages and that its links and assets point to files that exist. A request to a missing URL returns 404, all 3 home links are visible, and clicking one opens `/kk/`.
14. `test_ac11_https_redirect_and_security_headers`: **skipped unless `SITE_URL` is set**. It uses `urllib` to check the 301 to https and the NFR-05 headers.
15. `test_ac14_same_origin_and_page_weight` (23 pages): only same-origin requests, total ≤ 200 KB, no cookies and no inline scripts. Each page loads in a fresh browser context so nothing comes from cache.
16. `test_ac15_build_fails_on_missing_kk_key`: on a temporary copy of the repo, the full build gives 22 pages plus `404.html`. With `pages.home.photo_alt` deleted from `kk.json`, the build fails and the error names the key and `kk.json`.
17. `test_nfr02_nfr08_lang_charset_hreflang_unique_titles`: `lang` matches the language folder, `<meta charset="utf-8">` comes first, hreflang links for kk/ru/en/x-default point to the right files, titles and descriptions are translated, and all titles are unique.
18. `test_internal_links_resolve`: every `href` and `src` in every page points to a file that exists, and every `#fragment` points to an existing id.
19. `test_screenshots_home` (per language): saves the 360 px and 1280 px screenshots.

**Failures (site bugs)**
- `test_ac08_…[/index.html]` (the root chooser): there is no skip link, so the first Tab stop is the "Қазақша" link.
- `test_ac08_…[/404.html]`: there is no skip link, so the first Tab stop is the Kazakh home link.

Both are missing from `templates/root.html` and `templates/404.html`. AC-08 requires the skip link on any page, and NFR-03 counts the root as one of the 22 pages. Axe, the single `h1` and the `alt` checks pass on both pages.

**Other site problems, not covered by a running test**
- **`src/.htaccess` does not match NFR-05**, so AC-11 will fail once it runs against the live site:
  - The policy has `img-src 'self'`, but NFR-05 requires `'self' data:`.
  - The policy has `frame-ancestors 'none'`, but NFR-05 requires `'self'`.
  - `X-Frame-Options` is `DENY`, but NFR-05 requires `SAMEORIGIN`.
  - The policy also has extra `font-src` and `connect-src` lines.
- **The home page titles don't follow the NFR-02 format** "Page – Abylaikhan Kamaliyev". The English one is "Abylaikhan Kamaliyev — Information Systems student at KBTU". The test only checks that titles are unique and contain the name.

**Test bug I fixed:** at first, the root-page cases of AC-05, AC-08 and AC-13 were really testing `/en/`, because the page redirects with JavaScript before the checks ran. For `/index.html` these tests now block `main.js`, so they check the chooser page itself.

**Note:** an untracked file, `/home/claude/site/docs/manual-user-test-checklist.md`, appeared at 19:37, while this session was running. I did not create it.
