# 01 — Requirements baseline and Agile plan (T1)

Project: **Personal website of Abylaikhan Kamaliyev** (KBTU, Information Systems, 3rd year)
Course: Software Engineering — TSIS #01 "Vibe-Coded Personal Website"
Version: 1.1 (after iteration 2)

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
| FR-01 | The Home page shows the author's name, a short introduction, a photo with alternative text and a clearly visible language selector. | Must |
| FR-02 | The Education page shows KBTU, the major (Information Systems), year of study and the previous school (School-gymnasium No. 200, Almaty). | Must |
| FR-03 | The Learning page lists completed subjects (Statistics, Object-Oriented Programming, Databases) with accurate short descriptions and courses currently in progress. | Must |
| FR-04 | The Projects page shows projects with stack, the author's role and a link only where publishing is safe. | Must |
| FR-05 | The Life page shows hobbies, achievements and extracurricular activities. | Must |
| FR-06 | The Plans page shows future study and career plans. | Must |
| FR-07 | The Contact page shows the university e-mail, the GitHub profile, a contact form and a short privacy statement. | Must |
| FR-08 | The contact form validates name, e-mail and message in the current language and, when valid, opens the visitor's e-mail program with a pre-filled message (no data is stored on the server). | Should |
| FR-09 | Every page has a language switcher that opens **the same page** in Kazakh, Russian or English. | Must |
| FR-10 | The root address detects the browser language (kk / ru / en), remembers the visitor's last choice, and also offers three plain links if JavaScript is off. | Should |
| FR-11 | Every page has the same main navigation; the current page is marked (`aria-current="page"`). | Must |
| FR-12 | A missing address shows a 404 page in three languages with a link back home. | Should |

## 5. Non-functional requirements

| ID | Category | Requirement (measurable) |
|---|---|---|
| NFR-01 | Responsiveness | Layout works without horizontal scrolling from 320 px to 1920 px width; navigation collapses into a menu button below 760 px. |
| NFR-02 | Usability | Any page is reachable from any page in ≤ 2 clicks; switching language keeps the visitor on the same page. |
| NFR-03 | Accessibility | WCAG 2.1 AA target: 0 critical/serious axe-core violations; skip link; keyboard focus visible; `alt` text on images; colour contrast ≥ 4.5:1; animations disabled with `prefers-reduced-motion`. |
| NFR-04 | Privacy | No phone, home address, student ID, grades or documents; no cookies, trackers or third-party requests; only the university e-mail is published. |
| NFR-05 | Security | HTTPS forced by `.htaccess`; security headers (CSP, X-Content-Type-Options, Referrer-Policy, X-Frame-Options); no secrets in the repository; no inline scripts; form input validated and encoded. |
| NFR-06 | Performance | Each page ≤ 200 KB total transfer (photo ≤ 60 KB WebP), no external fonts or frameworks, Lighthouse performance ≥ 90 on desktop. |
| NFR-07 | Maintainability | All text is in `content/*.json` (one file per language) and is separate from templates and CSS; the site is rebuilt by one command (`python3 build.py`); the build fails if any language misses a key. |
| NFR-08 | Internationalisation | Every page declares `lang="kk"`, `lang="ru"` or `lang="en"`, uses UTF-8 and has `hreflang` alternates; titles and meta descriptions are translated. |

## 6. User stories and acceptance criteria

**US-01** — As a teacher, I want to see the student's education on one page, so that I can verify KBTU, major and school quickly.
- AC-01: Given I am on any page, when I click "Education", then I see KBTU, Information Systems, 3rd year and School-gymnasium No. 200 (Almaty).

**US-02** — As a Kazakh-speaking visitor, I want to switch the site to Kazakh on any page, so that I can read it in my language without losing my place.
- AC-02: Given I am on the English Projects page, when I choose "ҚАЗ", then the Kazakh Projects page opens and `<html lang="kk">` is set.
- AC-03: Given I opened the site root with a browser in Russian, when the page loads, then I am sent to the Russian home page; and given I had chosen English before, then I am sent to English.

**US-03** — As a recruiter, I want to see projects with stack and role, so that I can judge practical skills.
- AC-04: Given I open Projects, when the page loads, then every project shows a name, description, stack list and the author's role, and links open only safe public pages (GitHub profile).

**US-04** — As a phone user, I want the site to fit my screen, so that I can read it without zooming.
- AC-05: Given a 360 px wide screen, when I open any page, then there is no horizontal scroll and the menu button opens and closes the navigation.

**US-05** — As a visitor, I want to contact the author safely, so that I can send a message without the author exposing private data.
- AC-06: Given I submit the form with an empty field or a wrong e-mail, when I press "Send", then an error message in the current language appears next to the field and focus moves to the first invalid field.
- AC-07: Given all fields are valid, when I press "Send", then my e-mail program opens with the author's university address, the subject and my message.

**US-06** — As a keyboard or screen-reader user, I want accessible navigation, so that I can use the site without a mouse.
- AC-08: Given I press Tab on any page, when focus moves, then the first stop is "Skip to content", focus is always visible, and axe-core reports no critical/serious violations.

**US-07** — As the author, I want my privacy protected, so that no personal identifiers are public.
- AC-09: Given the deployed site, when any page is searched for phone numbers, student ID, home address or personal Gmail, then nothing is found and the Contact page shows a privacy statement.

**US-08** — As a visitor with a wrong link, I want a helpful error page, so that I can return to the site.
- AC-10: Given I open a non-existing address, when the server answers, then a 404 page with links to the home page in three languages is shown.

**US-09** — As any visitor, I want the site to load securely and fast.
- AC-11: Given I open the `http://` address, when the request is made, then I am redirected to `https://`, and the page has security headers and loads without third-party requests.

## 7. Prioritised backlog (MoSCoW) and iterations

| # | Item | Links | Priority | Iteration |
|---|---|---|---|---|
| B-01 | Requirements, content inventory, privacy review | T1, T2 | Must | 1 |
| B-02 | Sitemap, wireframes, UML, architecture | T3 | Must | 1 |
| B-03 | AI-generated first version (templates, CSS, JS, build script) | FR-01…FR-11 | Must | 1 |
| B-04 | English, Russian and Kazakh content (author-reviewed) | FR-02…FR-07, NFR-08 | Must | 1 |
| B-05 | Responsive layout + mobile menu | NFR-01, AC-05 | Must | 1 |
| B-06 | Contact form with multilingual validation | FR-08, AC-06, AC-07 | Should | 2 |
| B-07 | Root language detection + remembered choice | FR-10, AC-03 | Should | 2 |
| B-08 | 404 page, `.htaccess` (HTTPS, headers, charset) | FR-12, NFR-05 | Should | 2 |
| B-09 | Automated tests (Playwright + axe-core) + traceability | T6 | Must | 2 |
| B-10 | Agentic code review and corrections | T7 | Must | 2 |
| B-11 | Deployment to InfinityFree, deployed-site checks, release tag | T8 | Must | 2 |
| B-12 | Dark theme toggle, extra language | — | Won't (this release) | — |

### Iteration log

**Iteration 1 (requirements → first working version).** Delivered B-01…B-05. Checkpoint #01 (requirements approval) and #02 (design approval) criteria were checked against this document and docs/02–03.
Changes after checkpoints #01–#02 self-review:
- Authentication moved from "maybe" to the exclusions list (no private content, and a cosmetic login gets no credit).
- Contact form changed from a PHP mail form to a client-side `mailto:` form, because the free plan blocks `mail()` and storing messages would create personal data to protect.
- Personal Gmail removed from public content; only the university e-mail is published.
- Teammates of the Student Marketplace project are not named (no permission obtained).

**Iteration 2 (quality → launch).** Delivered B-06…B-11. Checkpoint #03 (prototype) and #04 (quality review) criteria were checked with automated tests and the agent review (docs/05, docs/06).
Changes after checkpoints #03–#04 self-review:
- Fixes from the agentic review (see docs/06 §3) and defects from testing (docs/05 §4).
- Build now fails on a missing translation key (NFR-07).
- Checkpoint #05 (launch review): public URL, release tag and reflection added (docs/07).
