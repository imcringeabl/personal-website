# 04 — Vibe-coded implementation and AI workflow (T4, T5, T7 part 1)

## 1. Tools

| Item | Value |
|---|---|
| Vibe-coding platform / AI coding assistant | **Claude** (claude.ai, Anthropic) — model **Claude Opus 5.5**; code-generating and review agents launched from the same Claude session |
| Plan | Free/personal account tokens; no subscription bought for this task |
| Repository | GitHub — `imcringeabl/personal-website` |
| Languages / tools | HTML5, CSS3, vanilla JavaScript, Python 3 + Jinja2 (build), Playwright + axe-core + pytest (tests), Mermaid (UML) |
| Hosting | InfinityFree free plan, free `freedev.app` subdomain, File Manager upload |

## 2. Workflow (context engineering)

Requirements and design were written **before** any code (commit `ce59211`). Every AI exchange received: the requirement IDs, the repository map, constraints (hosting, CSP, privacy), the exact files to read, and the expected output format — not vague "make me a website" prompts. Each exchange is stored word-for-word in `ai-evidence/` and summarised in `03_AI_Evidence.pdf`.

| # | Phase | Prompt file | What the AI produced | Commit |
|---|---|---|---|---|
| E1 | Planning | `ai-evidence/E1-planning-prompt.md` | Requirements gap review (testability, coverage, privacy, MoSCoW) | `c836ac7` |
| E2 | Implementation | `ai-evidence/E2-implementation-prompt.md` | **First usable version**: build.py, templates, 3 content files, CSS, JS, .htaccess | `8db34cc` |
| E3 | Testing | `ai-evidence/E3-testing-prompt.md` | Playwright + axe-core suite (19 test functions / 119 cases) — found 2 defects | test commit |
| E4 | Debugging | `ai-evidence/E4-debugging-prompt.md` | Root cause + fix for missing skip link; header/requirement mismatch decision | `a82f4ed` |
| E5 | Refactoring | `ai-evidence/E5-refactoring-prompt.md` | Jinja macros (`head`, `card_section`); byte-identical output proven by diff | `07b80c3` |
| E6 | Review | `ai-evidence/E6-review-prompt.md` | Agentic code review (see docs/06) | review commits |

## 3. Initial prompt and first usable output

- **Exact initial prompt:** `ai-evidence/E2-implementation-prompt.md` (also reproduced in full in `03_AI_Evidence.pdf`).
- **First usable output:** git commit `8db34cc` ("feat: first AI-generated version (prompt E2)") — kept unchanged in history, so it can be compared with the release (`git diff 8db34cc v1.0`).

## 4. Inspection of generated code (cleanup)

| Check | How | Result / action |
|---|---|---|
| Fabricated claims | Read every string of `en/ru/kk.json` against the content inventory (docs/02) | AI guessed roles ("Developer") for projects — verified with the author and kept only true wording; no awards or numbers were invented |
| Translation quality | Author (native Kazakh speaker) reviewed `kk.json`, Russian reviewed by the author | Fixed Kazakh terms: *гипотезаларды тексеру* (was *болжамдарды тексеру*), *іріктеме* (was *таңдама*), *брандмауэр* (was *желіаралық экран*), *HTTP қауіпсіздік тақырыптары*, CTA sentence; Russian *Продвинутая статистика*, *бутстрэп/ресэмплинг* — commit `b0b35d6` |
| Missing content | Compared with FR-05 | Added academic/professional interests to the Life page (AI had them only on Home) |
| Privacy | AC-09 test + manual reading | Privacy statement corrected: InfinityFree sets its own `__test` cookie, so "no cookies at all" was not true |
| Placeholder text / TODOs | `grep -riE "todo|lorem|placeholder|fixme"` | None found |
| Unused CSS | Script comparing every CSS class selector with the built HTML + JS | 0 unused classes |
| Unnecessary dependencies | Review of `requirements.txt` and `public/` | Only Jinja2 at build time; Playwright/pytest/axe-core only for tests; **nothing third-party is shipped to the site** |
| Secrets | `git grep -iE "password|secret|token|api[_-]?key"` | None; `.gitignore` excludes `.env`, FTP configs |
| Extra files added by AI | Review of E2 file list | `favicon.svg` (own AK monogram) kept — prevents favicon 404 |

## 5. Three-language implementation (T5)

- `content/kk.json`, `ru.json`, `en.json` contain **all** navigation labels, buttons, headings, paragraphs, form labels, validation messages, alt text, page titles and meta descriptions. `build.py` stops if any key is missing, empty or has a different list length.
- Each language is a folder with identical file names; the switcher (ҚАЗ / РУС / ENG) links to the same file in another folder, so the visitor never gets lost. The current language is marked with `aria-current="true"`.
- `<html lang="kk|ru|en">`, `<meta charset="utf-8">` first in `<head>`, `AddDefaultCharset UTF-8` in `.htaccess`, `hreflang` alternates for kk, ru, en and `x-default`.
- Terminology kept consistent: e.g. *Information Systems* = *Ақпараттық жүйелер* = *Информационные системы* everywhere; the university is *Kazakh-British Technical University* / *Қазақстан-Британ техникалық университеті* / *Казахстанско-Британский технический университет*.
- Kazakh letters ә ғ қ ң ө ұ ү һ і were checked in the built pages and on the deployed site (docs/07).
