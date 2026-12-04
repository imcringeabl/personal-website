# Manual user test — checklist (T6)

Tester: ________________________ (another person, not the author)   Date: __________
Device / browser 1 (phone): ____________________   Device / browser 2 (computer): ____________________
Site URL: https://________________________

The tester does the tasks **without help**; the author only watches and writes notes.

| # | Task for the tester | Expected | Result (OK / problem + note) |
|---|---|---|---|
| M-01 | On the phone open the site address. Which language opened? | Phone language (kk/ru/en) | |
| M-02 | Find where the author studied at school. | Education → School-gymnasium No. 200 | |
| M-03 | Switch to another language while on the Projects page. | Same Projects page, other language | |
| M-04 | Open the menu on the phone and go to Plans. | Menu opens/closes, Plans page opens | |
| M-05 | Press "Send" on the empty contact form. | Error messages in the current language | |
| M-06 | Fill the form correctly and press Send. | E-mail app opens with text filled in | |
| M-07 | On the computer, use only the Tab key to reach "Projects" and open it. | First Tab = "Skip to content"; focus visible | |
| M-08 | Read the Kazakh home page. Is anything strange, untranslated or wrong? | Natural Kazakh, letters ә ғ қ ң ө ұ ү һ і shown | |
| M-09 | Open https://SITE/abc-not-exist | 404 page with links | |
| M-10 | Anything confusing or broken? (free comment) | — | |

Defects found → write them into docs/05-testing.md §4 with the fix and the commit.
