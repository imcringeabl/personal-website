I finished the refactor and the rebuilt site is byte-for-byte identical to the old one. The tests pass: 118 passed, 1 skipped.

**What changed** (lines before → after)

| File | Before | After | Change |
|---|---|---|---|
| `templates/_macros.html` | – | 33 | New file with two macros:<br>• `head(prefix)` writes the shared `<head>`: charset, viewport, favicon, stylesheet and the deferred `main.js`. Each page passes its own tags (title, meta, hreflang links) in a `{% call %}` block.<br>• `card_section(id, heading, items, list_class, badge=none)` writes `<section class="section reveal" aria-labelledby="<id>-title">` with an `h2` and a list of `{name, text}` cards. `badge` is optional and takes `{"text", "class"}`. |
| `templates/base.html` | 72 | 68 | Uses `m.head(prefix)`. |
| `templates/root.html` | 35 | 31 | Uses `m.head(prefix)`. |
| `templates/404.html` | 31 | 27 | Uses `m.head(prefix)`. |
| `templates/life.html` | 43 | 14 | Three `card_section` calls: interests and hobbies use `cards`, activities uses `stack-list`. |
| `templates/learning.html` | 31 | 14 | Two `card_section` calls with badges: `badge badge-done` for completed, `badge` for in progress. |

Templates total went from 407 to 382 lines. Every `id`, `aria-labelledby`, class name and the element order are unchanged.

**Not converted, on purpose:**
- `plans.html`: it is a bare `<ol class="plans">` with an `h2` inside each item and no section heading, so it doesn't fit the macro.
- `education.html`: it uses a single `article` holding a `dl` or a `p`, not a list of name/text cards.

Forcing either into the macro would have changed the generated HTML.

I did not touch the content JSON, CSS, JS or `build.py`.

**Diff result**
- I rebuilt `public/` from the original templates first, then copied it to `/tmp/public-before`.
- After the refactor, plain `diff -r /tmp/public-before public` reports no differences at all. The asset version hashes are the same too.
- My normalising script, `/tmp/normdiff.py` (collapses whitespace between tags), also reports "28 files compared, 0 differences".
- My first version added a few extra blank lines. I removed them with `{{ caller().rstrip() }}` in the head macro and `{%- endmacro %}` in `card_section`, so there are no remaining differences to explain.

**Test result**
`python3 -m pytest -q tests` gives 118 passed, 1 skipped. The skipped test is AC-11 (`tests/test_site.py:443`), which only runs when `SITE_URL` points at the deployed site.

Nothing is committed: `/home/claude/site` is not a git repository.
