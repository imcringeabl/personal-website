# 07 — Deployment, launch evidence and reflection (T8)

## 1. Iteration log (final)

| Iteration | Dates | Delivered | Checkpoint criteria checked | What changed after the checkpoint |
|---|---|---|---|---|
| 1 | 04.12.2026 | B-01…B-08: requirements, privacy review, design + UML, AI-generated first version, three languages, responsive layout, form, root detection, `.htaccess`, 404 | #01 Requirements approval (scope, public/private content, stories, criteria, backlog) · #02 Design approval (sitemap, wireframes, UML, architecture, multilingual plan) | After planning review E1: measurable FRs, AC-12…AC-15, NFR-09, FR-10 → Could, no student ID in subdomain, timeboxes. After author content review: Kazakh terminology, interests on Life, honest cookie statement |
| 2 | 04.12–06.12.2026 | B-09…B-11: automated tests, debugging, refactoring, agentic review and fixes, deployment, launch checks | #03 Prototype review (first version, repo structure, risks) · #04 Quality review (traceability, tests, defects, agentic review) · #05 Launch review (URL, evidence, reflection) | D-01…D-09 fixed (docs/05 §4); review decisions R-01…R-16 (docs/06); HSTS shortened for launch; `base_url` set to the live URL |

Teacher supervision: the criteria of checkpoints #01–#05 were self-assessed against this report before submission; no written remarks from the teacher were received before the deadline, so none are recorded here.

## 2. Release record

| Item | Value |
|---|---|
| Public URL (HTTPS) | https://kamaliyev.gt.tc |
| Hosting | InfinityFree free plan (account created 04.12.2026), free subdomain `kamaliyev.gt.tc`, free SSL; upload into `htdocs/` through the InfinityFree File Manager; the exact uploaded files are kept on the `deploy` branch of the repository |
| Repository | https://github.com/imcringeabl/personal-website |
| Release tag | `v1.0` |
| Final commit identifier | the commit tagged `v1.0` (full SHA in `04_Demo.txt` and on the cover of 01_Report.pdf) |
| Launch date | 04.12.2026 (first public upload); final release 06.12.2026 at the latest |
| Build | `python3 build.py` → 23 HTML files + assets + `.htaccess`, ~167 KB in total |

## 3. Deployed-site checks

Checked on **04.12.2026** in a real browser (Chromium-based built-in browser of the Claude desktop app) against `https://kamaliyev.gt.tc`, after passing InfinityFree's `__test` security check. Screenshots: §7 of 01_Report.pdf (L1–L6).

| # | Check (deployed site) | Method | Result |
|---|---|---|---|
| T-D1 | HTTP → HTTPS | Opened `http://kamaliyev.gt.tc/ru/projects.html` after the 300 s HSTS period had expired | Ended on `https://…/ru/projects.html` ✅ |
| T-D2 | Security headers (AC-11, NFR-05) | `fetch('/')` response headers | CSP (all 10 directives as in NFR-05), `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`, `Strict-Transport-Security: max-age=300` ✅ |
| T-D3 | UTF-8 | `Content-Type` of every page | `text/html; charset=utf-8` on all 23 pages ✅ |
| T-D4 | Every page + every asset | Script fetched all 23 pages and every CSS/JS/image they reference | 23/23 pages 200, 0 broken assets ✅ |
| T-D5 | Languages and titles | `lang` + `<title>` of each page | kk/ru/en correct on all 21 language pages ✅ |
| T-D6 | Kazakh letters | Kazakh home page source and screenshot | ә ғ қ ң ө ұ ү і present and rendered correctly (L1) ✅ |
| T-D7 | Language switch keeps page | Clicked "Қазақша" on `/en/projects.html` | Opened `/kk/projects.html`, `lang="kk"`, choice saved ✅ (L4→L5) |
| T-D8 | Root redirect + remembered choice | Opened `/` after choosing ҚАЗ | Redirected to `/kk/index.html` ✅ |
| T-D9 | Mobile layout 375 × 812 | Device emulation | No horizontal scroll; menu button opens the 7 links, `aria-expanded="true"` ✅ (L1, L2) |
| T-D10 | Form validation (live) | Submitted Kazakh contact form with empty name/message and `abc@` | 3 Kazakh error messages, `aria-invalid` on 3 fields, focus on first field ✅ (L3) |
| T-D11 | 404 | Opened `/no-such-page` | HTTP 404 + trilingual 404 page ✅ (L6) |
| T-D12 | Desktop layout | 1280 px pane | One-row navigation, content readable ✅ (L4) |

**Defect found only on the deployed site — D-10:** right after the first upload, opening `/` still showed InfinityFree's "Welcome to your InfinityFree website" page from the browser cache of a visit made before the upload (the server already returned the new page — verified with `fetch('/', {cache: 'reload'})`). Fix: none needed in code — `index.html` is sent with `Cache-Control: no-cache`, so this only affects browsers that opened the empty site before launch; a reload fixes it. Recorded as a hosting limitation.

## 4. Manual user test

Performed on **06.12.2026** with the checklist `docs/manual-user-test-checklist.md` against `https://kamaliyev.gt.tc`.
Tester: another person (not the author), without help from the author; the tester's name is not published. Devices: a smartphone and a computer.

| # | Task | Expected | Result |
|---|---|---|---|
| M-01 | Open the site; which language opened? | Device language | Phone: **English**; computer: **Russian** — each followed the device/browser language ✅ |
| M-02 | Find the author's school | School-gymnasium No. 200 | Found "School-gymnasium No. 200" ✅ |
| M-03 | Switch language on Projects | Same page, other language | "Everything switches" ✅ |
| M-04 | Open the mobile menu, go to Plans | Menu works | Opens ✅ |
| M-05 | Press "Send" on the empty form | Error messages | Errors shown ✅ |
| M-06 | Fill the form correctly and send | E-mail app opens with the text | Works ✅ |
| M-07 | Keyboard only (Tab) on the computer | Skip link first, visible focus | Works ✅ |
| M-08 | Read the Kazakh home page | Natural Kazakh, correct letters | "Everything is correct; it could be even better, but it is acceptable" ✅ (no concrete error named) |
| M-09 | Open a non-existing address | 404 page | 404 page shown ✅ |
| M-10 | Free comment | — | "Convenient — works like a normal portfolio site" |

**Result:** 10/10 tasks completed without help; no defects found. The only suggestion (M-08: Kazakh wording "could be even better") has no concrete error, so it was added to the backlog as *B-13 — professional proof-reading of the Kazakh text* (Could) instead of a change before release.

## 5. Hosting limitations (known)

- InfinityFree shows a JavaScript security check (`__test` cookie) on the first visit; clients without JavaScript or cookies (some bots, `curl`) see the check page instead of the site. This is outside the author's control and is mentioned in the privacy statement.
- The free plan has no outgoing e-mail, so the contact form uses `mailto:` (DD-02); visitors without an e-mail program can copy the address shown below the form.
- Free hosting has daily hit/CPU limits and no uptime guarantee; the source code (tag `v1.0`) and the `deploy` branch in GitHub are the backup (risk R-04).
- A browser that opened the empty site before launch may show the cached InfinityFree welcome page at `/` once (D-10); a reload fixes it.
- The free SSL certificate must be renewed by the host; HSTS is kept short (300 s) to avoid locking visitors out if renewal fails.

## 6. Reflection

**From first prompt to launch.** I did not start with a prompt. I started with requirements, a privacy review and a design, because the brief makes me responsible for every claim and every line. That changed the first prompt (E2). Instead of "make me a portfolio site", it gave the AI the requirement IDs, a repository map, the hosting and CSP constraints, and a closed list of facts it was allowed to use. The first usable version already built 23 pages in three languages, but it was not ready to publish. The AI had guessed roles in my projects. It used calqued Kazakh terms such as *болжамдарды тексеру* instead of *гипотезаларды тексеру*. It wrote "this site uses no cookies", which is false on InfinityFree because the host sets its own `__test` cookie. My work was the difference between "generated" and "true": I read every string in all three content files, corrected the Kazakh and Russian wording, and made the privacy statement honest.

**What I verified and how.** I did not accept any AI statement without evidence. A separate testing agent (E3) wrote 20 test functions that execute 122 cases against the acceptance criteria. On its first run it found two real accessibility defects: the root and 404 pages had no skip link. The debugging exchange (E4) fixed them, and I re-ran the full suite to confirm. When the refactoring agent (E5) said the output was unchanged, I rebuilt both versions myself and compared them with `diff -r`. They were identical. The same agent also claimed the folder was "not a git repository", which was simply wrong. That reminded me that a confident AI sentence is not evidence. The review agent (E6) found the most serious problem in the project: my own student ID was written in plain text inside the privacy test and the AI evidence, and both would have gone to a public GitHub repository. I replaced it with a SHA-256 check, redacted the evidence and rewrote the git history before the first push. I also rejected one review finding, because the "unverified" project claims were true, and corrected two fixes that did not fit InfinityFree. On the live site I checked the HTTPS redirect, the security headers, the Kazakh letters, all three languages, every page, the 404 page and the mobile layout.

**Remaining limitations.** The contact form depends on the visitor having an e-mail program, because the free plan cannot send mail. Visitors without JavaScript or cookies first see InfinityFree's security check, which I cannot remove. HSTS is only 300 seconds until the free certificate has been renewed at least once. Three low-severity review findings (duplicated CSS utility rules, no dark-mode accessibility run, and less detailed build error messages) are in the backlog. The Kazakh text was reviewed by me, not by a professional editor.

**Next improvement.** First, I will run the accessibility tests in dark mode and fix any contrast issues there. Then I want to add a small data project to the Projects page. That project is my real goal for an internship in data analytics: a cleaned public dataset, a model evaluated honestly, and a Power BI or notebook report, linked from GitHub. Adding it will also test whether the content-in-JSON design really makes updates easy in all three languages.

**What I learned.** Vibe coding made the typing fast. The engineering was in what I did not let the AI decide: what is true, what is private, and what counts as "done".
