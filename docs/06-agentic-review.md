# 06 — Agentic code review (T7)

**Agent:** Claude (model Claude Opus 5.5), launched as a separate review agent with read-only instructions.
**Prompt:** `ai-evidence/E6-review-prompt.md` (context: AGENTS.md, requirements, privacy rules, design, all code, hosting constraints).
**Full response:** `ai-evidence/E6-review-response.md` — 16 findings (R-01…R-16) + "no issue" checks.

Every important finding was **verified by the author** before acting on it (re-reading the file, grepping, or running the test suite). Result after fixes: `121 passed, 1 skipped` (docs/05).

## 1. Decisions per finding

| ID | Sev. | Finding (short) | Verification by author | Decision |
|---|---|---|---|---|
| R-01 | high | Student ID hard-coded in the privacy test and in AI evidence → would be public on GitHub | `grep -rn` found it in 3 files and in git history | **Accepted** |
| R-02 | high | Pillow and axe-core not declared → tests fail on a fresh clone | Read `requirements.txt`; `tests/node_modules` is git-ignored | **Accepted** |
| R-03 | high | README/AGENTS link to docs that did not exist yet; AGENTS said AC-01…AC-11 | `ls docs/` | **Accepted** (docs 05–07 written, AGENTS fixed) |
| R-04 | med | AC-11 with `urllib` cannot pass InfinityFree's `__test` JavaScript challenge; CSP/HSTS not fully checked | Known host behaviour (C-02) | **Corrected** — see §2 |
| R-05 | med | HTTPS redirect loop risk; HSTS 180 days is dangerous before the free certificate is confirmed | Read `.htaccess` | **Corrected** — see §2 |
| R-06 | med | Claims "Architecture and security", SSE chat, "ROC-AUC 1.0" not in content inventory → maybe invented | Compared with the author's own project notes | **Rejected** — see §3 |
| R-07 | med | English glosses in Kazakh text without `lang="en"` | Read `kk.json` | **Accepted** (glosses removed in kk and ru) |
| R-08 | low | Switcher accessible name is an abbreviation | Checked accessible name in Playwright | **Accepted** |
| R-09 | low | 404 variable named `en`; mixed-language title | Read template | **Partly accepted** (variable renamed `dflt`; trilingual title kept on purpose — the 404 page is trilingual) |
| R-10 | low | `base_url` empty → relative hreflang | Read `site.json` | **Accepted** — set at deployment (docs/07) |
| R-11 | low | Build hides Jinja file/line on error | Read `build.py` | Deferred to backlog (no functional impact) |
| R-12 | low | Dead `navigator.userLanguage`, misleading name `toggleMenu` | Read `main.js` | **Accepted** (removed, renamed `initMenu`) |
| R-13 | low | mailto body uses LF instead of CRLF (RFC 6068) | Checked RFC 6068 §5 | **Accepted** (+ AC-07 test updated) |
| R-14 | low | Repeated visually-hidden CSS rules | Read CSS | Deferred to backlog |
| R-15 | low | axe not run in dark mode | Read test | Deferred to backlog |
| R-16 | low | "Extracurricular activities" not explicit on Life page | Read template | **Accepted** (heading renamed in 3 languages) |

## 2. Corrected suggestions (agent's fix changed by the author)

**R-04 — AC-11 test.** The agent proposed passing the `__test` cookie copied from a real browser through an environment variable. The author rejected copying cookies by hand (fragile, expires, easy to leak) and instead changed the test to **open the site in Playwright** (which runs the host's challenge script and receives the cookie itself), read the real response headers, and then reuse the same browser context for a non-following `http://` request to check the redirect. The test now also checks HSTS and the full CSP (including `font-src` / `connect-src`).

**R-05 — HTTPS redirect and HSTS.** The agent suggested rewriting the redirect conditions because of a possible loop. The author kept the two conditions (`X-Forwarded-Proto` + `HTTPS off`), because this is exactly the form InfinityFree recommends for its TLS-terminating proxy, and verified on the live site that no loop occurs (docs/07 §3). The HSTS part of the suggestion was accepted: `max-age` lowered from 180 days to 300 s for launch and written into NFR-05.

## 3. Rejected suggestion

**R-06 — "remove unverified claims".** The agent flagged three statements as possibly invented because they were not listed in the content inventory. The author checked each against his own project records: he was responsible for *architecture & security* in the Student Marketplace team (team role list), Daytracker does have real-time chat via Server-Sent Events, and the MDQ 2026 model really reached ROC-AUC 1.0, which he treated as a leakage warning. The statements are **true**, so they stay; instead the content inventory CI-07 was extended so the docs and the content agree. Evidence: `docs/02-content-privacy-ethics.md` CI-07 (commit "fix: apply agentic review E6").

## 4. Summary

- Accepted: R-01, R-02, R-03, R-07, R-08, R-12, R-13, R-16 (+ R-10 at deployment, R-09 partly) — **≥ 3 required**
- Corrected: R-04, R-05 — **≥ 1 required**
- Rejected: R-06 — **≥ 1 required**
- Deferred (backlog, low): R-11, R-14, R-15
