Generate the FIRST VERSION of my personal website from my requirements and design. You are the AI coding assistant in a vibe-coding workflow; I will review and correct your output afterwards.

## Context you must read first
- Requirements (FR/NFR/US/AC): /home/claude/site/docs/01-requirements.md
- Content inventory + privacy rules: /home/claude/site/docs/02-content-privacy-ethics.md
- Architecture, sitemap, language switching, design decisions: /home/claude/site/docs/03-design.md
- Wireframes: /home/claude/site/docs/wireframes/wireframes.png and wireframes-mobile.png

## Repository map (create the missing files exactly here)
/home/claude/site/
  build.py                  # Python 3 + Jinja2: content/*.json + templates/ -> public/
  content/site.json         # languages, pages (slug, file, nav key), contact {email, github}
  content/en.json ru.json kk.json   # ALL visible text, identical key structure
  templates/base.html       # head (lang, charset, viewport, title, description, hreflang, CSP-friendly), skip link, header, nav, switcher, main block, footer
  templates/home.html education.html learning.html projects.html life.html plans.html contact.html
  templates/root.html       # root language chooser (index.html)
  templates/404.html        # three-language 404
  src/assets/css/style.css  # hand-written CSS, custom properties, mobile-first, breakpoint 760px
  src/assets/js/main.js     # vanilla JS, no inline scripts anywhere
  src/assets/img/photo.webp # ALREADY EXISTS (480x480 portrait, blurred night city)
  src/.htaccess             # force HTTPS, UTF-8, security headers, ErrorDocument 404 /404.html, caching
  public/                   # build output (do not edit by hand)

## Constraints
- Static output only; works on InfinityFree (Apache, no mail(), no SSH). No CDN, no external fonts, no frameworks, no trackers, no cookies. No inline <script> or inline style attributes (CSP: default-src 'self').
- Semantic HTML5 (header/nav/main/section/article/footer), one h1 per page, skip link, visible focus, aria-current on the active nav link, menu button with aria-expanded/aria-controls below 760px, prefers-reduced-motion respected, contrast >= 4.5:1.
- Language switcher on every page links to the SAME page in the other language (../kk/<file>, ../ru/<file>, ../en/<file>); labels: ҚАЗ, РУС, ENG; clicking saves localStorage "lang" (wrap storage in try/catch).
- Root index.html: JS redirect using saved choice, then navigator.languages (kk, ru, en; default en); <noscript>-friendly three plain links.
- Contact form (name, email, message): client-side validation with messages in the page language (read from data- attributes rendered from JSON), error shown under the field with aria-describedby, focus first invalid field; when valid, open mailto: to the e-mail from site.json with encodeURIComponent subject/body. Also show a plain mailto link as fallback.
- build.py must fail with a clear error if any language misses a key that exists in en.json.
- Design: restrained, readable, inspired by karpathy.ai / mihaileric.com; warm "coffee" accent colour; light background, optional dark via prefers-color-scheme; subtle fade-in on scroll.

## Facts (use ONLY these; do not invent awards, numbers, dates, grades or skills)
- Name: Abylaikhan Kamaliyev (Kazakh: Абылайхан Камалиев; Russian: Абылайхан Камалиев). Lives in Almaty.
- KBTU (Kazakh-British Technical University), major Information Systems, 3rd-year student, studying since 2024.
- Previous school: School-gymnasium No. 200, Almaty.
- Interests: data analytics, machine learning, web security.
- Tools: Python, SQL, Power BI, Excel, C++, Java.
- Completed subjects: Statistics; Object-Oriented Programming; Databases. Write a 1–2 sentence neutral description of what such a course covers (no grades).
- In progress: Software Engineering; Advanced Statistics; Cisco NetAcad Cybersecurity Essentials.
- Projects:
  1. Student Marketplace — KBTU team project, Flask + SQLite buy/sell app for students. My role: architecture & security (KBTU-only registration, password policy, login lockout, session/cookie protection, CSRF protection, security headers, admin access rules, rate limiting, message limits/filtering). Do not name teammates.
  2. FlashLearn — flashcard app, Django REST Framework + Angular 17; registration and card CRUD.
  3. EduFlow — online course platform front end in Angular 17 (lab assignment).
  4. Daytracker — social productivity app: Next.js 14, Prisma, PostgreSQL; Pomodoro timer, habits, tasks, calendar, notes, real-time chat via Server-Sent Events.
  5. Mastercard Data Quest 2026 solution — competition: finding "hidden entrepreneurs" among cardholders from transaction data; Python ML pipeline (HistGradientBoostingClassifier) and a Power BI report; noticed a ROC-AUC of 1.0 as a data-leakage warning.
  Links: only the GitHub profile https://github.com/imcringeabl
- Achievements / activities: participated in Mastercard Data Quest 2026; studying Cisco NetAcad cybersecurity course; practising web-security labs (PortSwigger Web Security Academy); responsible for security in the Student Marketplace team project.
- Hobbies: making coffee at home, PC games, sport (home workouts).
- Plans: grow as a data analyst / ML engineer; build a data/ML portfolio project; keep learning statistics and cybersecurity; get an internship/job in data.
- Contact: university e-mail a_kamaliyev@kbtu.kz; GitHub imcringeabl. Do NOT publish any other e-mail, phone, address, student ID, grades.
- Privacy statement: the site uses no cookies or trackers; only the language choice is stored in the visitor's browser; the form sends nothing to a server.

## Output
Write all files, run `python3 build.py`, fix any build errors, then reply with: list of created files, how to build, and anything you were unsure about (especially Kazakh wording). Keep translations natural; Kazakh must use proper letters (ә ғ қ ң ө ұ ү һ і).
