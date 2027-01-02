# Reviewer — meatloaf cut, 2027-01-02 pass

Cut file: `custom_components/kitchen_cooking_engine/www/recipes/beef/ground/meatloaf.md`
Leaves: `meatloaf-air_fryer.md`, `meatloaf-oven_roast.md`, `meatloaf-slow_cooker.md`, `meatloaf-smoker.md`, `meatloaf-steam.md`
Plan: `/tmp/meatloaf-plan.md` (deleted by Top agent; not available)

Fresh Reviewer. No files of the cut or its leaves were edited by this review.

## 1. New sources opened and checked

All six new URLs opened on 2027-01-02. Author, title, publication, group and temperature match the records.

- **ICA, "Köttfärslimpa med gräddsås"** — https://www.ica.se/recept/kottfarslimpa-med-graddsas-723129 (published 2017-11-27). Page: "Tillaga köttfärslimpan i ugn till en innertemperatur på 72°C." and "Sätt på ugnen på 225°C, över- och undervärme." and "Sätt in den mitt i ugnen tills limpornas innertemperatur är 72°C, ca 25 minuter." Record 7 (oven_roast): Swedish, Group D, 225 °C, 72 °C, ca 25 min. Ingredients, Serves 4 and sauce match. OK.
- **Panlasang Pinoy, Vanjo Merano, "Pork Embutido (Steamed Filipino Meatloaf)"** — https://panlasangpinoy.com/pork-embutido-steamed-filipino-meatloaf (published 2016-11-11). Page: "The pork is fully cooked when the center of a roll reaches 160°F." and "Steam the embutido over medium heat for 60 minutes." Record 1 (steam): Filipino, Group A, 160 °F / 71 °C. Ingredients and steps match. OK.
- **Saveur, Monica Floirendo, "Embutido (Filipino Meat Loaf)"** — https://www.saveur.com/article/Recipes/filipinio-meatloaf (Jan/Feb 2012 issue). Page: "Cook until an instant-read thermometer inserted into the middle of the meat loaves reads 160°, about 1 hour." Record 2 (steam): Filipino, Group A, 160 °F / 71 °C. Ingredients and steps match. OK.
- **A Dash of Soy, Christine Gong, "Chinese Meatloaf (Steamed Pork Patty) | 蒸肉餅"** — https://adashofsoy.com/blog-1/2021/06/10/chinese-meatloaf (published 2021-06-10, updated 2026-11-06). Page: "Ground pork should reach 160°F (71°C)." and "Steam for 8-9 minutes". Record 3 (steam): Chinese, Group A, 160 °F / 71 °C. Ingredients and steps match. OK.
- **Diversivore, Sean, "Vietnamese Egg Meatloaf (Chả Trứng Hấp)"** — https://www.diversivore.com/vietnamese-egg-meatloaf (2019-03-19). Page: "it's done at 71°C (160°F)" and "steam for 20 minutes". Record 4 (steam): Vietnamese, Group A, 71 °C / 160 °F. Ingredients, 20 min steam and 15 min rest match. OK.
- **ResepKoki, Atsarina Luthfiyyah, "Resep Rolade Daging Sapi"** — https://resepkoki.id/resep/resep-rolade-daging-sapi (2019-11-10). Page: "Kukus kurang lebih 30 menit. Angkat dan dinginkan."; no internal temperature stated. Record 5 (steam): Indonesian, Group A, 30 min steam, non-numeric. Ingredients and steps match. OK.

Groups: Filipino, Chinese, Vietnamese and Indonesian are Group A; Swedish is Group D. All correct under the protocol definitions.

## 2. Counts, split, consensus and summary

Recounted from the leaf records:

| Leaf | Records | Numeric | Non-numeric | Groups |
|---|---|---|---|---|
| air_fryer | 7 | 7 | 0 | A, B |
| oven_roast | 7 | 6 | 1 | A, B, C, D |
| slow_cooker | 6 | 5 | 1 | A, B |
| smoker | 5 | 5 | 0 | B |
| steam | 5 | 4 | 1 | A |
| Total | 30 | 27 | 3 | A, B, C, D |

These match the cut's Research files table, Collection status, Temperature consensus rows, Summary, and the timeline data-delta table. Each leaf's consensus rests on its numeric records only; the three non-numeric comparators are listed separately and not counted in the ranges. The 26 record-level URLs (7 + 3 + 6 + 5 + 5) match the cut text.

## 3. Steam leaf shape and `methods:` entry

`meatloaf-steam.md` has frontmatter (`type: cut_method`, `method: steam`, `culinary_groups: [A]`, rest/carryover fields) and the sections `## Cut profile`, `## Styckesprofil`, `## Source recipes`, `## Temperature consensus` with `### Non-numeric comparators`, `## What makes this method special`, `## Summary`, `## Collection status and search log`, `## Tree position`. Same shape as the other meatloaf leaves. The cut's `methods:` list includes `steam`. OK.

## 4. 2027-01-02 negative searches and method gate

2027-01-02 search logs are present in `air_fryer`, `oven_roast`, `slow_cooker` and `smoker`, and the steam leaf logs its searches. Only `steam` was added to `methods:` and given a leaf. `sous_vide`, `pressure_cooker`, `grill` and `braise` are recorded as leads below the four-tradition gate and have no leaves. No leaf claims an ungated method. Steam has four distinct traditions (Filipino, Chinese, Vietnamese, Indonesian) and meets the gate.

## 5. Checks

Ran myself:

- `python3 scripts/check_swedish_profiles.py` → exit 0, `total 0 error(s), 5 warning(s)` (warnings in picanha, tjocka_revben, mahi_mahi, broccoli, zucchini).
- `/home/roos/.local/bin/pytest tests -q` → exit 0, `253 passed, 1460 subtests passed in 79.86s`.

## 6. Scope

Before this review file was written, `git status` showed only the six modified files (`meatloaf.md`, its four existing leaves, `docs/main-0.11.11.x.md`) and the new untracked `meatloaf-steam.md`. No stray files.

## Correction list

1. **`docs/main-0.11.11.x.md`, 2027-01-02 session line** — quotes: "Swedish profile check: 0 errors (1 pre-existing warning)". The actual check gives **5** pre-existing warnings. The session log contradicts the check that the report says was run. Fix the count to "(5 pre-existing warnings)". **Small mechanical fix.**
2. **`custom_components/kitchen_cooking_engine/www/recipes/beef/ground/meatloaf.md`, Collection status** — quotes: `Reviewer sign-off | not run for the 2027-01-02 pass — role subagents unavailable; Top agent self-check found 0 items`. After item 1 is fixed, a fresh Reviewer must sign off and the Top agent must update this row and the timeline `Reviewer rounds` count to the real review. **Small mechanical fix after sign-off.**

END OF REVIEW — 2 items — WITHHELD
