Code review of /home/claude/site. I only read files and changed nothing.

1. **R-01 (high), tests/test_site.py:386.** The student ID is hard-coded in source. The docs mark it Omitted and the repo goes to GitHub (risk R-04), so the test that guards privacy is itself the leak. The same string is also in ai-evidence/E3-testing-prompt.md:12 and E3-testing-response.md:21.
   Evidence: `if "[STUDENT-ID REDACTED]".lower() in raw.lower():`
   Fix: read the ID from an env var such as `PRIVATE_TOKENS` and skip when it is unset, or compare SHA-256 hashes of word tokens. Remove it from ai-evidence too, and from git history if it was already pushed.

2. **R-02 (high), requirements.txt:1-3 and tests/test_site.py:20.** The tests import Pillow, but Pillow is not listed. axe-core sits only in a git-ignored `tests/node_modules`, with no package.json. A fresh clone cannot run `pytest` (AGENTS.md "done" criterion).
   Evidence: `from PIL import Image`
   Fix: add `pillow>=10` to requirements.txt. Add `tests/package.json` pinning `axe-core`, and put `npm ci --prefix tests` in AGENTS/README.

3. **R-03 (high), AGENTS.md:45, README.md:54,56, docs/01-requirements.md:136, docs/manual-user-test-checklist.md:22.** These link to `docs/05-testing.md` and `docs/07-launch-reflection.md`, which don't exist. AGENTS.md also says AC-01…AC-11, but the requirements define up to AC-15. Traceability (T6) is claimed but missing.
   Fix: create both docs with a test-to-AC matrix, and change AGENTS to "AC-01…AC-15".

4. **R-04 (medium), tests/test_site.py:465-.** AC-11 can't pass against InfinityFree. A client with no JS and no cookie gets the `__test` challenge page instead of Apache's 301 and headers. EXPECTED_CSP (line 453) also leaves out `font-src`/`connect-src`, and HSTS is never checked.
   Fix: pass the `__test` cookie from a real browser through an env var, or drive the check with Playwright and read `response.headers`. Add the missing directives and HSTS. Record the manual `curl -I` evidence as a fallback.

5. **R-05 (medium), src/.htaccess:18-20 and 33.** The redirect needs both `%{HTTPS} off` and no `X-Forwarded-Proto: https`. If the front proxy ever leaves out XFP, every request loops. HSTS is set for 180 days but isn't in NFR-05 and isn't tested, so a failing free certificate would lock visitors out.
   Evidence: `RewriteCond %{HTTP:X-Forwarded-Proto} !https`
   Fix: confirm with `curl -sI -H 'Cookie: __test=…' http://…` that XFP arrives. Start HSTS at `max-age=300`, raise it only after checking, and add it to NFR-05 so docs and code match.

6. **R-06 (medium), content/en.json:158, 205, 221 (and ru/kk).** Some claims are not in content inventory CI-07/CI-09:
   - the role "Architecture and security" (Life says only "security")
   - "Real-time chat with Server-Sent Events"
   - "ROC-AUC of 1.0", a number, which AGENTS.md:39 forbids unless it is in the inventory
   Fix: the author confirms each one and adds it to docs/02 §1, or it is removed. If "architecture" isn't the author's own work, use "Security".

7. **R-07 (medium), content/kk.json:162-163 and templates/_macros.html:27-28.** English phrases inside Kazakh text have no `lang="en"` (WCAG 3.1.2), so screen readers read them with Kazakh rules.
   Evidence: `"…HTTP қауіпсіздік тақырыптары (security headers)"`, `(rate limiting)`, `(data leakage)`
   Fix: allow `{"text":…, "en":[…]}` segments or a small `[en]…[/en]` markup that the build turns into `<span lang="en">`. At minimum drop the English glosses in parentheses.

8. **R-08 (low), templates/base.html:29,31.** The language switcher's accessible name is the abbreviation "ҚАЗ"/"РУС"/"ENG". The full name is only in `title`, which most screen readers skip.
   Fix: `<abbr>`-free markup such as `<span aria-hidden="true">{{l.label}}</span><span class="visually-hidden">{{l.name}}</span>`, keeping `lang` on the link.

9. **R-09 (low), templates/404.html:4,6,14.** The 404 page is `lang="en"`, but its `<title>` mixes three languages and the h1 is English only. The variable name `en` (line 2) is wrong whenever `default_lang` changes.
   Fix: use an English-only title, rename `en` to `dflt`.

10. **R-10 (low), build.py:139-141 and content/site.json:2.** `base_url` is empty, so the `hreflang` and x-default links come out relative (`../kk/…`). Search engines need absolute URLs.
    Fix: set `base_url` to the InfinityFree URL, and have the build warn when it is empty.

11. **R-11 (low), build.py:205-207.** The catch-all `except Exception` prints a single line, so it hides the template file and line number of Jinja errors.
    Fix: handle `jinja2.TemplateError` separately and show `exc.filename:exc.lineno`, or re-raise when `--debug` is passed.

12. **R-12 (low), src/assets/js/main.js:6, 46, 20.** `SUPPORTED` repeats site.json, and `rememberLanguage` ignores `data-langs`. `navigator.userLanguage` is dead IE code. `toggleMenu` is really an initializer, not a toggle.
    Fix: read the languages from `<html data-langs>` on every page, delete `userLanguage`, rename it to `initMenu`.

13. **R-13 (low), src/assets/js/main.js:117.** Line breaks are encoded as `%0A`. RFC 6068 wants `%0D%0A` in mailto bodies, and some clients (Outlook) merge the lines.
    Fix: `body.replace(/\r?\n/g, "\r\n")` before `encodeURIComponent`, and update the AC-07 expectation to match.

14. **R-14 (low), src/assets/css/style.css:148-151, 495, 429, 255.** The visually-hidden rules are copied three times, alongside `.visually-hidden`. `.footer-label` repeats its parent's colour, and `.lead {color: var(--text)}` is overridden right away.
    Fix: add a `.sr-only-until-desktop` utility and remove the redundant declarations.

15. **R-15 (low), tests/test_site.py:331.** axe only runs in light mode with reduced motion, so contrast in dark mode and the `.reveal-pending` state are never tested.
    Fix: add a second axe run with `color_scheme="dark"`.

16. **R-16 (low), FR-05 vs templates/life.html:13.** "Extracurricular activities" has no section of its own; it's merged into "Achievements and activities". The Student Marketplace entry there repeats the Projects page.
    Fix: either rename the heading to cover extracurricular activities explicitly, or reword FR-05.

Checks with no issue found:
- The root redirect is limited to the language whitelist, so there is no open redirect.
- No `innerHTML` is used; all DOM text goes through `textContent`.
- `encodeURIComponent` is applied to subject and body.
- No inline scripts or styles, so the CSP is consistent with the pages as built.
- `localStorage` access is wrapped in try/catch.
- No secrets found; the `.gitignore` covers .env and FTP files.

**Top 3 fixes first**
1. R-01: remove the student ID from tests and ai-evidence, and purge it from git history if it was pushed.
2. R-02 + R-03: make the tests runnable from a clean clone (Pillow, axe package.json), and add the missing 05-testing and 07-launch-reflection docs with the AC traceability.
3. R-04 + R-05: check the HTTPS redirect and headers on the deployed InfinityFree site past the `__test` challenge, then add HSTS with a short max-age only once the check passes.
