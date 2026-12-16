# Research Protocol V2 — Five-Cut Edit Test

**Date:** 2026-12-15

**Purpose:** Run the old system and the new evidence-first protocol on the same five cut files from the same starting state, compare the resulting cut and leaf files, and compare how the agents conducted the work.

**Test type:** Real edit test. The five cut files and their eight leaves were copied to `runs/protocol-test/old/` and `runs/protocol-test/new/`. The real cut files were not changed. The research came from ten read-only web subagents: five old-system agents and five new-system agents. The edits to the copies were applied by `runs/protocol-test/build_test.py` from those research results. The subagents themselves could not edit files.

---

## Test targets

The five targets are cut files, not their parent directories:

| Cut file | Parent directory (category) |
|---|---|
| `custom_components/kitchen_cooking_engine/www/recipes/beef/roasts/prime_rib.md` | `beef/roasts/` |
| `custom_components/kitchen_cooking_engine/www/recipes/game/buffalo/buffalo_steak.md` | `game/buffalo/` |
| `custom_components/kitchen_cooking_engine/www/recipes/game/bison/bison_roast.md` | `game/bison/` |
| `custom_components/kitchen_cooking_engine/www/recipes/game/venison/venison_leg.md` | `game/venison/` |
| `custom_components/kitchen_cooking_engine/www/recipes/poultry/turkey/whole_turkey.md` | `poultry/turkey/` |

Leaves:

- `prime_rib-oven_roast.md`
- `buffalo_steak-grill.md`, `buffalo_steak-pan_sear.md`
- `bison_roast-oven_roast.md`
- `venison_leg-braise.md`, `venison_leg-oven_roast.md`
- `whole_turkey-oven_roast.md`, `whole_turkey-smoker.md`

---

## Result summary

Counts are from `runs/protocol-test/compare.py`. “Groups” means the culinary groups named in the leaf. “Reviewer” and “Negative” are the cut-level notes written by the new-system pass.

| Cut | Old records | New records | Old groups | New groups | Old URLs | New URLs | Old reviewer | New reviewer | Old negative | New negative |
|---|---:|---:|---|---|---:|---:|---:|---:|---:|---:|
| `prime_rib` | 9 | 8 | A, B, C, D | B, C, D | 5 | 4 | 0 | 1 | 0 | 1 |
| `buffalo_steak` | 11 across 3 leaves | 11 across 2 leaves | B, C | B, C | 11 | 11 | 0 | 1 | 0 | 1 |
| `bison_roast` | 9 | 8 | A, B, C, D | A, B, C | 7 | 6 | 0 | 1 | 0 | 1 |
| `venison_leg` | 8 | 8 | B, C, D | B, C, D | 8 | 7 | 0 | 1 | 0 | 1 |
| `whole_turkey` | 8 | 8 | A, B, C | B, C | 5 | 5 | 0 | 1 | 0 | 1 |
| **Total** | **50** | **48** | — | — | **36** | **34** | **0** | **5** | **0** | **5** |

The new system produced fewer records and fewer URLs, but every cut got a reviewer note and a negative-search log. The old system produced more records and more URLs, but no reviewer note and no negative-search log.

---

## What the old system did

| Cut | Change in the old copy |
|---|---|
| `prime_rib` | Added 3 records: USDA FSIS (325 °F, 145 °F), Waterbury Democrat 1941 (300 °F, 140/160/170 °F), Ann Seranne 1966 (500 °F then oven off). Leaf 6 → 9 records. |
| `buffalo_steak` | Created `buffalo_steak-charcoal_grill.md` with 2 records (Mitho buff choila, Baldi Academy). Added 2 pan-sear records (Fading D Farm, Carnes Camponatura). |
| `bison_roast` | Added a method description and 3 records: Sherman (Group A), La Terre des Bisons (Group C), Kenji López-Alt (Group D). Set `cooking_methods_researched` to 4. |
| `venison_leg` | Added 2 braise records (Weidewild, Ciao Italia) and 2 oven-roast records (SwedishFood, Swaledale Ryle). Changed the Swaledale braise to Group C. Replaced the inferred German temperature with a stated 160 °C oven. |
| `whole_turkey` | Added 2 oven records (UK FSA, Saveurs) and 2 smoker records (USDA FSIS, AmazingRibs). Added tradition labels. Removed the duplicate cut-profile paragraph. |

**Old-system strengths:**

- It filled the missing groups that the cut files named. `prime_rib` now has A and D; `bison_roast` now has A, C and D; `whole_turkey` now has A.
- It created the missing `charcoal_grill` leaf for `buffalo_steak`.
- It brought both `venison_leg` leaves to four records and removed the “COLLECTION INCOMPLETE” warning.
- It fixed the duplicate paragraph in `whole_turkey`.
- It gave every new record a URL and a temperature where the source had one.

**Old-system failures found in the copies:**

1. **Wrong method count.** `bison_roast` has `cooking_methods_researched: 4`. The number 4 is the number of culinary groups, not the number of methods tested. The cut has one leaf, `oven_roast`.
2. **Wrong method boundary.** Two of the three new `bison_roast` records are braises (Sherman, Kenji), and one is a braise-style covered roast. They were added to the `oven_roast` leaf. The leaf now mixes dry roasting and braising.
3. **Weak charcoal leaf.** `buffalo_steak-charcoal_grill.md` has two records and no temperature at all. The old system created the leaf to fill a named gap, not because the evidence supported a temperature record.
4. **Stale summaries.** `prime_rib-oven_roast.md` still has the old “CONFORMS TO TOR” note that says six recipes. The consensus table still covers only the first six. `bison_roast-oven_roast.md` still has a six-source consensus table after the leaf grew to nine. `venison_leg` and `whole_turkey` cut files still show the old source counts.
5. **No reviewer gate.** No old copy has a reviewer note. The old agent marked the pass done when the group or count was filled.
6. **No negative-search log.** No old copy records what was searched and not found.
7. **Historical and regulatory sources used as recipe rows.** `prime_rib` added a 1941 newspaper recipe and a 1966 restaurant method to fill Group D. They are real sources, but they are not tested modern recipes. The old system did not record the difference.
8. **Compact records.** Some old records have ingredients and steps, but many are short source notes, not full recipes with quantities and numbered steps.

---

## What the new system did

| Cut | Change in the new copy |
|---|---|
| `prime_rib` | Added 2 records: BBC Food / James Martin (British fore rib) and BR Fernsehen / Claudia Fenzel (German Hochrippe). Added a negative-search note and a reviewer note. Group A is still missing because the group definition was not in the cut file. |
| `buffalo_steak` | Added 2 pan-sear records (Hairy Bikers, Büffelbill) and 2 grill records (Carnes Camponatura, Baldi Academy). Did not create a `charcoal_grill` leaf; recorded that no qualifying charcoal source was found. |
| `bison_roast` | Added a method description and 2 records: Sherman (Group A) and Northfork Bison (Group C). Set `cooking_methods_researched` to 1. Group D is still missing. |
| `venison_leg` | Added 2 braise records (Timo Böckle, Tina Nordström) and 2 oven-roast records (Alexander Herrmann, Damien De Jong). Changed the Swaledale braise to Group C with a reason. Replaced the inferred German temperature with a stated 56 °C core. |
| `whole_turkey` | Added 2 oven records (Bittman spatchcock, Edible Boston galantine) and 2 smoker records (Butterball, USDA FSIS). Added tradition labels. Removed the duplicate paragraph. |

**New-system strengths:**

- Every cut has a reviewer note and a negative-search log.
- The researcher did not guess the group definitions. When the group definition was missing, it recorded the gap instead of inventing a group.
- Method boundaries are cleaner: `bison_roast` added a method description and did not file braises under `oven_roast`; `buffalo_steak` did not create a charcoal leaf without a qualifying source.
- The `venison_leg` group doubt was settled with a reason: the publisher is British, but the author and book are Balkan.
- The `cooking_methods_researched` value is 1 after the method sweep, not the number of groups.
- The new records are explicitly labelled by tradition, cut name, method and temperature.

**New-system failures found in the copies:**

1. **Missing groups because the group definitions were absent.** `prime_rib` still lacks Group A; `bison_roast` still lacks Group D. The new system correctly refused to guess. The protocol must put the A–D definitions in front of the researcher.
2. **Stale summaries and consensus.** The new copies also left the old `Research files` counts, the old consensus tables and the old “CONFORMS TO TOR” note. Adding records is not enough; the summary and consensus must be updated.
3. **Reviewer note is not independent.** The reviewer note was written by the test harness, not by a second agent. In a real run, a separate reviewer must read the worksheet and the cut file and sign or reject.
4. **Compact records.** The new records have source, author, tradition, cut name, method, temperature, ingredients and steps, but they are still shorter than the leaf's existing full recipes. The protocol must separate a source row from a recipe record.
5. **Research note in the cut file.** The new copies put the negative-search summary in the cut file. The protocol says the worksheet is temporary and the timeline gets the short summary. In a real run, the cut file should get data, and the timeline should get the research note.
6. **The old improvement-potential narrative is still there.** The new system hides the number from the researcher, so the top agent must recalculate it after review. That step was not done in this test.

---

## How the agents conducted the work

| Behavior | Old system | New system |
|---|---|---|
| Used the improvement-potential number | Yes, to order and stop | No; the number was hidden |
| Wrote a worksheet | No | Yes, five worksheets |
| Repeated the protocol steps | No | Yes, all five |
| Defined the cut and its source-language names | Partly | Yes, all five |
| Listed methods before writing leaves | Partly | Yes, all five |
| Wrote a negative-search log | No | Yes, all five |
| Used a reviewer gate | No | Yes, all five asked for a reviewer |
| Claimed the work was done | Yes, after the group or count was filled | No; all five reported “in progress” |
| Guessed the missing group definitions | Yes, in two old runs | No |
| Searched local languages | Some, often skipped under time pressure | Yes, with language-specific negative logs |
| Speed | Faster | Slower |

The new agents were more careful. They were also slower and produced fewer records. The old agents produced more records, but some of those records were braises in an oven-roast leaf, a charcoal leaf with no temperatures, or a method count that counted groups.

---

## Quality scrutiny

The main quality difference is not the record count. It is whether the file tells the truth about its own evidence.

**Old system:** It filled the gaps and made the files look more complete. But the files are internally inconsistent in several places: the method count is wrong, the method boundary is blurred, the consensus tables are stale, and a new leaf has no temperature evidence. A reader who trusts the summary would overestimate the file.

**New system:** It is more honest about gaps. It records negative searches, refuses to guess group definitions, and keeps braises out of the oven-roast leaf. But it still leaves stale summaries, and it leaves group gaps that the old system filled. A reader would see the gaps, but the file is not yet complete.

**Shared problem:** Both arms added source records without rewriting the leaf's consensus table and the cut file's summary. Both arms used compact records, not full recipes. Both arms left the old improvement-potential narrative in place. These are not differences between the systems; they are missing steps in the workflow.

---

## Improvements for the next iteration

1. **Put the culinary group definitions in the protocol.** The researcher must not guess A–D. The cut file or the protocol should name what each group means before the researcher starts. This is the largest cause of the new system's missing groups.
2. **Add a summary and consensus update step.** After adding records, update:
   - the cut file's `Research files` list,
   - the leaf's `Temperature consensus` table,
   - the `COLLECTION INCOMPLETE` warning (remove it when the leaf reaches four sources),
   - the `cooking_methods_researched` value,
   - the cut file's improvement-potential narrative.
3. **Add a reviewer checklist.** The reviewer must check:
   - every URL and author,
   - every temperature against the source,
   - the cut name and method match,
   - the group tag,
   - no braise in an `oven_roast` leaf,
   - full ingredients and numbered steps,
   - the summary and consensus updates,
   - the negative-search log.
4. **Separate a source row from a recipe record.** A source row proves evidence exists. A leaf recipe needs full ingredients with quantities and numbered steps. Do not promote a source row to a recipe record when it lacks those fields.
5. **Add a method-boundary check.** `oven_roast` gets oven roasts. Braises go to `braise`. Sous-vide goes to `sous_vide`. A record that uses a different method must go to another leaf or be recorded as a gap.
6. **Define `cooking_methods_researched`.** It is 1 when the method sweep is done, not the number of groups. The old `bison_roast` value 4 is wrong.
7. **Add a source-strength field.** Mark each source as regulator, test kitchen, named chef, producer, historical or blog. Use regulatory sources for the safety floor, not as recipe rows. Use historical sources only when the cut file explicitly wants them.
8. **Make the reviewer independent.** A second agent must read the worksheet and the cut file and sign or reject. The researcher must not sign its own work. The test harness is not a reviewer.
9. **Give the researcher file access.** The protocol already says this. The test used summary prompts because the subagents were read-only. A real run must let the researcher read the cut file and leaves, or stop and report “blocked”.
10. **Keep the worksheet out of the repo.** Put it in `/tmp`, delete it before the top agent is done, and put only a short summary in the timeline. Do not put the negative-search log in the cut file unless the cut file explicitly has a place for it.
11. **Recalculate the improvement potential after review.** The top agent keeps the old value, removes it from the researcher's working copy, and recalculates after the reviewer signs. The researcher must not see the number.
12. **Add a data-delta table to each run.** Record before/after records, groups, URLs, temperatures, reviewer notes and negative searches. This makes the result visible without reading the whole diff.

---

## Limits of this test

- The edits were applied by a script from the subagents' research, not by the subagents themselves. The subagents were read-only.
- The reviewer note was written by the test harness, not by an independent reviewer.
- The new records are compact source records, not full production recipes for every source.
- The improvement potential was not recalculated for either arm.
- The real cut files were not changed. The copies are untracked under `runs/protocol-test/`.
- `python3 scripts/check_swedish_profiles.py` checks the real tree, not the copies. The real tree is unchanged.

---

## How to inspect the result

- Old copies: `runs/protocol-test/old/`
- New copies: `runs/protocol-test/new/`
- Build script: `runs/protocol-test/build_test.py`
- Compare script: `runs/protocol-test/compare.py`

Run:

```bash
python3 runs/protocol-test/build_test.py
python3 runs/protocol-test/compare.py
```

The test shows that the new protocol changes behavior in the right direction: no number chasing, no guessed groups, a reviewer gate and a negative-search log. It also shows what is still missing: group definitions, summary updates, an independent reviewer and full recipe records. The next iteration should fix those before the protocol is used on the real cut files.
