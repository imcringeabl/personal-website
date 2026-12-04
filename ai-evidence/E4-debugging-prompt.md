Debug and fix the failing tests of my personal website. Keep the fix minimal and do not touch tests/ unless a test itself is wrong (explain if so).

## Context
- Repo: /home/claude/site (see AGENTS.md for conventions: all text in content/*.json, no inline scripts/styles, 3 languages).
- Requirements: docs/01-requirements.md (AC-08, NFR-02, NFR-03, NFR-05).
- Relevant files: templates/root.html, templates/404.html, templates/base.html (has the working skip link), src/assets/css/style.css, content/*.json, src/.htaccess, tests/test_site.py.

## Failing output of `python3 -m pytest -q tests`
```
            for v in result["violations"] if v["impact"] in ("critical", "serious")
        ]
        assert not bad, f"axe violations on {path}:\n" + "\n".join(bad)
    
        # First Tab stop is the visible "Skip to content" link pointing to <main>.
        page.goto(base_url + path)
        page.keyboard.press("Tab")
        focused = page.evaluate(
            "() => { const e = document.activeElement; const r = e.getBoundingClientRect();"
            " return {cls: e.className, href: e.getAttribute('href'), text: e.textContent.trim(),"
            " visible: r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight,"
            " outline: getComputedStyle(e).outlineStyle + ' ' + getComputedStyle(e).outlineWidth}; }"
        )
>       assert focused["href"] == "#main" and "skip-link" in (focused["cls"] or ""), f"first Tab stop on {path}: {focused}"
E       AssertionError: first Tab stop on /404.html: {'cls': '', 'href': '/kk/index.html', 'text': 'Басты бетке өту →', 'visible': True, 'outline': 'solid 3px'}
E       assert ('/kk/index.html' == '#main'
E         
E         - #main
E         + /kk/index.html)

tests/test_site.py:338: AssertionError
=========================== short test summary info ============================
FAILED tests/test_site.py::test_ac08_accessibility_axe_h1_alt_skip_link[/index.html]
FAILED tests/test_site.py::test_ac08_accessibility_axe_h1_alt_skip_link[/404.html]
2 failed, 116 passed, 1 skipped in 60.41s (0:01:00)
```

## Also reported by the test author (no running test yet)
1. src/.htaccess differs from NFR-05: CSP has `img-src 'self'` (NFR says `'self' data:`), `frame-ancestors 'none'` (NFR says `'self'`), `X-Frame-Options: DENY` (NFR says `SAMEORIGIN`), plus extra `font-src`/`connect-src`.
2. Home page titles do not follow NFR-02 "Page – Abylaikhan Kamaliyev" (EN home title is "Abylaikhan Kamaliyev — Information Systems student at KBTU").

## Tasks
1. Find the root cause of both failures and fix them. The skip-link text must come from content JSON in all three languages (the root and 404 pages are trilingual — choose a sensible approach and explain it).
2. For the .htaccess vs NFR-05 mismatch: tell me which side should change and why (security trade-off), and make the change in the file you recommend. If you recommend changing the requirement, change docs/01-requirements.md NFR-05 and the AC-11 test expectations accordingly.
3. Fix the home titles in all three languages to the NFR-02 pattern (in Kazakh/Russian use the translated word for "Home").
4. Run `python3 -m pytest -q tests` and report: root cause, files changed, final result.
