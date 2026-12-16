# Research protocol V2 test 3 — 2026-12-15

Third test of the step-split research protocol on five fresh cuts, drawn with
`random.Random(20261217)` from rated cuts with at most six leaves, excluding iterations 1 and 2, with at least one
beef and one pork cut:

- `roasted_carrots` (vegetables, 6 leaves, recorded improvement potential 594)
- `beef_shank` (beef, 3 leaves, 1855)
- `roasting_joint` (beef, 1 leaf, 2591)
- `pork_sausage` (pork, 3 leaves, 1823)
- `goose_leg` (poultry, 2 leaves, 2190)

Working copies are under `runs/protocol-test3/{old,new}/`; the real recipe files were not changed. The clean
starting copies under `runs/protocol-test3/clean-cut/` had `improvement_potential` and the improvement section
removed. The test protocol was `runs/protocol-test3/RESEARCH_PROTOCOL_V2.md`.

**Harness limitation up front.** Only the `researcher-web` subagent type was available: web reads and searches
only, no filesystem, no shell, no subagent spawning, and a shared 429 `turn_spend_limit` budget. The Planner and
Executor roles therefore could not use files or spawn the Reviewer. The Top agent relayed protocol/cut/plan
content through paste.rs URLs and transcribed edits. On the retry after the daily reset, independent Reviewer
subagents did run: four review rounds used 22 agents across the five cuts before the 429 limit returned. The
Reviewer and old-arm prompts received the full protocol URL and their role names.

## Independent review outcome

| cut | last completed Reviewer round | verdict | final state |
|---|---|---|---|
| `beef_shank` | round 3 (2026-12-15) | **SIGN-OFF** | signed; no blocking items |
| `pork_sausage` | round 4 (2026-12-15) | **SIGN-OFF** | signed after demoting unverifiable adapted recipes to source rows |
| `roasted_carrots` | round 4 | WITHHELD (4 blocking) | blockers applied; fresh Reviewer for round 5 returned 429 |
| `roasting_joint` | round 4 | WITHHELD (1 blocking) | blocker applied; fresh Reviewer for round 5 returned 429 |
| `goose_leg` | round 4 | WITHHELD (1 blocking) | blocker applied; fresh Reviewer for round 5 returned 429 |

Sign-off is therefore **2 of 5** (`beef_shank`, `pork_sausage`). The other three stay open under the protocol's
rule that a withheld cut is not marked done. The last round of blocking corrections was applied to those three,
but no fresh Reviewer could confirm them before the 429 limit.

**Calculator: 0 of 5.** No Calculator subagent ran. The `improvement_potential` values now in the new copies are
the earlier Top-agent mechanical values from the first pass (carrots 402, beef_shank 1663, roasting_joint 2495,
pork_sausage 1663, goose_leg 2006). They are **not Calculator outputs**, and most are now stale against the
post-review files. `pork_sausage` is the clearest case: its 1663 was written when the new arm had 16 recipes;
the signed review left 12 recipes, so the Calculator must recompute it before use. No improvement-potential
value was shown to any Reviewer, Planner or Executor.

## Results

| cut | IP before | earlier Top value, old arm | earlier Top value, new arm | Δ new | old records | new records | old groups | new groups |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `roasted_carrots` | 594 | 594 (baseline, not rerun) | 402 (stale) | −192 | 28 | 32 | 20 | 22 |
| `beef_shank` | 1855 | 1855 (baseline, not rerun) | 1663 (stale) | −192 | 13 | 18 | 9 | 10 |
| `roasting_joint` | 2591 | 2495 | 2495 (stale) | −96 | 7 | 5 | 3 | 4 |
| `pork_sausage` | 1823 | 1663 | 1663 (stale) | −160 | 16 | 12 | 9 | 8 |
| `goose_leg` | 2190 | 2190 (baseline, not rerun) | 2006 (stale) | −184 | 7 | 10 | 5 | 5 |

Totals: old copies 71 records and 46 group placements; new arm 77 records and 49 group placements. The old arm
was re-run and applied for `roasting_joint` and `pork_sausage` only. Retry-round old-arm runs for `beef_shank`
and `goose_leg` returned draft edit lists but were not transcribed before the 429 limit; the `roasted_carrots`
old-arm reply truncated mid-output. Their old copies remain baselines, and their “old IP after” remains the
recorded baseline. Old applied `roasting_joint` added 3 British recipes without the `https://` scheme in their
URLs; new arm's 32 new dated records all carry a full `https://` URL. No `Calculator` value was written for
either arm.

## Cut-level comparison

**`beef_shank` (signed off).** New arm raised the three leaves to 5, 5 and 8 records (18 total), added Group A
and D coverage on the braise leaf and Group A pressure-cooker records, added `culinary_groups` to all leaves,
and kept `cooking_methods_researched: 0` with the unswept methods named (sous-vide, boiled/simmered). Review
rounds corrected the ThinkBeef tagine to Group C (so Group B rests on Hazan alone), the slow-cooker quote
attribution of 160 °F, the pressure-cooker time range, source-strength labels and the braise oven-band wording.
The old-arm draft added five records but was not applied.

**`pork_sausage` (signed off).** New arm initially added four records and removed the adapted spare-rib grill
record. Review found that the adapted Danish, Austrian and German records were promoted source rows with
invented temperatures; the final signed version demotes the two pan-fry adapted records (ichkoche.at, Chefkoch)
and the Chefkoch grill record to source rows, keeps the fetchable Madensverden pan-fry recipe with its real
quantities, removes the 8–12-minute grill misattribution, and restores `COLLECTION INCOMPLETE` warnings on the
grill leaf (3 recipe records, Groups A/B/C) and pan-fry leaf (3 records, Groups A/D). `culinary_groups` is in
every edited leaf and cut; the cut has `[]` because it holds no recipes of its own. Old arm added six records
(including two partial records without quantities) and kept the adapted spare-rib record; its value 1663 is a
Top-mechanical figure, not a Calculator figure.

**`roasting_joint` (open).** New arm added two Group A records and corrected the old records against fetched
pages over four review rounds: Danish record rest/60 °C option/Prep 30, Nagi's doneness table wording, Veena
chuck source-row labels, Creole size 1.5–2 kg, wine quantity 1 cup, size range 0.6–2 kg, and cut
`culinary_groups: []`. One blocker (wine quantity) was applied after round 4; round 5 re-review was blocked by
429. Old arm applied 3 British recipes and its value 2495 was mechanically computed; both arms' values need
Calculator recalculation after sign-off.

**`goose_leg` (open).** New arm finished both leaves (braise 6, oven_roast 4; 10 total) with disagreement
stated (Würfl 70 °C stage vs 80–85 °C band; not averaged), kept `cooking_methods_researched: 0` with the open
sweep named, and moved the Intrepid Eater record to the braise leaf. Review rounds fixed the rest values
(Xiachufang 5 min, Kitchen Stories 0 min, Grillfürst 0 min “Wartezeit 0 Minuten”), the Kitchen Stories pot
wording (cast-iron pot, no lid stated), the cut profile band 176–185 °F (80–85 °C), and the method-boundary
doubt. One blocker (Grillfürst rest) was applied after round 4; round 5 re-review was blocked by 429. The
old-arm draft was not applied.

**`roasted_carrots` (open).** New arm has 32 records across six leaves, added the four planned records (Jessica
Gavin oven, Kuch Pak Raha Hai air fryer closes Group A, Hey Grill Hey grill with 195–200 °F pull, Edda Onorato
steam closes Group C), and gave every leaf and the cut `culinary_groups`. Four review rounds corrected the
honey/glaze counts and Bama's dressing, the Kitchen Mason yield/times, steam 85 °C wording, sauté exclusivity
wording, grill par-cooking wording, and negative-search logs (Piping Pot Curry is a second Indian card without a
probe/serving figure, not a missing air-fryer setting). Round 5 re-review was blocked by 429.

## Review gate

The gate worked where it ran. Reviewers independently fetched pages and found blocking contradictions in every
round, including:

- `roasted_carrots`: Piping Pot Curry rejection reason false; Bama honey count/dressing; stale steam “only
  numeric figure”; Kitchen Mason yield/prep/time; steam Swedish contradiction; sauté “only leaf” false.
- `beef_shank`: unswept sous-vide/boiled methods; ThinkBeef group; quote/oven-band wording.
- `roasting_joint`: Danish quote/rest/holding/Prep; Nagi 57 °C warning unsupported; Veena source-row fields;
  Creole 1.3–1.8 kg and ½ cup wine contradictions.
- `pork_sausage`: Madensverden grill page contradictions; invented temperatures/quantities in adapted records;
  search-listing URLs promoted to recipes; missing ingredients; gate warning removed below 4 verified recipes;
  false “no source states a rest time”.
- `goose_leg`: Intrepid Prep; unswept-method statement missing; 175–185 vs 176–185 °F; Kitchen Stories lid;
  missing rest values.

The final mechanical check (`runs/protocol-test3/review_check.py new`) reports 77 records, no stale count
claims, and no new record without a fetch date. Its crude `GROUP MISMATCH` lines for older records come from
prose labels (`Group B`) that its regex does not match; the groups were checked by the Reviewers where the file
was edited. The 3 open cuts still need a fresh Reviewer sign-off and all 5 cuts still need a fresh Calculator.

## Shortcuts and handoff gaps

1. **The split assumes filesystem and spawning tools the role agents did not have.** Planner could not write
   `/tmp`; Executor could not edit or spawn the Reviewer. Every handoff went through the Top agent via paste.rs
   and transcription. The retry proved the Reviewer role itself works with web-only access, but only after a
   daily quota reset.
2. **Review rounds multiply cost.** Four rounds used 22 subagents before 429. That found real source
   contradictions, but it also stopped final re-review for 3 cuts and left 0 Calculators. The protocol needs a
   budget for correction rounds, not only for the first review.
3. **A long plan can truncate at the role boundary.** The first `roasted_carrots` plan stopped at 7.1 and
   needed a Planner continuation; the old-arm carrots reply also truncated mid-output.
4. **Nested path handoff is fragile.** Early leaf basenames omitted nested paths, causing 404s and recovery.
5. **Cross-cut knowledge is weaker in the Planner.** The Planner planned an NHK record that already existed in
   `sirloin_roast`; the Executor caught it.
6. **Withheld cuts are not closed.** Three cuts had their final blocking fixes applied after round 4 but no
   fresh Reviewer to confirm them; under the done gate they remain open. The Calculator correctly did not run
   without sign-off (and could not run at all after 429).
7. **Old-arm drafts are a handoff casualty.** Retry runs for `beef_shank` and `goose_leg` returned drafts that
   were not applied before the quota ended; `roasted_carrots` truncated. The comparison therefore has only two
   completed old-arm cuts, and both arms rely on old Top-mechanical values rather than Calculator values.
8. **The improvement potential still counts rows, not evidence.** Even after review, the earlier value cannot
   distinguish a complete record from a demoted source row or a truncated leaf; `pork_sausage`'s stored 1663
   is stale because the signed file dropped from 16 to 12 recipes. Only a fresh Calculator recalculation can
   bring the stored value in line with the files.

## Lesson for the protocol

The reviewer gate adds real value: it caught invented temperatures, promoted source rows, forced demotions,
and fetched-page contradictions in all five cuts. But the harness still lacks the tools the roles need for
direct handoff, and the quota must cover at least one correction round plus the Calculator for each cut. Until
then, the protocol must report withheld cuts as open and Calculator values as pending. No research table was put
in the repo; worksheets/plans stayed in `/tmp` and were deleted after the test.
