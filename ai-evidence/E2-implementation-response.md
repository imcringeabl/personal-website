The first version of the site is built: `python3 build.py` runs cleanly and produces 23 HTML pages in `public/` (7 pages × 3 languages, plus the root chooser and the 404 page). I tested it in a headless Chrome and every check passed. I did not commit anything.

## Files I created (all under /home/claude/site/)
- `build.py`
- `content/site.json`, `content/en.json`, `content/ru.json`, `content/kk.json`
- `templates/base.html`, `home.html`, `education.html`, `learning.html`, `projects.html`, `life.html`, `plans.html`, `contact.html`, `root.html`, `404.html`
- `src/assets/css/style.css`, `src/assets/js/main.js`, `src/.htaccess`
- `src/assets/img/favicon.svg` — I added this; it wasn't in the repository map. It's an "AK" monogram, and it stops the browser's missing-favicon 404 error.

## How to build
`python3 build.py` (needs Jinja2), then upload the contents of `public/` to `htdocs/`.
- The build exits with code 1 and names the problem if a language misses a key from `en.json`, has a list of a different length, or has an empty translation. I tested this by deleting a key from kk.json.
- CSS, JS and image links get a `?v=<hash>` suffix, so `.htaccess` can safely cache them for 30 days.

## What the browser tests confirmed
- **Root redirect:** with a Russian browser, `/` goes to `/ru/index.html`. After choosing ҚАЗ on `/ru/projects.html`, you land on `/kk/projects.html` with `lang="kk"`, and `/` then remembers kk.
- **Mobile:** no horizontal scroll at 320 and 360 px, and the menu button opens the nav (`aria-expanded` changes).
- **Header:** stays on one row from 900 to 1920 px in all languages. At exactly 760 px the kk/ru nav wraps to a second row.
- **Contact form:**
  - errors appear in the page language and focus goes to the first invalid field;
  - a valid form produces an encoded `mailto:a_kamaliyev@kbtu.kz?subject=…&body=…`;
  - without JS, the form falls back to `action="mailto:"`, so the message is never put into a URL query string.
- **Code and console:** no inline styles, scripts or event handlers; exactly one h1 per page; no console errors.
- **Contrast:** at least 5.6:1 everywhere, light and dark.
- **Size:** about 30 KB per page plus the photo.

## Things you should check
1. **Kazakh wording, all of `kk.json`:**
   - nav labels Оқу and Оқудан тыс (Life); Мәзір for Menu;
   - "қауіпсіздік тақырыптамалары (security headers)", "сұраныстар жиілігін шектеу (rate limiting)", "деректердің ағып кетуі (data leakage)";
   - "Тереңдетілген статистика", and the Statistics course text (үлестірімдер, таңдама);
   - "желіаралық экрандар" for firewalls; "хатыңызға қуанышты боламын".
2. **Russian wording:**
   - I translated Advanced Statistics as «Углублённая статистика», and named Software Engineering «Программная инженерия (Software Engineering)» in both ru and kk;
   - the Life page is «Вне учёбы».
3. **Roles I had to guess.** You only gave a role for Student Marketplace, but the requirements need a role on every project, so I wrote "Developer" for FlashLearn and Daytracker, "Front-end developer" for EduFlow, and "ML pipeline and Power BI report" for MDQ. Please confirm each one, and whether each was solo or team work. I also labelled Daytracker's context "Web app" because you didn't give one.
4. **Course descriptions I wrote myself:** the three in-progress courses have short generic descriptions. The Cisco one (threats, network defence, access control, firewalls, cryptography) may not match the actual course modules.
5. **University name:** I used "Kazakh-British Technical University" as you wrote it, and «Казахстанско-Британский…» / «Қазақстан-Британ…» in ru/kk. Your profile says "Kazakhstan-British", so check which you want.
6. **Things I added:**
   - an Interests/Tools tag block on Home;
   - "Completed" / "In progress" badges on Learning;
   - an internship call-to-action on Plans.
   Remove any you don't want.
7. **Full URLs for search engines:** `content/site.json` has `"base_url": ""`, so the hreflang/x-default links are relative. Set it to your InfinityFree URL once you have it; Google prefers full URLs there.
8. **`.htaccess`:** it uses mod_headers, mod_expires and `Require all denied`, and sets HSTS without conditions. I couldn't test it here because there's no Apache, so check the headers and the HTTPS redirect on the deployed site. InfinityFree's JavaScript security check runs in front of the site and could interact with the redirect.
9. **Files I didn't write:** `git status` shows other files I didn't create (`AGENTS.md`, `LICENSE`, `requirements.txt`, some `ai-evidence/*`), plus changes to `docs/01` and `docs/02` that weren't mine. Something else may be editing the repository at the same time.
