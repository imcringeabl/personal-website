# Personal website — Abylaikhan Kamaliyev

Personal website of a 3rd-year **Information Systems** student at **KBTU** (Almaty) in **Kazakh, Russian and English**.
Built for *Software Engineering — TSIS #01 "Vibe-Coded Personal Website"* through a documented AI-assisted (vibe-coding) workflow.

- **Live site:** https://kamaliyev.gt.tc (InfinityFree free subdomain, HTTPS)
- **AI coding assistant:** Claude (claude.ai, model Claude Opus 5.5) — every prompt and response is in [`ai-evidence/`](ai-evidence/)
- **Agent instructions:** [`AGENTS.md`](AGENTS.md)

## Features
- 7 pages × 3 languages (Home, Education, Learning, Projects, Life, Plans, Contact) + language chooser + 404
- Language switcher on every page keeps you on the same page; root page detects the browser language and remembers your choice
- Responsive (320–1920 px), mobile menu, keyboard accessible, `prefers-reduced-motion`, dark mode via `prefers-color-scheme`
- Contact form with validation in the page language; opens the visitor's own e-mail program (`mailto:`), stores nothing
- No cookies from the site's code, no trackers, no CDNs, no frameworks; strict CSP and security headers in `.htaccess`

## Project structure
```
content/        site.json + en.json / ru.json / kk.json   (all visible text)
templates/      Jinja2 templates (base, pages, root chooser, 404)
src/assets/     css/style.css, js/main.js, img/
src/.htaccess   HTTPS redirect, UTF-8, security headers, 404, caching
build.py        content + templates -> public/
tests/          Playwright + axe-core tests (AC-01 … AC-15)
docs/           requirements, privacy/ethics, design + UML (Mermaid), testing, review, launch
ai-evidence/    exact prompts and full responses of the AI exchanges (E1–E6)
```

## Build, run, test
```bash
pip install -r requirements.txt          # jinja2, pillow, playwright, pytest
python -m playwright install chromium
npm ci --prefix tests                    # axe-core (test-only), pinned in tests/package.json

python3 build.py                         # -> public/
python3 -m http.server -d public 8000    # http://localhost:8000
python3 -m pytest -q tests               # full test suite
SITE_URL=https://<subdomain> python3 -m pytest -q tests -k ac11   # checks on the deployed site
```

## Deploy (InfinityFree)
1. `python3 build.py`
2. InfinityFree → Hosting account → **File Manager** → open `htdocs/`, delete the default `index2.html`.
3. Upload the **contents** of `public/` (including the hidden `.htaccess`) into `htdocs/` — or upload `release.zip` and use *Upload & Unzip*. The `deploy` branch holds exactly the files that are live.
4. InfinityFree → **SSL Certificates** → issue a free certificate for the subdomain; then open the `https://` address.

## Documentation
| Task | Document |
|---|---|
| T1 Requirements & Agile plan | [docs/01-requirements.md](docs/01-requirements.md) |
| T2 Content, privacy, ethics | [docs/02-content-privacy-ethics.md](docs/02-content-privacy-ethics.md) |
| T3 Design & UML | [docs/03-design.md](docs/03-design.md), [docs/diagrams/](docs/diagrams/), [docs/wireframes/](docs/wireframes/) |
| T4 Implementation & AI workflow | [docs/04-implementation.md](docs/04-implementation.md) |
| T6 Testing & traceability | [docs/05-testing.md](docs/05-testing.md) |
| T7 Agentic review | [docs/06-agentic-review.md](docs/06-agentic-review.md) |
| T8 Launch & reflection | [docs/07-launch-reflection.md](docs/07-launch-reflection.md) |

## License
Code: MIT. Personal texts and photo: all rights reserved. See [LICENSE](LICENSE).
