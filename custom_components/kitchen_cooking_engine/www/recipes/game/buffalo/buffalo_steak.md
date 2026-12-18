<!-- KCE:CUT
type: cut
slug: buffalo_steak
name: Buffalo Steak
name_sv: Buffelbiff
name_da: Bøffelbøf
category: game
meat: buffalo
cut_type: Buffalo
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- charcoal_grill
- grill
- pan_sear
doneness:
- name: rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
- name: medium_rare
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
  recommended: true
- name: medium
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: false
- name: medium_well
  target_c: 66
  target_f: 150
  min_c: 63
  min_f: 145
  max_c: 68
  max_f: 155
  usda_safe: true
cooking_methods_researched: 0 # Method survey open: the 2026-12-18 pass created the missing charcoal_grill leaf and kept the three declared leafed methods (charcoal_grill, grill, pan_sear). No new method was added; other leads (oven-roast and stir-fry alternatives inside pan_sear, pan-or-embers boundary) have no 4–6-source set. No full sweep yet.
quality_assessed: 2026-12-18
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Buffalo Steak — Cut Overview

## Cut profile

> **Context note**: In this project, *buffalo* refers to **water buffalo** (*Bubalus bubalis* — carabao in the Philippines, bhaisa in India) rather than American bison (which is in the `bison/` category). Water buffalo is the most widely eaten large ruminant in Asia, with very large production in India, China, Pakistan, the Philippines, Vietnam, and Indonesia. It is also consumed in parts of Africa and South America.

Water buffalo steak is cut from the same primal positions as beef (loin, rib, rump) — the *longissimus dorsi*, *biceps femoris*, and *psoas major* are the main steak muscles. The meat is similar in structure to lean beef: deep red, slightly sweeter than standard bovine beef, with lower intramuscular fat. Because it is leaner than grain-fed beef, it cooks faster and becomes tough above 70 °C. The fetched records target medium-rare to medium in most traditions (pulls of 49–63 °C), with the cut's `medium_rare` recommendation matching the dry-seared and charcoal-grilled targets. One pan record is a covered braise and finishes at 72–77 °C, and the species is mixed: several North American records cook bison under the name "buffalo", as flagged in the leaves.

## Styckesprofil

Buffelbiff skärs av rygg och bakdel från vattenbuffel och påminner om magert nötkött: mörkt, fast och sparsamt fettat, men något sötare i smaken. Eftersom fettet är så sparsamt går köttet snabbt från rosa till torrt, så det ska stekas eller grillas snabbt på hög värme och dras tidigt. Sonden sätts i den tjockaste muskeldelen borta från ben, och eftervärmningen är omkring 3 °C — låt biffen vila innan den skivas. Bräserade delar av samma djur blir däremot möra först långt över biffgraderna.

## Scope and names

This cut covers **buffalo steak**: lean loin, rib and rump steaks of water buffalo (*Bubalus bubalis*, called carabeef in the Philippines and India) and, in the North American records, bison (*Bison bison*) sold as "buffalo". It covers grill (gas and charcoal), charcoal grill and pan-sear methods. Water-buffalo and bison records are flagged in their leaves. Not this cut: buffalo roast, burger, brisket, shank, short ribs.

- English: **buffalo steak**, **water buffalo steak**, **carabeef** (fetched records in all three leaves); **bison steak** (in the US and Canadian records of `charcoal_grill` and `grill`, which cook bison under the name "buffalo").
- Swedish: **buffelbiff** (frontmatter `name_sv` only, unverified by a fetched recipe page).
- Danish: **bøffelbøf** (frontmatter `name_da` only, unverified by a fetched recipe page).
- Greek: **βουβαλίσια μπριζόλα** (fetched Gastronomos grill record and Mporas pan-sear record).
- Spanish: **filete de búfalo**, **chuletón de búfalo** (fetched Carnes Camponatura pan-sear and charcoal-grill producer pages).

## Research files by cooking method

- [Charcoal Grill](./buffalo_steak-charcoal_grill.md) — 4 records (3 numeric): Vindulge / Mary Cressler (US, 120–125 °F), Kingsford / Ted Reader (Canada, no temperature), YAKINIKU (Netherlands, 50 °C core) and Carnes Camponatura (Spain, 50–57 °C). New leaf 2026-12-18. Group B only (US ×1, Canada ×1, Netherlands ×1, Spain ×1); count and distinct-tradition gates met
- [Grill](./buffalo_steak-grill.md) — 5 records (3 numeric): Yummy.ph (Filipino, 140–145 °F), Daskochrezept.de (German, 126–131 °F), IndianHealthyRecipes.com (Indian, 140–145 °F), Reverent Acres (Canada, no temperature) and Gastronomos (Greek, no temperature). Groups A and B (Filipino, German, Indian, Canadian, Greek); count and distinct-tradition gates met
- [Pan Sear](./buffalo_steak-pan_sear.md) — 6 records (4 numeric): Panlasang Pinoy (Filipino, 140–145 °F), Chefkoch.de (German, 140 °F), IndianHealthyRecipes.com (Indian, 162–167 °F), Pompeo Zollo (Italian, no temperature), Mporas (Greek, no temperature) and Carnes Camponatura (Spain, 129–135 °F pull). Groups A and B (Filipino, Indian, German, Italian, Greek, Spanish); count and distinct-tradition gates met

## Summary

Buffalo steak is a lean loin, rib or rump steak and its three leaves hold **15 records**: 4 in `charcoal_grill`, 5 in `grill` and 6 in `pan_sear`. **Ten of 15 records state an internal temperature**: 3 of 4 in `charcoal_grill`, 3 of 5 in `grill` and 4 of 6 in `pan_sear`. The 2026-12-18 pass added 8 fetched records: the four records of the new `charcoal_grill` leaf, Gastronomos (Greek) to `grill`, and Pompeo Zollo (Italian), Mporas (Greek) and Carnes Camponatura (Spain) to `pan_sear`. All three leaves now meet the 4–6-record count gate and the distinct-tradition gate, and the missing declared `charcoal_grill` leaf is built. Groups present are **A and B**; Groups C and D are absent from every leaf. The corpus is mixed in species: the cut's context note defines buffalo as water buffalo, but the US record in `charcoal_grill` explicitly uses American bison and the Canadian and Dutch records in that leaf name no species. Explicit water buffalo appears in the Spanish `charcoal_grill` record, `grill` records 1, 3, 4 and 5, and `pan_sear` records 1, 4, 5 and 6. The leaves flag each case. The numeric pulls span 49–75 °C: quick cooks pull at 49–63 °C for rare to medium, while the Indian covered pan record finishes at 72–77 °C. `cooking_methods_researched` stays 0 because the method survey is open.

## Collection status and per-leaf table

| Method | Leaf file | Records | Numeric | Groups | Status |
|---|---|---|---|---|---|
| Charcoal Grill | [buffalo_steak-charcoal_grill.md](./buffalo_steak-charcoal_grill.md) | 4 | 3 | B | ⚠️ Count and distinct-tradition gates met; Groups A, C, D absent; one non-numeric record; species flags (bison, unnamed, water buffalo) |
| Grill | [buffalo_steak-grill.md](./buffalo_steak-grill.md) | 5 | 3 | A, B | ⚠️ Count and distinct-tradition gates met; Groups C, D absent; two non-numeric records; earlier records include adapted beef/bison recipes |
| Pan Sear | [buffalo_steak-pan_sear.md](./buffalo_steak-pan_sear.md) | 6 | 4 | A, B | ⚠️ Count and distinct-tradition gates met; Groups C, D absent; method-boundary doubt for five records (covered braises and sauced pan-fries); only one dry sear; four numeric pulls, three numeric finals |
| **Total** | **3 leaves** | **15** | **10** | **A, B** | 3 of 3 declared leaves present; Groups C and D absent |

Counts read from the three leaf files after the 2026-12-18 pass: **15 records**, **10 numeric sources** (charcoal_grill 3, grill 3, pan_sear 4) and **5 non-numeric comparators** (charcoal_grill 1, grill 2, pan_sear 2). The pass created the `charcoal_grill` leaf, added one record to `grill` and three to `pan_sear`, added `culinary_groups` to all three leaves (charcoal_grill [B], grill [A, B], pan_sear [A, B]) and `culinary_groups: []` to the cut, added or standardized `**Tradition**` lines, added Temperature consensus, Summary, Collection status and search log, Limits, warning markers and Tree position to all three leaves, fixed the stale Tree position paths and the grill leaf's incorrect closing claim, and rebuilt this cut file.

| Item | Value |
|---|---|
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | English | buffalo steak, water buffalo steak, carabeef, bison steak | fetched records in all three leaves; bison in the North American records that write "buffalo" | this cut |
| D | Swedish | buffelbiff | frontmatter `name_sv` only; no fetched Swedish page | this cut; unverified |
| D | Danish | bøffelbøf | frontmatter `name_da` only; no fetched Danish page | this cut; unverified |
| B | Greek | βουβαλίσια μπριζόλα | fetched Gastronomos grill record and Mporas pan-sear record | this cut |
| B | Spanish | filete de búfalo, chuletón de búfalo | fetched Carnes Camponatura pan-sear and charcoal-grill pages | this cut |

## Method survey

`cooking_methods_researched: 0` records that the survey is open. The 2026-12-18 pass created the
missing `charcoal_grill` leaf and kept the three declared leafed methods (`charcoal_grill`,
`grill`, `pan_sear`); no additional method was registered. **Oven-roast finish** and **stir-fry**
are leads inside `pan_sear` (Camponatura's *lomo saltado* note and Mporas's oven-grill
alternative) and have no 4–6-source set. **Pan-or-embers** is a boundary (Camponatura's
*entrecot de búfalo* page allows both) and is not a separate leaf. Group A, C and D searches in
Filipino, Vietnamese, Indonesian, Arabic, Turkish, Persian, Greek, Swedish, Danish, German,
Bulgarian, Romanian and Russian found no fetchable qualifying non-Group-B charcoal-grilled or
pan-seared steak record; all negatives are logged in the leaves.

## Limits

- Group C and Group D are absent from all three leaves; every leaf holds Group A and/or Group B
  records only. Searches in English, Greek, Arabic, Turkish, Persian, Bulgarian, Romanian,
  Russian, Swedish and Danish found no qualifying Group C or D record with quantities and numbered
  steps.
- `charcoal_grill` is a new leaf (4 records, bottom of the 4–6 gate); one record is non-numeric
  (Kingsford / Ted Reader, time and cue only), and all four records are Group B with species
  flags: the US recipe explicitly uses American bison, the Canadian and Dutch records name no
  species, and only the Spanish record is explicitly water buffalo. The Spanish record is a
  producer page with no measured oil or salt quantity and no named author.
- `grill` holds five records, three numeric (Filipino, German, Indian) and two non-numeric
  (Canadian producer instruction page, Greek Gastronomos timing cue); records 1–4 were accepted
  as written, and records 1–3 include adapted beef/bison recipes.
- `pan_sear` holds six records, but only the Spanish producer guide is a dry hot-pan sear; records
  2 and 3 are covered braises, and records 1, 4 and 5 are sauced pan-fries or sauced pan-sears.
  Four records give a pull temperature, only three a final serving temperature. The Indian record
  finishes at 72–77 °C because it is a covered braise, not because it disagrees on searing.
- The numeric pulls across the leaves span 49–75 °C; the 72–77 °C covered braise and the 60–65 °C
  medium targets are recorded per record and not averaged into the cut's `medium_rare`
  recommendation.
- Earlier records were accepted as written and not re-fetched; only the eight accepted pages
  fetched on 2026-12-18 were read into records this pass.

## Open gaps

1. **Groups C and D are absent from all three leaves.** In-language searches in Arabic, Turkish,
   Persian, Greek, Egyptian Arabic, Bulgarian, Romanian, Russian, Swedish and Danish returned no
   fetchable recipe with full quantities and numbered steps. Group C and D steak recipes remain
   the realistic routes.
2. **`cooking_methods_researched` stays 0.** The method survey is open; oven-roast finish,
   stir-fry and pan-or-embers leads inside `pan_sear` have no 4–6-source set, and no additional
   method leaf is built.
3. **Species mix:** the US charcoal record explicitly uses American bison, the Canadian charcoal
   record writes "buffalo" with no species, the Dutch charcoal record names no species, and the
   German pan-sear record is a bison roast. Explicit water buffalo appears in the Spanish
   charcoal record, `grill` records 1, 3, 4 and 5, and `pan_sear` records 1, 4, 5 and 6. The
   leaves flag each record.
4. **Numeric evidence is uneven:** `grill` has two non-numeric records (Canadian, Greek) and
   `charcoal_grill` has one (Canadian); only three `pan_sear` records give a final serving
   temperature.
5. **`pan_sear` method boundary:** five of six records are sauced pan-fries or covered braises;
   only the Spanish guide is a dry sear. The doubt is logged in the leaf.
6. **Doneness stays at `medium_rare`**; the Indian covered braise finishes at 72–77 °C and the
   Filipino, Indian and German medium records finish at 63–65 °C, recorded per leaf and not
   averaged into the cut.
7. **Uncounted and boundary records** are logged in the leaves: Big Green Egg, D'Artagnan, Cowboy
   Charcoal, Extraordinary BBQ, Hey Grill Hey, Modern Farmhouse Eats, In the Kitch, Jackson Hole
   (US charcoal duplicates), Camponatura entrecôte (pan-or-embers), Mporas (pan primary),
   Globo Receitas (Brazil, no protocol group and no temperature), Fading D Farm (guide) and the
   clubandresortbusiness tenderloin (complete, not counted to keep the leaf at five).

## Tree position

| Field | Value |
|-------|-------|
| Category | `game` |
| Cut type folder | `buffalo/` |
| Cut slug | `buffalo_steak` |
| File | `buffalo_steak.md` |
| Full path | `www/recipes/game/buffalo/buffalo_steak.md` |
| Leaves | `buffalo_steak-charcoal_grill.md`, `buffalo_steak-grill.md`, `buffalo_steak-pan_sear.md` |
