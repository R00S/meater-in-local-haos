# Research protocol test 2 — five cuts, old system vs new system

Date: 2026-12-15. Branch `freebuff/22f5f8cd174ece44c9d712fd`.
Iteration 1 is in `docs/research-protocol-test-2026-12-15.md`; this is iteration 2 on five different cuts.

## What was run

Five cuts, drawn with `random.Random(20261216)` from the cut files, excluding the five used in iteration 1 and
excluding cuts with more than six leaves. One beef and one pork are in the set, as asked.

| Cut | File | IP before | Leaves | Leaf records |
|---|---|---|---|---|
| Skirt steak | `beef/steaks/skirt_steak.md` | 1471 | 4 | 21 |
| Pork cheek | `pork/offal/pork_cheek.md` | 2047 | 4 | 16 |
| Sole | `fish/white_fish/sole.md` | 1814 | 4 | 18 |
| Ground turkey | `poultry/turkey/ground_turkey.md` | 1214 | 5 | 25 |
| Goose thigh | `poultry/goose/goose_thigh.md` | 2070 | 2 | 8 |

Both arms started from the same state: byte-identical copies of the five cut files and their nineteen leaves,
under `runs/protocol-test2/old/` and `runs/protocol-test2/new/`. The real cut files were not touched
(`git status` on the five paths is empty).

- **Old arm.** Five researchers, each given the raw GitHub cut and leaf files, the improvement potential and the
  improvement priorities. No protocol text, no reviewer.
- **New arm.** Five researchers, each given the full protocol text, a sanitised copy of the cut file with the
  improvement potential and the priorities removed, and the raw leaf URLs. Then five independent reviewers, each
  given the old improvement potential, the source count and the checklist, and asked to check every source URL.
- **Recalculation.** After the review gate, the improvement potential was recalculated for all ten cut copies with
  one convention (below), and written into the cut files of both arms.

The first new-arm round was discarded before this: its prompts leaked the improvement potential through the cut
file's `## Improvement potential` section. The rerun (`new2`) used the sanitised copies in
`runs/protocol-test2/clean-cut/`.

## The review gate

| Cut | Verdict | What the reviewer found |
|---|---|---|
| Skirt steak | **sign** | Record accepted with four corrections: yield (5人前), the pre-skimmed note, the tare, and the cut-name note marked inferential. Also: `Spanish fraldinha` → Brazilian in the cut file, and the Mallmann fraldinha record flagged as a charcoal cook sitting in the gas-grill leaf. |
| Pork cheek | **reject, sign-off withheld** | Both records accepted individually, but the leaf could not be signed off: the draft labelled the twelve existing book rows "unverified" (which contradicts the TOR), it wrote one consensus sentence over two silent web records and four book rows that attribute 91–94 °C, and Group C was not searched in-language. Mechanical fixes: Dunlop credit, restored thyme/rosemary/spice names, the vegetable-base subrecipe linked, the Group D basis stated, probe and header lines added. |
| Sole | **reject, sign-off withheld** | Both records accepted. Blocking: the `pan_fry` leaf's four records carried a "Pull at 60 °C", a probe-insertion step and a 62 °C served figure that **none of the four pages states** — only the BBC page could be re-fetched, and it gives times and a colour cue. The consensus table and the "CONFORMS TO TOR" banner rested on that figure. Also: stale `pan_sear` statements, and a negative-search log that contradicted the accepted Arabic and Swedish records. |
| Ground turkey | **sign** | Both records accepted. Mandated notes: the Pınar page names no oil and no quantity, it has no author and no product, the two Turkish cards are near-duplicates and count as one piece of evidence, the grill–pan boundary, the Group A negative scoped to `pan_fry` only, and the actual queries logged. |
| Goose thigh | **accept_with_corrections, sign** | The Food & Wine record's source strength was wrong (named editor, not test kitchen); the Hank Shaw oven figures were transposed (177 °C and 204 °C, not the other way round); leaf and cut contradictions updated; negative log needs the actual queries. |

Three of five cuts needed corrections before sign-off, and two of those were withheld outright. The old arm had no
reviewer, and its five agents all reported the work done.

## Resulting files

| Cut | Arm | IP before | IP after | Δ | Leaf records | Numeric records | Groups | Stale claims |
|---|---|---|---|---|---|---|---|---|
| Skirt steak | old | 1471 | 1343 | −128 | 23 | 20 | A, C | 1 |
| Skirt steak | new | 1471 | 1407 | −64 | 22 | 20 | A | 0 |
| Pork cheek | old | 2047 | 1919 | −128 | 18 | 14 | A, B, D | 0 |
| Pork cheek | new | 2047 | 1887 | −160 | 18 | 14 | A, B, D | 0 |
| Sole | old | 1814 | 1686 | −128 | 20 | 12 | B, C, D | 1 |
| Sole | new | 1814 | 1686 | −128 | 20 | 8 | B, C, D | 0 |
| Ground turkey | old | 1214 | 1118 | −96 | 27 | 6 | C | 2 |
| Ground turkey | new | 1214 | 1118 | −96 | 27 | 6 | C | 2 |
| Goose thigh | old | 2070 | 2006 | −64 | 10 | 8 | A, B, D | 1 |
| Goose thigh | new | 2070 | 1974 | −96 | 10 | 8 | A, B, D | 0 |

"Numeric records" counts records that carry a temperature figure and do not declare themselves silent. "Stale
claims" counts sentences that still say "all four sources" or "all five records" when the leaf now holds a
different number — the check is in `runs/protocol-test2/compare.py`.

**Both arms reduced the improvement potential by exactly 544.** The measurement cannot tell them apart. What it
also cannot see is the thing the review gate caught: the new arm's `sole` leaf lost four numeric records (12 → 8)
and its `pan_fry` leaf went from four numeric records to zero, and the improvement potential did not move, because
the leaf still carries a temperature section. A leaf whose entire numeric basis was invented scores the same as one
whose numbers are real.

## Recalculation convention

The recorded baselines were reproduced before any edit: skirt 1471, pork cheek 2047, sole 1814 and goose 2070 all
reconcile with the row breakdowns in their own cut files. Ground turkey's 1214 does **not** reconcile — its cut file
states no breakdown, and no combination of the rows at the stated rates produces 2136 of reduction — so its before
value is the recorded number and its after value is that number minus the rows the edits added.

Rows priced, flat per instance, as the recorded baselines price them: cut file 128; finished leaf 96; leaf record 32;
leaf culinary group 32 per group per leaf; leaf certificate rows 32 each (description, temperatures, behaviour);
cut recipes 64 each plus 32 per group; cut preferred temperatures 64; safe temperature 32; cut behaviour 96.

Two things about that convention are worth writing down, because they are defects in the measurement rather than in
the files:

1. **The tiering in `IMPROVEMENT_POTENTIAL_SYSTEM.md` is not applied by the recorded baselines.** The system says
   each reduction type is tiered inside one leaf: full rate up to the threshold, half to twice the threshold,
   quarter above. Skirt steak's 21 leaf records are priced at 21 × 32 = 672 in its own breakdown; tiered at the
   meat threshold of 8 they would be 8 × 32 + 8 × 16 + 5 × 8 = 424. Every recorded baseline in this test is flat.
   The recalculation above is flat too, so that before and after stay comparable — which means the numbers are
   consistent with each other and not with the system document.
2. **The certificate rows are counted at different granularity in different files.** Skirt steak's breakdown
   credits 288 (nine rows across four leaves) where the leaves carry twelve; sole's credits 96 where the leaves
   carry four temperature sections. The system document already warns that an older improvement potential can
   overstate the room left by up to 96 per leaf for this reason. It is not a rounding difference; it is up to 96
   per leaf.

## How the agents conducted the work

| | Old arm | New arm |
|---|---|---|
| Saw the improvement potential | yes, and the priorities | no |
| Saw the protocol | no | yes, in full |
| Records proposed | 10 | 9 |
| Records with a source URL | 10 | 9 |
| Records that state a temperature the source does not | 0 | 0 |
| Records whose citation is incomplete | 0 | 1 (Fatafeat: path without slug) |
| Records with a group label | 10 | 9 |
| Companion edits proposed | 0 | 5 cuts' worth |
| Self-reported status | "done" ×5 | "in progress" ×1, "done" ×4 |
| Reviewer | none | 5, three with corrections, two withheld |
| Stale claims left in the leaves | 5 | 2 (both pre-existing, in leaves neither arm touched) |

The old arm's records are not worse than the new arm's. Its conduct is: it added records and stopped. It did not
reconcile the leaf's own consensus table, its group spread, its summary or its search log with what it had just
added, and it reported the work done. Five leaves in the old arm now contradict themselves — the charcoal leaf says
"all five records serve at 54–56 °C" over seven records, the sole `pan_fry` leaf says "All four sources" over six,
the goose `braise` leaf says "All four sources are German" over six including two Chinese-American ones.

The new arm's researchers did propose companion edits, and the review gate still caught three things they had
missed: a wrong source strength, transposed oven figures, and — in the sole leaf — a whole inherited consensus that
no source supports. That last one was not introduced by this pass; it was in the file, and the reviewer found it
because the protocol told the reviewer to check every URL.

## Quality findings

1. **The review gate is the part that works.** It caught twelve fabricated temperature lines, a false CONFORMS
   banner, a wrong source strength, transposed temperatures and a TOR contradiction. No other step in either system
   would have found any of them.
2. **The improvement potential does not measure truth.** Both arms scored −544. The sole leaf lost its entire
   numeric basis and its number did not move. A file can be made worse and score better, and the system document's
   own warning ("it measures missing evidence, not quality") is not enough to stop a reader treating the delta as
   progress.
3. **The old system's failure mode is silence, not error.** Its records were fine. What it did not do was go back
   and fix the sentences its records had just falsified. Five stale claims, zero of them flagged.
4. **The new system's failure mode is over-correction under review.** Two of five cuts had sign-off withheld, and
   both times the blocking reason was a correction package rather than a bad record. That is the gate working, but
   it also means a researcher cannot close a cut alone, and the protocol does not yet say who applies a withheld
   correction package.
5. **Group labels are not machine-checkable.** `compare.py` cannot read a leaf's group spread reliably: the leaves
   state groups in prose ("Groups B and C are present; A and D are missing"), and a naive scan picks up the missing
   ones as if they were present. Every group count in this test was read by hand.
6. **Citations are the weakest link in the new arm.** One of nine records has an incomplete URL, and the reviewer
   could not re-fetch four of the sole leaf's five pages. A record whose URL cannot be re-fetched is not verifiable
   by the next agent, whatever the reviewer concluded.
7. **The two Turkish ground-turkey cards are one piece of evidence.** The reviewer said so; the measurement counted
   two records and 64 of reduction. Record count is not evidence count.

## What to change before iteration 3

1. **Make the review gate mandatory and blocking in the protocol text**, with a named owner for a withheld
   correction package. Today the protocol says a reviewer signs off; it does not say what happens when it does not.
2. **Price a leaf's numeric basis, not just its temperature section.** A leaf with a `## Temperature consensus`
   table whose records all say "not stated" should not take the 32. That single change would have moved the sole
   leaf's number when its fabricated consensus was withdrawn.
3. **Apply the tiering the system document describes, or change the document.** The recorded baselines are flat and
   the document is tiered; one of them is wrong, and every before/after comparison inherits the error.
4. **Count evidence, not records.** Two near-duplicate cards from the same tradition should price as one. The
   reviewer already reasons this way; the measurement does not.
5. **Require a machine-readable group line per leaf** — for example `groups: A,C` in the frontmatter — so the group
   row can be counted instead of read.
6. **Require a full URL, and a fetch date, per record**, and make an incomplete URL a blocking defect rather than a
   note. One of nine records failed this in the new arm.
7. **Give the researcher the leaf's own claims to reconcile.** The old arm's five stale claims all come from the
   same cause: nobody told the agent that adding a record falsifies the leaf's summary. A checklist line — "update
   the consensus table, the group spread, the summary and the search log" — would have caught all five.
8. **Keep the reviewer independent of the researcher's worksheet.** It worked here; the reviewer saw the old
   improvement potential and the source count and nothing else of the researcher's reasoning.

## Files

- `runs/protocol-test2/old/`, `runs/protocol-test2/new/` — the ten resulting cut files and nineteen leaves.
- `runs/protocol-test2/clean-cut/` — the sanitised cut copies the new arm saw.
- `runs/protocol-test2/meta.json` — the selected cuts and leaves.
- `runs/protocol-test2/compare.py` — the comparison and the stale-claim check.
- `runs/protocol-test2/count_rows.py` — the row counter used to check the baselines.
- `runs/protocol-test2/RESEARCH_PROTOCOL_V2.md` — the protocol text the new arm was given.

The test copies are scaffolding, not collection: they live under `runs/`, which is untracked, and no research table
was added to the recipes tree or to the timeline.
