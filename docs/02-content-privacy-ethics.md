# 02 — Content inventory, privacy and ethics (T2)

## 1. Content inventory (all three languages)

All texts exist in `content/en.json`, `content/ru.json`, `content/kk.json` with identical keys (the build fails if a key is missing). Kazakh and Russian versions were reviewed by the author (native Kazakh speaker, fluent Russian).

| ID | Item | Pages | EN | RU | KK | Source / owner | Licence / permission |
|---|---|---|---|---|---|---|---|
| CI-01 | Name, short introduction | Home | ✔ | ✔ | ✔ | Author | Own text |
| CI-02 | Portrait photo (blurred, night city) | Home | alt ✔ | alt ✔ | alt ✔ | Photo of the author, provided by the author; no other people in the frame; EXIF metadata checked — none present | Own photo, published with the author's consent |
| CI-03 | KBTU, major, year of study | Education | ✔ | ✔ | ✔ | Author | Fact |
| CI-04 | Previous school: School-gymnasium No. 200, Almaty | Education | ✔ | ✔ | ✔ | Author | Fact (no graduation grades) |
| CI-05 | Completed subjects: Statistics, OOP, Databases + descriptions | Learning | ✔ | ✔ | ✔ | Author (course descriptions in own words) | Own text |
| CI-06 | Courses in progress: Software Engineering, Advanced Statistics, Cisco NetAcad Cybersecurity | Learning | ✔ | ✔ | ✔ | Author | Own text; "Cisco" and "NetAcad" are trademarks of Cisco, used only as names |
| CI-07 | Projects: Student Marketplace (author's team role: *architecture & security*), FlashLearn, EduFlow, Daytracker (incl. real-time chat via Server-Sent Events), MDQ 2026 solution (incl. the observed ROC-AUC = 1.0 treated as a data-leakage warning) | Projects | ✔ | ✔ | ✔ | Author's own projects; facts confirmed by the author during review R-06; Student Marketplace is a team project — only the author's own role is described | Teammates are not named (no permission asked) |
| CI-08 | Hobbies: coffee making, PC games, sport | Life | ✔ | ✔ | ✔ | Author | Own text |
| CI-09 | Achievements / activities: Mastercard Data Quest 2026 participation, Cisco NetAcad course, PortSwigger Web Security Academy practice | Life | ✔ | ✔ | ✔ | Author | Participation only — no prize is claimed |
| CI-10 | Plans | Plans | ✔ | ✔ | ✔ | Author | Own text |
| CI-11 | University e-mail, GitHub profile link | Contact, footer | ✔ | ✔ | ✔ | Author | Professional contacts chosen for publication |
| CI-12 | Privacy statement | Contact | ✔ | ✔ | ✔ | Author | Own text |
| CI-13 | Icons | All | — | — | — | Drawn inline as simple SVG paths written for this site | Own work, MIT |
| CI-14 | Fonts | All | — | — | — | System font stack (no downloaded fonts) | Not distributed |
| CI-15 | Navigation labels, buttons, validation messages, page titles, meta descriptions, 404 texts | All | ✔ | ✔ | ✔ | Author | Own text |

No certificates, third-party photographs, logos or external images are used.

## 2. Classification of personal details

| Detail | Class | Reason |
|---|---|---|
| Full name (Abylaikhan Kamaliyev) | Public | Needed for a personal site |
| University, major, year | Public | Required content |
| Previous school (No. 200, Almaty) | Public | Required content; it is a large public school, not a home location |
| City (Almaty) | Public | Only the city; no district or address |
| Portrait photo | Public | Own blurred photo; author agreed |
| University e-mail (a_kamaliyev@kbtu.kz) | Public | Professional, can be closed after graduation |
| GitHub profile (imcringeabl) | Public | Professional portfolio |
| Personal Gmail | Private | Not needed; reduces spam and account-takeover risk |
| Phone number | Omitted | Not required, high misuse risk |
| Home address | Omitted | Forbidden by the brief |
| Student ID | Omitted | Private identifier — also not used in the hosting subdomain (decision after review E1) |
| Grades, GPA, transcripts, documents | Omitted | Forbidden by the brief |
| Job / employer | Omitted | Not related to the brief; private |
| Date of birth, age | Omitted | Not needed |
| Teammates' names | Omitted | No permission obtained |
| Photos of other people | Omitted | No permission obtained |

## 3. Privacy and ethical risk assessment

| Risk | Where it could happen | Assessment | Control |
|---|---|---|---|
| **Oversharing** | About/Contact pages, photo, AI-written bio | Medium | Classification table above; content inventory review before every release; automated test AC-09 searches the built pages for phone-like numbers, the student ID and the personal Gmail address. |
| **Copyright** | Images, icons, fonts, code snippets from AI | Low | Only own photo and own SVG icons; system fonts; no copied templates; AI output reviewed; code licensed MIT, personal content "all rights reserved" (see LICENSE). |
| **False claims** | AI assistant tends to invent awards, percentages, "expert" titles | High | The AI was given only the facts from the inventory; the author removed every unsupported claim (e.g. "winner", "expert", invented numbers). MDQ 2026 and Cisco NetAcad are described as participation / course in progress. |
| **Bias in generated text** | Gendered or exaggerated self-promotion, Russian-centric Kazakh translations (calques), stereotypes about gamers | Medium | Neutral, factual tone; Kazakh text reviewed by a native speaker; no comparison with other people. |
| **Account security** | GitHub, InfinityFree, e-mail accounts | Medium | Unique passwords + 2FA on GitHub and e-mail; no passwords or FTP credentials in the repository, report or `04_Demo.txt`; `.gitignore` excludes `.env` / FTP configs. |
| **Data from visitors** | Contact form | Low | Form does not send data to any server; it opens the visitor's own e-mail program; nothing is stored or logged by the site. |

## 4. Contact method

The site publishes only the **university e-mail** and the **GitHub profile**. The contact form builds a `mailto:` message in the visitor's own e-mail client, so the site never receives, stores or forwards personal data, and no server-side secret (SMTP password) is needed.
