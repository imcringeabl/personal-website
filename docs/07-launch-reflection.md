# 07 — Deployment, launch evidence and reflection (T8)

## 1. Iteration log (final)

| Iteration | Dates | Delivered | Checkpoint criteria checked | What changed after the checkpoint |
|---|---|---|---|---|
| 1 | 04.12.2026 | B-01…B-08: requirements, privacy review, design + UML, AI-generated first version, three languages, responsive layout, form, root detection, `.htaccess`, 404 | #01 Requirements approval (scope, public/private content, stories, criteria, backlog) · #02 Design approval (sitemap, wireframes, UML, architecture, multilingual plan) | After planning review E1: measurable FRs, AC-12…AC-15, NFR-09, FR-10 → Could, no student ID in subdomain, timeboxes. After author content review: Kazakh terminology, interests on Life, honest cookie statement |
| 2 | 04.12–06.12.2026 | B-09…B-11: automated tests, debugging, refactoring, agentic review and fixes, deployment, launch checks | #03 Prototype review (first version, repo structure, risks) · #04 Quality review (traceability, tests, defects, agentic review) · #05 Launch review (URL, evidence, reflection) | D-01…D-09 fixed (docs/05 §4); review decisions R-01…R-16 (docs/06); HSTS shortened for launch; `base_url` set to the live URL |

Teacher supervision: {{TEACHER_FEEDBACK}}

## 2. Release record

| Item | Value |
|---|---|
| Public URL (HTTPS) | {{URL}} |
| Hosting | InfinityFree free plan, free subdomain, upload via File Manager (*Upload & Unzip* of `release.zip` into `htdocs/`) |
| Repository | https://github.com/imcringeabl/personal-website |
| Release tag | `v1.0` |
| Final commit identifier | {{COMMIT}} |
| Launch date | {{DATE}} |
| Build | `python3 build.py` → 23 HTML files + assets + `.htaccess`, ~167 KB in total |

## 3. Deployed-site checks

{{DEPLOYED_CHECKS}}

## 4. Manual user test

{{MANUAL_TEST}}

## 5. Hosting limitations (known)

- InfinityFree shows a JavaScript security check (`__test` cookie) on the first visit; clients without JavaScript or cookies (some bots, `curl`) see the check page instead of the site. This is outside the author's control and is mentioned in the privacy statement.
- The free plan has no outgoing e-mail, so the contact form uses `mailto:` (DD-02); visitors without an e-mail program can copy the address shown below the form.
- Free hosting has daily hit/CPU limits and no uptime guarantee; source code and `release.zip` in GitHub are the backup (risk R-04).
- The free SSL certificate must be renewed by the host; HSTS is kept short (300 s) to avoid locking visitors out if renewal fails.

## 6. Reflection

{{REFLECTION}}
