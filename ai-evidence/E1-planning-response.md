I read `/home/claude/site/docs/01-requirements.md` and `/home/claude/site/docs/02-content-privacy-ethics.md`. No files were changed.

1. **Coverage gaps**
   - **InfinityFree hosting (C-01, B-11):** no FR/NFR/AC says the site must be live on an InfinityFree subdomain. Add NFR-09 for this.
   - **Meaningful titles (NFR-08):** it only asks for translated titles. Add an AC: each page has a unique `<title>` in the form "Page – Name".
   - **Grades/documents (NFR-04, AC-09):** AC-09 searches only for phone, ID, address and Gmail. Add grades/GPA, PDF/DOC links and photo EXIF.
   - **Desktop (NFR-01):** only the 360 px case has an AC (AC-05). Add a 1920 px AC.
   - **Interests (FR-05):** it covers hobbies only. Add academic/professional interests such as data analytics and ML.
   - **No AC at all:** FR-03, FR-05, FR-06, FR-11, NFR-06 and NFR-07 have none.

2. **Untestable or ambiguous, with rewrites**
   - **FR-01:** "short introduction" becomes ≤ 60 words; "clearly visible" becomes "selector in the header, visible without scrolling at 360 px".
   - **FR-03:** "accurate short descriptions" becomes ≤ 40 words each, signed off in CI-05.
   - **FR-04:** "where publishing is safe" should list the allowed URLs (GitHub profile plus named public repos only). Right now FR-04 and AC-04 don't fully agree.
   - **FR-05 / FR-06:** give minimum counts, e.g. ≥ 3 hobbies, ≥ 2 activities, ≥ 2 plans.
   - **FR-10 / AC-03:** two scenarios are packed into one AC; split them. Also define the fallback for other languages (→ en) and the storage used (localStorage).
   - **AC-07:** cannot be automated because it needs the visitor's mail program. Rewrite as "the `mailto:` href contains the address, encoded subject and body".
   - **NFR-03:** "WCAG target" becomes "0 serious/critical axe issues on all 24 pages (8 pages × 3 languages)". axe cannot check reduced motion, so it needs a manual check.
   - **NFR-04 / AC-11 conflict with C-02:** InfinityFree's challenge sets a `__test` cookie and runs host JS, so "no cookies" and "no inline scripts" (NFR-05) fail on the live site. Rewrite as "the site's own code sets no cookies" and mention the host cookie in the privacy statement.
   - **NFR-05:** "validated and encoded" is vague. List the exact headers and CSP values (`script-src 'self'`).

3. **False-claim and oversharing risks**
   - **Iteration log (header, §7):** the doc says "Version 1.1 (after iteration 2)" and claims tests, agent review, release tag and docs/05–07. Those docs don't exist yet. Mark these as planned until they are done.
   - **Student ID (§2 of docs/02):** don't put it in the subdomain. It breaks the brief's no-private-identifiers rule and AC-09 would fail.
   - **Linked GitHub (CI-07, CI-11):** everything on the profile is effectively published. Check repos, commit history (teammate names in Student Marketplace, the second account), secrets, and whether MDQ 2026 rules allow publishing the solution or data.
   - **Factual claims (CI-05, CI-06, R-03):** confirm "3rd year", the completed subjects and "native Kazakh speaker" are exactly true. Describe EduFlow and FlashLearn as coursework.
   - **Achievements (CI-09):** participation-only wording is honest. Avoid padding it with "achievement" language.
   - **Locatability (CI-04, §2 of docs/02):** photo + school No. 200 + Almaty together narrow down where you are. This is acceptable, but keep the photo blurred.

4. **MoSCoW and the two iterations (B-01…B-12)**
   - **No "Could" items:** 8 of 11 items are Must, so the prioritisation doesn't really rank anything. Move B-07 (FR-10) to Could and leave B-06 (FR-08) as Should.
   - **B-08:** it mixes HTTPS and headers with the 404 page. HTTPS is required by the brief, so split it: HTTPS/headers is Must, 404 is Should.
   - **Iteration 2 is overloaded:** it holds 6 items, including Playwright tests, the review and deployment, and InfinityFree account and SSL activation can take hours. Deploy a skeleton in iteration 1 (move part of B-11 there).
   - **Dates:** add timeboxes, e.g. iteration 1 = 04–05.12 and iteration 2 = 05–06.12, with a buffer before 06.12 23:59.
   - **Verdict:** realistic for ~2 days only with these cuts and early deployment. As written, it is optimistic.
