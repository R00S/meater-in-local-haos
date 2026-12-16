# Research protocol test 4 — old two-days-old protocol vs potential-free step-split protocol

Date: 2026-12-16. Scope: two fresh cuts chosen by the new oldest-last-updated rule — `short_ribs`
(beef, last updated 2026-12-06) and `monkfish` (fish, last updated 2026-12-08). The real cut files
in the recipes tree were not changed by this test. Test copies are under `runs/protocol-test4/`:
`clean-cut/` (shared potential-free baseline), `old/` (old protocol snapshot from git HEAD
`9fffb5c`, 2026-12-15) and `new/` (updated potential-free step-split protocol).

## What changed before the test

- `IMPROVEMENT_POTENTIAL_SYSTEM.md` was deleted, `improvement_potential:` was removed from all 193
  cut files, and numeric `## Improvement potential` sections became `## Open gaps` with the useful
  notes kept.
- Cut selection now uses the oldest git commit date of the cut file and its leaves
  (`scripts/oldest_cuts.py`); `quality_assessed` is no longer used for selection.
- `RESEARCH_PROTOCOL_V2.md` is now Top → Planner → Executor → Reviewer → Top recount. The Calculator
  role and the potential number are gone. Review criteria, mechanical recount and handoff rules stay.
- Old protocol documents were copied from git HEAD to `runs/protocol-test4/prompts/old_system/`.

## Result by cut

| Item | Old arm | New arm |
|---|---|---|
| `short_ribs` source records | 32 (unchanged) | 33 (+1 net) |
| `short_ribs` changed content | none reached the files | `oven_broil`: removed Naver oven-bake card; added Korean Bapsang (LA Galbi, Group A) and Princess Tafadzwa (broiled short ribs, Group C); rewrote consensus, summary, warning and cut row; added `culinary_groups` to cut and leaves; status/open-gap corrections |
| `monkfish` source records | 21 (unchanged) | 21 (all 2026-12-16 additions removed after review) |
| `monkfish` changed content | none reached the files | `culinary_groups` frontmatter on cut and five leaves; cut ledger corrected from stale `18 sources / 7 numeric` to `21 records / 9 numeric`; Swedish name-index row corrected from B to D; gap notes rewritten without priority numbers or yield values; `cooking_methods_researched: 0`; no `deep_fry` leaf |
| Review gate | not reached; no Reviewer ran | two independent Reviewers ran; both withheld sign-off. First round rejected 6 unverified monkfish records (wrong ATK recipe and 60 °C figure, NOAA page cited as a recipe, non-existent Chef Sato / Cuisine Kingdom / Bon Vieur / Food52 Joudie Kalla / Kinara pages, unsupported 50 °C and 65–70 °C figures) and short-rib prose/count errors. Second round confirmed all 2026-12-16 monkfish records removed and short-rib fixes mostly applied, then withheld on two leftover oven_broil sentences and reported a YAML indentation defect in `monkfish.md` that is not present in the file (verified with `yaml.safe_load`; the paste view lost indentation). The two leftover sentences were then fixed. A third fresh sign-off was not run. |

## Review gate and recalculation

**Old protocol.** The old workflow places planning, Executor work and potential calculation in one
chain. In this test both old-arm plans were returned partly truncated; several records were only
described in continuation text and never arrived as complete, transcribable records. Because there
was no independent Reviewer gate in the old step sequence and no mechanical recount step, the old
arm reached the end with zero applied source-record edits. It also retained stale counts/statuses in
the baseline files. The potential system was not run, so no old potential was calculated or used.
This is a handoff loss in the old protocol path, not evidence that the old research method cannot
work when an editor receives a complete plan.

**New protocol.** The Planner produced structured plans, but several monkfish source URLs and
figures were fabricated or unverifiable, and the short-rib plan contained internal group/number
inconsistencies. The Reviewer gate caught these by opening the cited URLs. After rejection, the
Executor removed the unverified monkfish additions and restored the verified 2026-12-08 baseline
leaf records; preserved only the verified short-rib additions; fixed cut/leaf mismatches; and ran a
Top mechanical recount. The recount found the old baseline cut's own ledger stale: `monkfish` was
labelled 18 sources / 7 numeric but actually has 21 records / 9 numeric. No Calculator or potential
recalculation exists in the new protocol; the replacement is a mechanical record/URL/group/status
count.

**Remaining uncertainty.** The final short-rib prose fix and the valid-YAML check were done after
the last Reviewer round, so no final Reviewer sign-off is recorded for `short_ribs`. `monkfish` has
sign-off withheld only by the paste-format YAML report; the actual file parses. Treat both test
copies as protocol-test artefacts, not promoted cut files.

## Did the split cause shortcuts or handoff gaps?

- **Shortcuts.** No bypass of the Reviewer in the new path: the Reviewer blocked fabricated sources
  before they could stay in the files. The old path had no equivalent checkpoint and lost edits
  silently. The new path still depends on the Top/Executor actually removing records a Reviewer
  rejects; that happened here.
- **Handoff losses.** Both protocols used web-only `researcher-web` agents that cannot edit files or
  write `/tmp`; the Top agent had to transcribe all plans. Old-arm continuation replies referred to
  records that were not delivered in full, so they could not be applied. New-arm Planner output
  also had a mislabelled Group A/B record and a stale count (`28/12` claimed vs 29 records before
  cleanup), both caught during transcription/review. Paste services rate-limited (paste.rs 503s)
  and a dpaste view dropped indentation, causing one false YAML blocker.
- **Role clarity.** The new Planner/Executor/Reviewer split made the failure points visible:
  Planner fabrication, Executor transcription, Reviewer verification, Top recount. The old single
  chain hid the same failures in truncated output.

## Cut-file quality comparison

- **Old copies:** identical to the shared baseline except potential-free test baseline; stale status
  text and counts remain; no new verified source records.
- **New `short_ribs`:** better than baseline in `oven_broil`: the non-recipe Naver card was removed,
  two verified records were added (four traditions, Groups A/B/C), consensus/summary/warning and cut
  row match the four records, `culinary_groups` is explicit on the cut and all leaves. It is still
  partial (Group D absent for `oven_broil`; Group A missing for `smoker`; no numeric targets in
  `oven_broil`). The old baseline `smoker` group tally and `braise` `well_done`/`pulled` mismatch
  were corrected in the test copy.
- **New `monkfish`:** baseline records are preserved unchanged; metadata is better (accurate 21/9
  ledger, explicit groups, Swedish name-index fix, no ranked/numeric gap scoring), but no new
  evidence remains after review. All 2026-12-16 proposed records were rejected as unverified, so
  `pan_sear`, `grill`, `braise`, `sous_vide` and `oven_roast` remain at their 2026-12-08 state.
- **Comparison verdict:** the new protocol produced a smaller but trustworthy change set; the old
  protocol produced no applied change set in this run. Quality improved where verified records
  survived (short_ribs `oven_broil` and metadata) and did not regress with invented monkfish data
  because the Reviewer blocked it.

## Checks run

- Potential-free grep across all `runs/protocol-test4/{old,new}` files: no `improvement_potential`
  field or `## Improvement potential` section.
- Record counts: old short_ribs 32 / monkfish 21; new short_ribs 33 / monkfish 21.
- YAML frontmatter parse: all new-arm cut/leaf frontmatter parses with `yaml.safe_load`.
- Reviewer URLs: new-arm 2026-12-16 short-rib records (Korean Bapsang, Princess Tafadzwa) verified
  live by Reviewer; all monkfish 2026-12-16 additions rejected and removed.

## Files

- Test copies: `runs/protocol-test4/old/`, `runs/protocol-test4/new/`, `runs/protocol-test4/clean-cut/`.
- Prompt snapshots and URLs: `runs/protocol-test4/prompts/`, `runs/protocol-test4/*urls.json`.
- Real tree: only the potential-system removal and protocol/selector updates were made before this
  test; no research records were added to the recipe tree by this test.
