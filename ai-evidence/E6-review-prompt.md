Act as a strict code reviewer. Review my personal-website repository against its requirements, security, accessibility and maintainability. Do NOT modify any file — produce findings only.

## Context (read these first)
- /home/claude/site/AGENTS.md — scope, repo map, conventions, content rules
- /home/claude/site/docs/01-requirements.md — FR-01…FR-12, NFR-01…NFR-09, AC-01…AC-15
- /home/claude/site/docs/02-content-privacy-ethics.md — what may be published
- /home/claude/site/docs/03-design.md — architecture and design decisions DD-01…DD-05
- Code: build.py, templates/, content/*.json, src/assets/css/style.css, src/assets/js/main.js, src/.htaccess, tests/
- Hosting: InfinityFree free plan (Apache with .htaccess, TLS terminated in front, JavaScript anti-bot "__test" cookie challenge in front of the site, no mail(), no SSH).

## Review checklist
1. Requirements: is every FR/NFR actually implemented? Anything claimed in docs but missing in code?
2. Security: .htaccess (HTTPS redirect loop risk on InfinityFree, headers, CSP correctness for the pages as built, HSTS), JS (DOM XSS, mailto injection, open redirect in the root redirect, storage handling), secrets, dependency risk.
3. Accessibility: semantics, landmarks, focus management, form errors, contrast, reduced motion, language attributes on mixed-language content (e.g. English names inside Kazakh pages, language names in the switcher).
4. Maintainability: duplication, dead code, unused CSS/JS, naming, build-script error handling, tests quality.
5. Content truthfulness/privacy: anything that looks invented, exaggerated, or private.

## Output format
A numbered list of findings. For each: ID (R-01…), severity (high/medium/low), file:line, problem, evidence (quote ≤ 2 lines), and a concrete suggested fix. Finish with the top 3 fixes you would do first. Be specific; no generic advice. Max ~900 words.
