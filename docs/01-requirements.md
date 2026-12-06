# 01 — Requirements baseline and Agile plan (T1)

Project: **Personal website of Abylaikhan Kamaliyev** (KBTU, Information Systems, 3rd year)
Course: Software Engineering — TSIS #01 "Vibe-Coded Personal Website"
Version: 1.2 (iteration 1 baseline, revised after AI planning review E1)

## 1. Target audience and user goals

| Audience | What they want from the site |
|---|---|
| Teachers and teaching assistants of KBTU | Check education, completed subjects, projects and the engineering evidence quickly |
| Recruiters / internship mentors (data analytics, ML) | Understand skills, projects and future plans; find a professional contact |
| Classmates and teammates | See projects and the GitHub profile |
| Kazakh-, Russian- and English-speaking visitors | Read the same content in their own language on desktop or phone |

## 2. Scope

**In scope:** a static multi-page website in Kazakh, Russian and English: Home, Education, Learning (completed subjects), Projects, Life (hobbies, achievements, extracurricular activities), Plans, Contact (with privacy statement), a 404 page and a root language-chooser page. Hosted on an InfinityFree free subdomain over HTTPS.

**Constraints**
- C-01: Free hosting only (InfinityFree, free subdomain); nothing is bought.
- C-02: InfinityFree free plan: PHP/MySQL available, but no outgoing `mail()`, no SSH, uploads through File Manager / FTP, a security challenge (JavaScript cookie check) in front of every site.
- C-03: Individual work; deadline 06.12.2026 23:59.
- C-04: Every published statement must be true and approved by the author.

**Exclusions (out of scope)**
- E-01: Authentication / private area (optional in the brief; not implemented — no private content is published, so no login is needed, and a cosmetic login would get no credit).
- E-02: Server-side database, CMS, blog, comments.
- E-03: Server-side e-mail sending (not possible on the free plan).
- E-04: Grades, student ID, phone number, home address, documents, photos of other people.
- E-05: Analytics, cookies for tracking, third-party trackers or CDNs.

## 3. Risks

| ID | Risk | Probability | Impact | Mitigation |
|---|---|---|---|---|
| R-01 | AI-generated text contains invented facts (fake awards, wrong course content) | High | High | Every claim is checked by the author against the content inventory (docs/02) |
| R-02 | Oversharing personal data | Medium | High | Public / private / omitted classification; only university e-mail is published |
| R-03 | Wrong or machine-like Kazakh translation | Medium | Medium | Author (native Kazakh speaker) reviews all `kk` strings |
| R-04 | InfinityFree outage or IP blocking | Medium | Medium | Source in GitHub, release tag, local build reproducible with one command |
| R-05 | Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) shown as "?" | Low | High | UTF-8 everywhere: `<meta charset>`, `.htaccess AddDefaultCharset`, file encoding; tested on the deployed site |
| R-06 | Deadline risk | Medium | High | Small backlog with MoSCoW priorities, two iterations |

## 4. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The Home page shows the author's name, an introduction of ≤ 60 words, a photo with alternative text, and a language selector in the header that is visible without scrolling at 360 px width. | Must |
| FR-02 | The Education page shows KBTU, the major (Information Systems), year of study and the previous school (School-gymnasium No. 200, Almaty). | Must |
| FR-03 | The Learning page lists the completed subjects (Statistics, Object-Oriented Programming, Databases), each with a description of ≤ 40 words approved in content inventory CI-05, and the courses in progress. | Must |
| FR-04 | The Projects page shows ≥ 4 projects, each with description, stack and the author's role; the only external link allowed is the GitHub profile `https://github.com/imcringeabl`. | Must |
| FR-05 | The Life page shows academic/professional interests (≥ 2), hobbies (≥ 3), achievements/activities (≥ 2) and extracurricular activities. | Must |
| FR-06 | The Plans page shows ≥ 2 future study or career plans. | Must |
| FR-07 | The Contact page shows the university e-mail, the GitHub profile, a contact form and a short privacy statement. | Must |
| FR-08 | The contact form validates name, e-mail and message in the current language and, when valid, opens the visitor's e-mail program through a `mailto:` link (no data is sent to or stored on a server). | Should |
| FR-09 | Every page has a language switcher that opens **the same page** in Kazakh, Russian or English. | Must |
| FR-10 | The root address redirects to the language saved in `localStorage` or, if none, to the first of kk/ru/en in `navigator.languages` (any other language → en); without JavaScript it shows three plain links. | Could |
| FR-11 | Every page has the same main navigation with 7 links; the current page is marked with `aria-current="page"`. | Must |
| FR-12 | A missing address shows a 404 page in three languages with links back to the three home pages. | Should |

## 5. Non-functional requirements

| ID | Category | Requirement (measurable) |
|---|---|---|
| NFR-01 | Responsiveness | No horizontal scrolling at 320, 360, 768, 1280 and 1920 px width; navigation collapses into a menu button below 760 px. |
| NFR-02 | Usability | Any page is reachable from any page in 1 click (header navigation); switching language keeps the visitor on the same page; every page has a unique `<title>` "Page — Abylaikhan Kamaliyev" (em dash) in its language. |
| NFR-03 | Accessibility | WCAG 2.1 AA target: 0 critical/serious axe-core violations on all 22 generated pages (7 pages × 3 languages + root); skip link; visible keyboard focus; `alt` on every image; contrast ≥ 4.5:1; animations off with `prefers-reduced-motion` (checked manually). |
| NFR-04 | Privacy | No phone, home address, student ID, grades/GPA, documents (PDF/DOC links), personal Gmail or photo EXIF data; the site's own code sets no cookies and makes no third-party requests. (The InfinityFree security check sets its own `__test` cookie — this is stated in the privacy statement.) |
| NFR-05 | Security | HTTPS forced by `.htaccess` (301); headers: `Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self' mailto:; frame-ancestors 'none'`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: DENY`, `Permissions-Policy` (camera, microphone, geolocation off), `Strict-Transport-Security: max-age=300` at launch (raised to 180 days after HTTPS is verified — review R-05); no secrets in the repository; no inline scripts in the site's own pages; form input checked for required/length/e-mail pattern and passed to `mailto:` only through `encodeURIComponent`. |
| NFR-06 | Performance | Each page ≤ 200 KB total transfer (photo ≤ 60 KB WebP); no external fonts or frameworks. |
| NFR-07 | Maintainability | All visible text is in `content/*.json` (one file per language), separate from templates and CSS; the site is rebuilt with one command (`python3 build.py`); the build fails if any language misses a key. |
| NFR-08 | Internationalisation | Every page declares `lang="kk"`, `lang="ru"` or `lang="en"`, uses UTF-8 and has `hreflang` alternates; titles and meta descriptions are translated; Kazakh letters display correctly on the deployed site. |
| NFR-09 | Hosting | The release is live on an InfinityFree free subdomain over HTTPS; nothing is bought. The subdomain does not contain the student ID. |

## 6. User stories and acceptance criteria

**US-01** — As a teacher, I want to see the student's education and learning on clear pages, so that I can verify KBTU, major, school and subjects quickly.
- AC-01: Given I am on any page, when I click "Education" in the header, then I see KBTU, Information Systems, 3rd year and School-gymnasium No. 200 (Almaty), and the "Education" link has `aria-current="page"`.
- AC-12: Given I open Learning, Life and Plans, when the pages load, then Learning lists the 3 completed subjects with descriptions, Life lists ≥ 2 interests, ≥ 3 hobbies and ≥ 2 activities, and Plans lists ≥ 2 plans.

**US-02** — As a Kazakh-speaking visitor, I want to switch the site to Kazakh on any page, so that I can read it in my language without losing my place.
- AC-02: Given I am on the English Projects page, when I choose "ҚАЗ", then the Kazakh Projects page opens, `<html lang="kk">` is set and the title is in Kazakh.
- AC-03a: Given I open the site root with a browser in Russian and no saved choice, when the page loads, then I am sent to `/ru/`.
- AC-03b: Given I chose English earlier, when I open the site root, then I am sent to `/en/` whatever the browser language is.

**US-03** — As a recruiter, I want to see projects with stack and role, so that I can judge practical skills.
- AC-04: Given I open Projects, when the page loads, then ≥ 4 projects each show a name, description, stack and the author's role, and every external link points only to `https://github.com/imcringeabl`.

**US-04** — As a phone or desktop user, I want the site to fit my screen, so that I can read it without zooming or scrolling sideways.
- AC-05: Given a 360 px wide screen, when I open any page, then there is no horizontal scroll and the menu button opens and closes the navigation (`aria-expanded` changes).
- AC-13: Given a 1920 px wide screen, when I open any page, then there is no horizontal scroll, all 7 navigation links are visible without a menu button, and the content width is limited for readability.

**US-05** — As a visitor, I want to contact the author safely, so that I can send a message without the author exposing private data.
- AC-06: Given I submit the form with an empty field or a wrong e-mail, when I press "Send", then an error message in the current language appears under the field, the field gets `aria-invalid="true"`, and focus moves to the first invalid field.
- AC-07: Given all fields are valid, when I press "Send", then the generated `mailto:` link contains `a_kamaliyev@kbtu.kz` and my subject and message encoded with `encodeURIComponent`.

**US-06** — As a keyboard or screen-reader user, I want accessible navigation, so that I can use the site without a mouse.
- AC-08: Given I press Tab on any page, when focus moves, then the first stop is "Skip to content", focus is visible, every image has `alt`, each page has exactly one `h1`, and axe-core reports no critical/serious violations.

**US-07** — As the author, I want my privacy protected, so that no personal identifiers are public.
- AC-09: Given the built site, when all pages are searched, then no phone numbers, student ID, personal Gmail, grades/GPA words or PDF/DOC links are found; the photo has no EXIF data; the Contact page shows a privacy statement.

**US-08** — As a visitor with a wrong link, I want a helpful error page, so that I can return to the site.
- AC-10: Given I open a non-existing address, when the server answers, then a 404 page with links to the three home pages is shown.

**US-09** — As any visitor, I want the site to load securely and fast.
- AC-11: Given I open the `http://` address, when the request is made, then I am redirected to `https://`, and the response has the security headers from NFR-05.
- AC-14: Given any page, when it loads, then all requests go to the same origin and total transfer is ≤ 200 KB.

**US-10** — As the author/maintainer, I want text separated from code, so that I can fix a translation safely.
- AC-15: Given a key is removed from `kk.json`, when I run `python3 build.py`, then the build stops with an error naming the missing key; with complete files it produces 22 HTML pages + 404.

## 7. Prioritised backlog (MoSCoW) and iterations

Timeboxes: **Iteration 1 — 04.12.2026**, **Iteration 2 — 05.12–06.12.2026** (buffer: evening of 06.12 before 23:59 deadline).

| # | Item | Links | Priority | Iteration |
|---|---|---|---|---|
| B-01 | Requirements, content inventory, privacy review | T1, T2 | Must | 1 |
| B-02 | Sitemap, wireframes, UML, architecture | T3 | Must | 1 |
| B-03 | AI-generated first version (templates, CSS, JS, build script) | FR-01…FR-11 | Must | 1 |
| B-04 | English, Russian and Kazakh content (author-reviewed) | FR-02…FR-07, NFR-08 | Must | 1 |
| B-05 | Responsive layout + mobile menu | NFR-01, AC-05, AC-13 | Must | 1 |
| B-06 | Contact form with multilingual validation | FR-08, AC-06, AC-07 | Should | 1 |
| B-07 | Root language detection + remembered choice | FR-10, AC-03a/b | Could | 1 |
| B-08a | `.htaccess`: HTTPS redirect, UTF-8, security headers | NFR-05, AC-11 | Must | 1 |
| B-08b | Custom 404 page | FR-12, AC-10 | Should | 1 |
| B-09 | Automated tests (Playwright + axe-core) + traceability | T6 | Must | 2 |
| B-10 | Agentic code review and corrections | T7 | Must | 2 |
| B-11a | InfinityFree account, subdomain, SSL, first upload | NFR-09 | Must | 1–2 (as early as possible) |
| B-11b | Deployed-site checks, release tag, launch evidence | T8, AC-11 | Must | 2 |
| B-12 | Dark theme toggle, extra language | — | Won't (this release) | — |
| B-13 | Professional proof-reading of the Kazakh text (from manual user test M-08) | NFR-08 | Could | next release |

### Iteration log

See `docs/07-launch-reflection.md` §1 for the final iteration log (what was delivered in each iteration and what changed after each checkpoint).

**Changes after planning review E1 (iteration 1, before coding):** added NFR-09 and AC-12…AC-15; split AC-03; made FR-01/03/04/05/06 measurable; rewrote AC-07 to be testable; resolved the InfinityFree `__test` cookie conflict in NFR-04; listed exact headers in NFR-05; moved FR-10 to Could; split B-08 and B-11; added timeboxes; decided **not** to use the student ID in the subdomain.
