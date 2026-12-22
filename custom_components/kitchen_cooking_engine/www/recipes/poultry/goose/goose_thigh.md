<!-- KCE:CUT
type: cut
slug: goose_thigh
name: Goose Thigh
name_sv: Gåslår
name_da: Gåseoverlår
category: poultry
meat: goose
cut_type: Goose
culinary_groups: [B, C, D]
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: dark_meat_optimal
methods:
- braise
- oven_bake
- oven_roast
- simmer
- slow_cooker
doneness:
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
- name: dark_meat_optimal
  target_c: 77
  target_f: 170
  min_c: 74
  min_f: 165
  max_c: 82
  max_f: 180
  usda_safe: true
  recommended: true
cooking_methods_researched: 5 # 2026-12-22: 5 counted methods have a leaf; air_fryer, boil, charcoal_grill, confit, cure, deep_fry, grill, oven_broil, pan_fry, pan_sear, poach, pressure_cooker, salt_bake, saute, smoker, sous_vide, steam, stir_fry and whole_roast surveyed as honest negatives
quality_assessed: 2026-12-22
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 4
-->
# Goose Thigh — Cut Overview

## Cut profile

Goose thigh (*gåslår*, Swedish; *Gänseschenkel*, German; *cuisse d'oie*, French; *gęsie nogi*,
Polish) is the top portion of the leg — the *biceps femoris*, *semitendinosus*,
*semimembranosus* and *gracilis* muscles around the femur. Goose thigh is much richer and fattier
than chicken or turkey thigh: a goose's subcutaneous and intramuscular fat is higher in oleic
acid, giving it a silkier texture when rendered. The combination of highly worked muscle fibres
and a thick fat layer means the thigh is the darkest, most flavourful part of the goose — more so
even than the leg — and that fat is what makes a long oven cook possible without drying.

### Why this cut wants a temperature most poultry would call overcooked

The eight fetched records across the two leaves settle this cut's central question, and they
agree: goose thigh is done at **75–85 °C**, with **80 °C** as the number three independent German
sources name. That is 6 °C *above* the 74 °C USDA poultry minimum, and it is not carelessness —
it is the collagen. At 74 °C the meat is safe but still firm and the skin has not fully rendered;
by 80 °C the connective tissue has converted to gelatine, the leg loosens from the bone (NDR's
physical test), and the fat has run out into the tray or the sauce.

So this cut carries two bands and recommends the higher one:

| Band | Target | Reads as |
|---|---|---|
| `safe` | 74 °C / 165 °F | USDA minimum — safe, still chewy |
| `dark_meat_optimal` | 77 °C / 170 °F, up to 82 °C | **recommended** — inside the corpus's 75–85 °C window |

The record that publishes the widest band (eat.de) gives **75–79 °C for rosa** and **80–85 °C for
durch**, which brackets both registry bands and justifies recommending the upper one.

### Per-method temperature application (researched 2026-10-26)

| Method | Leaf | Sources | Observed numerical evidence | Measured band | Gate status |
|---|---|---|---|---|---|
| Braise | [braise](./goose_thigh-braise.md) | 4 (DE ×4) | 80 °C gar (Die Frau am Grill); ≥80 °C (NDR); 75–79 / 80–85 °C (eat.de); 1 silent | 75–85 °C | ⚠️ distinct row open (DE ×4) |
| Oven roast | [oven_roast](./goose_thigh-oven_roast.md) | 4 (UK, PL, DE, US) | no leg temperature in any source; breast 55 °C (Raymond Blanc) | none published for the leg | ✅ count + distinct met |

**What this cut holds.** 5 method leaves and **37 records** on **37 distinct URLs**, across three culinary groups (B20, C2, D15). The old cut held 2 leaves in `methods:` — `braise` (4 records) and `oven_roast` (4 records) — with `cooking_methods_researched: 1` and no `culinary_groups`. Every leaf is now in the current format. All 24 sibling methods present in the recipe tree were surveyed; 5 have a leaf (`braise` 10, `oven_bake` 10, `oven_roast` 8, `simmer` 5, `slow_cooker` 4) and 19 are honest negatives with no leaf: `air_fryer`, `boil`, `charcoal_grill`, `confit`, `cure`, `deep_fry`, `grill`, `oven_broil`, `pan_fry`, `pan_sear`, `poach`, `pressure_cooker`, `salt_bake`, `saute`, `smoker`, `sous_vide`, `steam`, `stir_fry`, `whole_roast` (not in `methods:`). Group A is absent from the whole cut: searches for thigh-specific pages in Chinese, Japanese, Korean, Thai and Vietnamese found only whole-leg or whole-goose recipes.

**Relationship to sibling cuts and the shared URLs (decision).** The sibling goose cuts own the whole leg / leg quarter / drumstick (`goose_leg`), the goose breast (`goose_breast`) and the whole goose (`whole_goose`); this cut counts the goose thigh — thigh meat on the bone or boneless, separated from the drumstick, in the page's own words (`Gänseschenkel`, *husí stehna*, *gęsie udo/udka*, *kaz budu*, *gåslår*). The HEAD leaves already count German `Gänsekeulen` / English "goose legs" pages (all four HEAD `braise` records and HEAD `oven_roast` record 3), and the rebuilt leaves keep those HEAD records verbatim; new leaves follow the same naming where the page names the thigh. The prior `goose_leg` pass counted some pages whose local name is thigh or leg (`goose_leg-boil` 3–4 Polish *gęsie udo*; `goose_leg-air_fryer` 1 Danish *gåselår*); those URLs are already in the tree and are not reused here, so the two cuts differ in naming where HEAD did not settle it (recorded in Open gaps). **Shared URLs:** two counted URLs are shared with `goose_leg` and both come from HEAD: `die-frau-am-grill.de/gaensekeulen-rezept/` (`braise` record 2, kept verbatim) is also `goose_leg-braise.md` record 4, and `polishyourkitchen.com/polish-roasted-goose-legs-gesie-nogi/` (`oven_roast` record 2, kept verbatim) is also `goose_leg-oven_roast.md` record 1. **Decision: keep both.** Each one is a HEAD record in both cuts; dropping either would break the trust rule, and both cuts disclose the overlap in the cut and in the leaf. No new record reuses any URL already in `www/recipes/poultry/`: every candidate from all 24 method sweeps was checked against the list of all tree URLs (5041 URLs, 2026-12-22) before counting. A tree-wide grep of the final cut (2026-12-22) finds those 2 URLs and no other URL shared with another leaf or cut; 37 URLs over 37 records and no duplicate inside the cut.

**Temperature targets and numeric convention.** The two HEAD doneness bands are unchanged: `safe` (**74–77 °C, target 74 °C / 165 °F**) and `dark_meat_optimal` (**74–82 °C, target 77 °C / 170 °F**). Any printed meat or bath figure below 74 °C or above 82 °C is flagged; a figure in 74–82 °C sits inside the bands and is not flagged. A **numeric source** prints a pull or core figure **and** a separate served or rested figure; a single internal figure is counted as **pull/core**; a water-bath figure as **bath**; none as **no figure**. There are 0 numeric sources, 6 pull/core figures, 0 bath figures and 31 records with no figure. No leaf reaches the 3-source gate; all 5 leaves keep `## Temperature evidence — the consensus gate is not met`. 2 records in 2 leaves are flagged: `braise` 1 and `oven_bake` 10, both the 80–85 °C band whose 85 °C top sits 3 °C above the 82 °C band top.

**Probe placement across the leaves.** Where a record names a probe spot it names the thickest part of the thigh, clear of the bone (`oven_roast` 6, `oven_bake` 1); where a record names no spot, its leaf says so. HEAD `oven_roast` record 1 prints 55 °C for the breast, not for the leg: it is recorded as a breast figure and is not counted or flagged. Read every figure against the two bands `safe` (74–77 °C) and `dark_meat_optimal` (74–82 °C).

## Styckesprofil

Gåslår är den övre delen av benet — musklerna kring lårbenet — och det fetaste och mörkaste partiet på gåsen. Fettet under skinnet är rikare på oljesyra än kycklingens och kalkonens, vilket ger en silkigare textur när det renderar, och det är just fettlagret som gör att låret tål en lång ugnstillagning utan att torka.

De hämtade recepten i de två bladen pekar åt samma håll: gåslåret behöver mer värme än fågel i allmänhet, eftersom bindväven först då blir gelé och låret släpper från benet. Filen räknar därför med två nivåer — den lägre där köttet är färdigt men fortfarande segt, och den högre där skinnet har renderat och köttet mört. Dra i den övre delen av spannet och räkna med eftervärmning, eller gå hela vägen om du vill ha skinnet knaprigt. Vila tio till femton minuter före servering.

**Metodskillnad:** bräserat lår i Bräter med vin eller fond ger såsen på köpet; ugnsrostade lår på bädd av frukt eller ben kräver i stället att skinnet prickas, torkas och saltas före rostning.

## Summary

Goose thigh is cooked in **5 distinct methods** across three culinary groups in **37 records** (5 leaves: Braise 10, Oven Bake 10, Oven Roast 8, Simmer 5, Slow Cooker 4). Groups: B20, C2, D15. Every record was fetched and read on 2026-12-22 apart from the 8 old records carried from HEAD (`braise` records 1–4 and `oven_roast` records 1–4), which are kept verbatim under the trust rule with one `**Tradition**` line added to each; the 6 new `braise` records (5–10), the 4 new `oven_roast` records (5–8), all 10 `oven_bake` records, all 5 `simmer` records and all 4 `slow_cooker` records were fetched and read on 2026-12-22.

Goose thigh is the fattest, darkest part of the goose: dense, collagen-rich and rich in oleic acid, so it wants a long, gentle cook to render the skin and soften the connective tissue. The records come from German, Polish, Czech, Turkish, Hungarian, Swiss, Canadian and US kitchens; the leaves that survive the sweep are `braise`, `oven_bake`, `oven_roast`, `simmer` and `slow_cooker`. The 37 records print 0 numeric sources, 6 pull/core figures, 0 bath figures and 31 records with no figure. Figures above 82 °C are flagged in 2 leaves (`braise` 1, `oven_bake` 10; 2 records). No leaf reaches the 3-source numeric gate; all 5 keep `## Temperature evidence — the consensus gate is not met`. Nineteen methods are honest negatives with no leaf: `air_fryer`, `boil`, `charcoal_grill`, `confit`, `cure`, `deep_fry`, `grill`, `oven_broil`, `pan_fry`, `pan_sear`, `poach`, `pressure_cooker`, `salt_bake`, `saute`, `smoker`, `sous_vide`, `steam`, `stir_fry`, `whole_roast`.

## Temperature evidence

| Leaf | Records | Groups | Numeric sources (pull + served) | Other single pull/core figures | Bath figures | No figure | Flagged records |
|---|---|---|---|---|---|---|---|
| Braise | 10 | B8, D2 | 0 | 3 | 0 | 7 | 1 |
| Oven Bake | 10 | B3, D7 | 0 | 2 | 0 | 8 | 10 |
| Oven Roast | 8 | B4, C2, D2 | 0 | 1 | 0 | 7 | — |
| Simmer | 5 | B3, D2 | 0 | 0 | 0 | 5 | — |
| Slow Cooker | 4 | B2, D2 | 0 | 0 | 0 | 4 | — |

**Totals.** 37 records on 37 distinct URLs; 0 numeric sources, 6 single pull/core figures, 0 bath figures, 31 records with no figure (0 + 6 + 0 + 31 = 37; each record counted once). No leaf opens `## Temperature consensus`: no leaf has a numeric source, so all 5 keep `## Temperature evidence — the consensus gate is not met`. 2 records in 2 leaves print a meat figure above 82 °C and are flagged: `braise` 1; `oven_bake` 10. **What the figures say.** Six records print a leg figure, all as single pull/core figures with no served or rested figure anywhere: `braise` 1 (eat.de) prints **75–79 °C rosa** and **80–85 °C durch** — flagged, its 85 °C top is 3 °C above the 82 °C band top; `braise` 2 (Die Frau am Grill) prints **80 °C gar**, inside the bands and not flagged; `braise` 3 (NDR) prints **at least 80 °C**, inside the bands and not flagged; `oven_roast` 6 (Damla Gurme, Turkish) prints **at least 74 °C** in the thickest part, the `safe` floor, not flagged; `oven_bake` 1 (Receptovna.cz, Czech) prints **at least 74 °C** in the thickest part, not flagged; and `oven_bake` 10 (eat.de) prints the **80–85 °C** ideal core band, flagged at its 85 °C top. The 80 °C figures agree with the HEAD leaf's conclusion (75–85 °C, 80 °C practical); the two 74 °C figures sit at the USDA floor, 6 °C and more below them. No printed figure sits below 74 °C. The figures are not averaged; HEAD `oven_roast` 1's 55 °C is a breast target and is not a leg figure. The other 31 records print no figure and judge by time, basting and the meat loosening from the bone.

## Research files by cooking method

| Method | Leaf file | Status |
|---|---|---|
| Braise | `goose_thigh-braise.md` | 10 records (B8, D2), 0 numeric, 3 pull/core, 0 bath, 7 none, 1 flagged — 4-record floor met; rebuilt old leaf (4 old kept verbatim with one Tradition line each, 6 added; Group A absent; HEAD record 2 URL also counted in `goose_leg-braise.md`, carried from HEAD); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Bake | `goose_thigh-oven_bake.md` | 10 records (B3, D7), 0 numeric, 2 pull/core, 0 bath, 8 none, 1 flagged — 4-record floor met; new leaf (all records fetched 2026-12-22); Groups A, C absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Oven Roast | `goose_thigh-oven_roast.md` | 8 records (B4, C2, D2), 0 numeric, 1 pull/core, 0 bath, 7 none, no flagged record — 4-record floor met; rebuilt old leaf (4 old kept verbatim with one Tradition line each, 4 added; Group A absent; HEAD record 2 URL also counted in `goose_leg-oven_roast.md`, carried from HEAD); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Simmer | `goose_thigh-simmer.md` | 5 records (B3, D2), 0 numeric, 0 pull/core, 0 bath, 5 none, no flagged record — 4-record floor met; new leaf (all records fetched 2026-12-22); Groups A, C absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Slow Cooker | `goose_thigh-slow_cooker.md` | 4 records (B2, D2), 0 numeric, 0 pull/core, 0 bath, 4 none, no flagged record — 4-record floor met; new leaf (all records fetched 2026-12-22; record 1 is the MeatEater thigh confit slow-cooker cook); Groups A, C absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-22) |
| Air Fryer | — (no leaf) | Honest negative: no credible records — every air-fryer goose page cooks a whole leg (six already counted in `goose_leg-air_fryer.md`) or a whole bird; no thigh-specific recipe found in EN, DE, SV/DA/NO, PL, ZH, JA or RU (2026-12-22) |
| Boil | — (no leaf) | Honest negative: fewer than 4 credible records — 3 thigh-specific boil-then-finish pages (Küchengötter `Gänseschenkel mit Orangen-Rotkohl`; Borgmeier `Knusprige Gänseschenkel mit Bratäpfeln`; Prinsessornas kokbok `Gåslår med grönkål`); a second-pass search in 15+ query shapes found no fourth (2026-12-22) |
| Charcoal Grill | — (no leaf) | Honest negative: fewer than 4 credible records — 2 pages only (grily.net Czech `husí stehna`; grillreceptek.hu Hungarian `libacomb` on charcoal, 85–90 °C core); other charcoal hits cook whole `Gänsekeulen` or whole geese (2026-12-22) |
| Confit | — (no leaf) | Honest negative: fewer than 4 credible records — 1 thigh-specific page (MeatEater `BBQ Goose Thigh Confit`, a slow-cooker fat bath counted in `slow_cooker` 1); every other confit page cooks whole goose legs, most already counted in `goose_leg-confit.md` (2026-12-22) |
| Cure | — (no leaf) | Honest negative: no credible records — no raw-cured thigh-specific page with quantities and steps; leg hams are whole-leg or whole-goose cures and several URLs are already in the tree (2026-12-22) |
| Deep Fry | — (no leaf) | Honest negative: no credible records — no submerged-oil thigh-specific goose recipe; the closest page (boil then breaded pan-fry in 1 cup of oil) is already counted in `goose_leg-pan_fry.md` (2026-12-22) |
| Grill | — (no leaf) | Honest negative: no credible records — no thigh-specific gas or electric grill main cook with quantities and steps; every grill page cooks whole legs or a whole goose, or uses the grill only as a final crisp (2026-12-22) |
| Oven Broil | — (no leaf) | Honest negative: no credible records — every page uses the broiler or grill element only as a short final crisp after a roast, braise, boil or confit (2026-12-22) |
| Pan Fry | — (no leaf) | Honest negative: no credible records — 2 borderline leads held (icook.tw 28699 leg meat in a risotto; przyslijprzepis.pl `gęsie uda podsmazane`, thighs and drumsticks boiled then browned); Hungarian `libacomb` pan pages are whole leg (`goose_leg`); a second-pass search found no qualifying thigh-only recipe (2026-12-22) |
| Pan Sear | — (no leaf) | Honest negative: no credible records — every thigh hit is a sear before an oven, pot, slow cooker or fat bath; pan-fried hits are chicken, duck or goose breast (2026-12-22) |
| Poach | — (no leaf) | Honest negative: fewer than 4 credible records — 3 pages only (Küchengötter `Gänseschenkel mit Orangen-Rotkohl`; Borgmeier `Knusprige Gänseschenkel mit Bratäpfeln`; Prinsessornas kokbok `Gåslår med grönkål`), the same boil-then-roast leads; Hungarian `libacomb` pages are whole leg (2026-12-22) |
| Pressure Cooker | — (no leaf) | Honest negative: fewer than 4 credible records — 3 pages only (MeatEater `Caribbean Goose Tacos`; Why We Hunt `Red Thai Coconut Curry Goose`; Canada In The Rough `Wild Goose Quesadilla`); a Polish soup with one thigh was held to avoid padding (2026-12-22) |
| Salt Bake | — (no leaf) | Honest negative: many searches found 0 credible records for this cut — the single page found (Karol Okrasa, `Pieczone w soli uda gęsie`, Odcinek 107) is held in `goose_leg`'s salt_bake log too and is counted in neither cut (2026-12-22) |
| Saute | — (no leaf) | Honest negative: no credible records — quick pan cooks of goose thigh were covered braises, boils or whole legs; the only strip saute page names whole `Gänsekeulen` (2026-12-22) |
| Smoker | — (no leaf) | Honest negative: no credible records — smoked goose pages cook whole legs (most already in `goose_leg-smoker.md`) or whole birds; only a rillettes pre-smoke step and forum threads name thighs (2026-12-22) |
| Sous Vide | — (no leaf) | Honest negative: no credible records — every sous-vide goose page cooks whole legs, leg quarters or drumsticks, most already counted in `goose_leg-sous_vide.md` (2026-12-22) |
| Steam | — (no leaf) | Honest negative: no credible records — every steamed goose page cooks a whole bone-in leg or a whole bird; the six steamed whole-leg pages are already counted in `goose_leg-steam.md` (2026-12-22) |
| Stir Fry | — (no leaf) | Honest negative: no credible records — goose stir-fry pages cook breast or whole legs; Chinese, Vietnamese and other wok searches found no thigh-only page (2026-12-22) |
| Whole Roast | — (no leaf) | Honest negative: no credible records — every spit or rotisserie goose page cooks a whole goose (`whole_goose`); no thigh-only spit roast found (2026-12-22) |
| Reviewer sign-off | — | Signed off 2026-12-22, Reviewer round 2 — round 1 withheld 1 item (frontmatter close glued to the heading), fixed; 5 leaves, 37 records conform, 0 items in round 2 |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | Leaf and records | Status |
|-------|-------------------|------|------------------|--------|
| B | English | confit; Easy Goose Curry; fork tender; German Goose Noodle Soup; goose; goose legs; goose meat; Goose Stew; goose thighs; roast goose; roasted goose legs; slow cooker | `oven_roast` 1, 2, 4; `simmer` 1, 2, 3; `slow_cooker` 1, 2 | this cut |
| B | German | Ahornsirup; Alufolie; Apfelmus; Beifuß; Bratschlauch; Bräter; Butterschmalz; Geflügelbrühe; Gänsegewürzmischung; Gänsekeule; Gänsekeulen; Gänseschenkel; Gänsesuppe; Honig; Kartoffelknödel; Kerntemperatur; Majoran; Marinade; Rotkohl; Rotweinessig; Römertopf; Schmorsud; Schweineschmalz; Trockenpflaumen; Weisskohl; Weisswein; Zwiebeln | `braise` 1, 2, 3, 4, 5, 6, 9, 10; `oven_bake` 8, 9, 10; `oven_roast` 3, 5; `simmer` 2 | this cut |
| C | Turkish | beyaz şarap; biberiye; bulgur; elma; folyo; karanfil; kaz; kaz budu; kaz yağı; kekik; mercanköşk; salça; sarımsak; soğan; yoğurt; zeytinyağı | `oven_roast` 6, 7, 8 | this cut |
| D | Czech | alobal; celer; cibule; hořčice; husí prsa; husí stehna; husí stehno; husí sádlo; hříbky; jablka; kmín; kysané zelí; lokše; med; pekáč; pekáček; poklice; pomalé vaření; smetana; stehna; Svatomartinská husa; česnek | `oven_bake` 1, 2, 3, 4, 5; `slow_cooker` 4 | this cut |
| D | Hungarian | Sült libacomb | `oven_roast` 7 | this cut |
| D | Polish | blacha; bulion; cebula; cebule; cynamon; folia aluminiowa; gałka muszkatołowa; gęsich udek; Gęsie Nogi; gęsie udka; gęsie udo; gęś; gęś duszona; gęś udko; imbir; jabłka; jabłko; kapusta; liść laurowy; majeranek; makaron naleśnikowy; marchew; marchewka; miód; pietruszka; por; rosół; rosół z gęsi; rękaw do pieczenia; seler; skrzydła z gęsi; smalec; smalec z gęsi; szyja z gęsi; tłuszcz z gęsi; uda gęsi; uda gęsie; udka gęsie; wolnowar; ziele angielskie; śliwek; śliwowica | `braise` 7, 8; `oven_bake` 6, 7; `oven_roast` 2; `simmer` 4, 5; `slow_cooker` 3 | this cut |

**Evidence and caveats.** The rows are generated from the `## Verified language names` bullets of the 5 leaves (compiled 2026-12-22): each name is a term printed in a counted record and the leaf list gives the record numbers cited in that bullet. Where a bullet prints one shared citation after several names (for example "records 1–5"), all those names carry that citation. The Group column gives the culinary group the language belongs to. Where a bullet printed a name without any record citation, the row does not cite it. Loanwords listed in a leaf's "Loanwords printed in English text" bullet are not indexed; English dish names are indexed under English. No name was invented. The cut's `name_sv` is `Gåslår` and `name_da` is `Gåseoverlår`. Culinary groups present in the index: B, C, D; no Group A name appears in these records.

## Method sweep (2026-12-22)

All 24 sibling methods present in the recipe tree were surveyed. 5 have a leaf: `braise` (10), `oven_bake` (10), `oven_roast` (8), `simmer` (5), `slow_cooker` (4). Nineteen are honest negatives with no leaf and are not in `methods:`:
- **`air_fryer`** — searched EN, DE, SV/DA/NO, PL, ZH, JA and RU; every air-fryer goose page cooks a whole leg or a whole bird. No leaf.
- **`boil`** — a first pass found 3 thigh-specific boil-then-finish pages (Küchengötter, Borgmeier, Prinsessornas kokbok); a second pass in 15+ new query shapes across SV/DA/NO, FI, DE, PL, CZ, HU, RU, FR, TR and EN found no fourth. Below the 4-record floor; no leaf.
- **`charcoal_grill`** — 2 credible pages only (grily.net Czech `husí stehna`; grillreceptek.hu Hungarian `libacomb` on charcoal, 85–90 °C core); the strongest charcoal pages cook whole `Gänsekeulen` or whole geese. Below the 4-record floor; no leaf.
- **`confit`** — 1 thigh-specific page only (MeatEater `BBQ Goose Thigh Confit`, counted in `slow_cooker` 1); all other confit pages cook whole goose legs, most already in `goose_leg-confit.md`. Below the 4-record floor; no leaf.
- **`cure`** — no raw-cured thigh-specific page; leg hams are whole-leg or whole-goose cures. No leaf.
- **`deep_fry`** — no submerged-oil thigh-specific goose page; the closest (boil then breaded pan-fry in 1 cup of oil) is already counted in `goose_leg-pan_fry.md`. No leaf.
- **`grill`** — no thigh-specific gas or electric grill main cook; grill pages cook whole legs or a whole goose, or grill only as a final crisp. No leaf.
- **`oven_broil`** — every page uses the broiler or grill element only as a short final crisp after a roast, braise, boil or confit. No leaf.
- **`pan_fry`** — 2 borderline leads (icook.tw 28699; przyslijprzepis.pl `gęsie uda podsmazane`) and no qualifying thigh-only recipe; Hungarian `libacomb` pan pages are whole leg; a second-pass search in ~35 query shapes found none. No leaf.
- **`pan_sear`** — every thigh hit is a sear before an oven, pot, slow cooker or fat bath; pan-fried hits are chicken, duck or goose breast. No leaf.
- **`poach`** — 3 pages only (Küchengötter, Borgmeier and Prinsessornas kokbok — the same boil-then-roast leads); Hungarian `libacomb` pages are whole leg. Below the 4-record floor; no leaf.
- **`pressure_cooker`** — 3 pages only (MeatEater `Caribbean Goose Tacos`; Why We Hunt `Red Thai Coconut Curry Goose`; Canada In The Rough `Wild Goose Quesadilla`); a Polish soup with one thigh was held to avoid padding. Below the 4-record floor; no leaf.
- **`salt_bake`** — the only page found (Karol Okrasa, `Pieczone w soli uda gęsie`, Odcinek 107) is held in `goose_leg`'s salt_bake log too and is counted in neither cut. No leaf.
- **`saute`** — quick pan cooks of goose thigh were covered braises, boils or whole legs; the only strip saute page names whole `Gänsekeulen`. No leaf.
- **`smoker`** — smoked goose pages cook whole legs (most already in `goose_leg-smoker.md`) or whole birds; only a rillettes pre-smoke step and forum threads name thighs. No leaf.
- **`sous_vide`** — every sous-vide goose page cooks whole legs, leg quarters or drumsticks, most already in `goose_leg-sous_vide.md`. No leaf.
- **`steam`** — every steamed goose page cooks a whole bone-in leg or a whole bird; the six steamed whole-leg pages are already in `goose_leg-steam.md`. No leaf.
- **`stir_fry`** — goose stir-fry pages cook breast or whole legs; wok searches in ZH, VI, KO, JA, TH, EN and others found no thigh-only page. No leaf.
- **`whole_roast`** — every spit or rotisserie goose page cooks a whole goose (`whole_goose`); no thigh-only spit roast found. No leaf.

## What this pass changed (2026-12-22)

- Rebuilt the old-format `braise` leaf: 4 HEAD records kept verbatim under the trust rule (one `**Tradition**` line added under each `**Inspired by**` line), the HEAD `## Styckesprofil` body kept byte-identical, the HEAD `## Cut profile` text kept and extended, 6 new records added (4 → 10 records on 10 distinct URLs; Groups B ×8, D ×2). Its 3 pull/core figures are records 1–3; record 1 is flagged. The old `## Temperature summary` section is replaced by the current 7-column evidence table.
- Rebuilt the old-format `oven_roast` leaf: 4 HEAD records kept verbatim (one `**Tradition**` line added each), HEAD `## Styckesprofil` byte-identical, HEAD `## Cut profile` text kept and extended, 4 new records added (4 → 8 records on 8 distinct URLs; Groups B ×4, C ×2, D ×2). Its 1 pull/core figure is record 6; no record is flagged.
- Added 3 new leaves fetched 2026-12-22: `oven_bake` (10: B ×3, D ×7), `simmer` (5: B ×3, D ×2) and `slow_cooker` (4: B ×2, D ×2).
- Method survey complete: `methods:` 2 → 5 (sorted: `braise`, `oven_bake`, `oven_roast`, `simmer`, `slow_cooker`), `cooking_methods_researched` 1 → 5; `quality_assessed` → 2026-12-22; `culinary_groups:` added as [B, C, D]. HEAD `name_sv` (Gåslår), `name_da` (Gåseoverlår), `doneness:` (`safe` 74–77 °C target 74; `dark_meat_optimal` 74–82 °C target 77), `usda_safe_*`, `recommended_doneness`, rest 10–15, carryover 4, the HEAD `## Cut profile` text and the HEAD `## Styckesprofil` are unchanged. The manifest version is not touched.
- Nineteen honest negatives with no leaf: `air_fryer`, `boil`, `charcoal_grill`, `confit`, `cure`, `deep_fry`, `grill`, `oven_broil`, `pan_fry`, `pan_sear`, `poach`, `pressure_cooker`, `salt_bake`, `saute`, `smoker`, `sous_vide`, `steam`, `stir_fry`, `whole_roast` (not in `methods:`). `boil` and `pan_fry` were searched a second time with held leads (as asked after the `goose_leg` pass): `boil` reached 3 credible thigh-specific records and stayed an honest negative; `pan_fry` found no qualifying thigh-only record (Hungarian `libacomb` pan pages are whole leg). `slow_cooker` reached the floor of 4 after the retry added a fourth record.
- Shared URLs settled: both HEAD shared URLs with `goose_leg` (`braise` 2 and `oven_roast` 2) are kept, because both records are HEAD records in both cuts and dropping them would break the trust rule; both are disclosed in the cut and the leaves. No new record reuses any URL already in `www/recipes/poultry/` (all candidates checked against 5041 tree URLs).
- Parallel-write overlaps resolved: the MeatEater `BBQ Goose Thigh Confit` page is counted once, in `slow_cooker` 1 (the `confit` negative log holds it as the same lead); Why We Hunt `Red Thai Coconut Curry Goose` is held in no leaf after the `slow_cooker` / `pressure_cooker` parallel search (both logs name it); the Küchengötter, Borgmeier and Prinsessornas kokbok pages are held leads shared by the `boil` and `poach` negative logs and are counted in neither leaf.
- The cut's evidence table, Research-files table and names index are generated by script from the leaves' evidence tables, count lines and `## Verified language names` bullets (script removed after generation). The HEAD `## Open gaps` text is kept below as history.

## Open gaps

### Improvement priorities

1. **Numeric evidence is absent.** 0 numeric sources in the whole cut; 6 records print a single pull/core figure (`braise` 1–3, `oven_roast` 6, `oven_bake` 1 and 10) and 31 print no figure. All 5 leaves keep `## Temperature evidence — the consensus gate is not met`. No record prints a separate served or rested figure.
2. **Flagged figures.** 2 records are flagged, both the 80–85 °C band whose top is above the 82 °C band: `braise` 1 (eat.de) and `oven_bake` 10 (eat.de). No printed leg figure sits below 74 °C. HEAD `oven_roast` 1's 55 °C is a breast target, not a leg figure.
3. **Group coverage.** A ×0, B ×20, C ×2, D ×15. Group A is absent from the whole cut; Group C appears only in `oven_roast` (2 Turkish records); `braise`, `oven_bake`, `simmer` and `slow_cooker` lack Group C. Group B is absent from none; Group D is absent from none. Absences are unproven, not proven negative.
4. **Thin leaves.** `slow_cooker` sits at the 4-record floor (4) and `simmer` at 5; `braise`, `oven_bake` and `oven_roast` are at 8–10. `slow_cooker` record 4 (Lauben) gives loose quantities, and record 3 (Crockpot.pl) has no byline; declared in the leaf.
5. **Honest negatives (19).** `air_fryer`, `boil` (3 records held), `charcoal_grill` (2), `confit` (1, counted in `slow_cooker`), `cure`, `deep_fry`, `grill`, `oven_broil`, `pan_fry` (2 borderline leads), `pan_sear`, `poach` (3), `pressure_cooker` (3), `salt_bake` (1), `saute`, `smoker`, `sous_vide`, `steam`, `stir_fry` and `whole_roast` have no leaf. Retry leads: Küchengötter, Borgmeier and Prinsessornas kokbok (`boil`/`poach`); grily.net and grillreceptek.hu (`charcoal_grill`); MeatEater `Caribbean Goose Tacos`, Why We Hunt curry and Canada In The Rough quesadilla (`pressure_cooker`); icook.tw 28699 and przyslijprzepis.pl `gęsie uda podsmazane` (`pan_fry`); Karol Okrasa Odcinek 107 (`salt_bake`).
6. **Boundary with sibling cuts.** The whole leg belongs to `goose_leg`, the breast to `goose_breast` and the whole bird to `whole_goose`. Two counted URLs are shared with `goose_leg` from HEAD and kept: `die-frau-am-grill.de/gaensekeulen-rezept` (`braise` 2 ↔ `goose_leg-braise` 4) and `polishyourkitchen.com/polish-roasted-goose-legs-gesie-nogi` (`oven_roast` 2 ↔ `goose_leg-oven_roast` 1). Naming overlap: the HEAD leaves count German `Gänsekeulen` as this cut, so rebuilt HEAD records and new `oven_bake` 8–10 keep that naming; `goose_leg` already counted some thigh-named pages (Polish *gęsie udo* in `goose_leg-boil`, Danish *gåselår* in `goose_leg-air_fryer`), and those URLs are not reused here. The cuts therefore differ in naming where HEAD did not settle it. Thin internal boundaries, all declared in the leaves: `braise` vs `oven_bake` vs `oven_roast` (covered dish vs open roasting); `simmer` vs `slow_cooker` (stovetop soup/stew vs electric slow cooker); `braise` 7–8 Polish *udo* counts as thigh while `oven_bake` 6–7 *udka* and `slow_cooker` 3 *udka* are declared borderline.
7. **Old records not re-opened.** The 8 HEAD records (`braise` 1–4 and `oven_roast` 1–4) were kept verbatim under the trust rule and their pages were not fetched again; one `**Tradition**` line was added to each. These eight records predate `**Temperature guidance**` and `**What the source adds**` and are kept without them; HEAD `oven_roast` 1–4 keep their old Serves/Cook line shape. No HEAD record is un-URLed. Both HEAD `## Styckesprofiler` bodies are byte-identical. The HEAD `## Cut profile` text (including the 2026-10-26 per-method table and the `Method survey is open`-type statements of that pass) is kept verbatim under the trust rule; the sweep is now complete as the paragraphs and tables above state.
8. **Held leads.** Notable pages found but not counted: MeatEater `BBQ Goose Thigh Confit` (counted in `slow_cooker` 1); Why We Hunt `Red Thai Coconut Curry Goose` (counted in `slow_cooker` 2, also a pressure-cooker alternative); Canada In The Rough `Wild Goose Quesadilla` (pressure-cooker lead); `kuechengoetter.de` `Gänseschenkel mit Orangen-Rotkohl`, `borgmeier.com` `Knusprige Gänseschenkel mit Bratäpfeln` and `prinsessornaskokbok.blogspot.com` `Gåslår med grönkål` (boil/poach leads); `grily.net` and `grillreceptek.hu` (charcoal leads); `icook.tw/recipes/28699` and `przyslijprzepis.pl` `gęsie uda podsmazane` (pan-fry leads); Karol Okrasa `Pieczone w soli uda gęsie` (salt-bake, held in neither cut); and the unread leads logged in each leaf's search log.
9. **Searches not completed.** Several leaves record held or unsearched queries as unproven rather than proven negatives (for example the Group A gap in every leaf and the Group C gaps; a few query rounds were rate-limited); each leaf's search log names the rejected cards and URLs.

### From HEAD (kept as history)

The text below is the HEAD `## Open gaps` section, kept verbatim as history of the 2026-10-26 pass. Two of its points are superseded by this pass: `confit` is now an honest negative (1 thigh-specific record, counted in `slow_cooker`), and the method survey is now complete (5 leaves, 19 honest negatives).

### Registry correction recorded this pass

`goose_thigh` in `cooking_data.py` declared `recommended_doneness="well_done"`, a band this cut
does **not** define — its bands are `safe` and `dark_meat_optimal` (the same class of bug found on
`cured_ham` in the previous pass). It now declares `dark_meat_optimal`, which is also what the
corpus supports.

### Method discovered but not registered

**Confit.** The French corpus for this cut is overwhelmingly confit — goose legs salted overnight
and poached slowly in their own fat (12-hour cooks appear repeatedly, e.g. Québec's FédéCP and
Sentier Chasse-Pêche records). There is no `confit` value in `CookingMethod`, and inventing one
would require a `CookingMethodInfo` entry, an AI-style mapping and panel support, so it is
**recorded as a queued system change rather than faked as `braise`**. This is the single biggest
missing method on this cut.

### Improvement priorities

1. Two more leaves: `confit` once the enum supports it (the highest-value addition, with
   four French sources already identified), and `smoker` (Wildfowl's pulled goose legs and Idaho
   Fish & Game's smoked goose; the Wildfowl page is paywalled and Idaho's is breast-focused, so
   both need verification before they can be counted)
2. Groups A and C — searched and not found on this pass; record the searched-negatives
   if a second attempt also fails
3. Braise distinct row: one non-German braised goose-leg source (Swedish *gåslår i ugn*
   or Danish *gåselår* would fix it and would also widen Group D's internal diversity)
