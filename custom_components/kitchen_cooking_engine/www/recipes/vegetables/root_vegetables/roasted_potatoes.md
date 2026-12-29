<!-- KCE:CUT
type: cut
slug: roasted_potatoes
name: Roasted Potatoes
name_sv: Rostad potatis
name_da: Ovnstegte kartofler
category: vegetables
meat: root_vegetables
cut_type: Root Vegetables
methods:
- air_fryer
- boil
- oven_roast
doneness:
- name: caramelized
  target_c: 160
  target_f: 320
  min_c: 150
  min_f: 300
  max_c: 175
  max_f: 350
  usda_safe: true
cooking_methods_researched: 0 # Sweep open: steam, pressure_cooker and grill have no leaf yet; boil added 2026-12-29.
quality_assessed: 2026-04-27
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
culinary_groups: [A, B, C, D]
-->
# Roasted Potatoes — Cut Overview

## Cut profile

Roasting potatoes (*Solanum tuberosum*) converts raw starch to a crisp, caramelised exterior and fluffy interior. The potato's cell structure determines roasting success: high-starch varieties (Maris Piper, Russet, King Edward, Desirée) have more amylose-rich starch granules that swell dramatically and burst on parboiling, producing a rough, "chuffed" exterior surface that absorbs fat and crisps intensely. Waxy varieties (Charlotte, Jersey Royal, fingerling) have more amylopectin, retain their shape better, but produce less crisp results. The Maillard reaction at the potato surface (starting around 150 °C) creates the characteristic golden-brown crust; starch gelatinisation at the interior requires reaching 95–100 °C core temperature.

## Styckesprofil

Rostad potatis är den svenska söndags- och grillpotatisen: klyftor eller halvor som får färg i ugnen med olja, salt och gärna rosmarin eller timjan. Det är stärkelsen som avgör resultatet — mjöliga sorter som King Edward och Asterix ger en fluffig insida och knaprig yta, medan fasta sorter som Mandelpotatis håller ihop men blir mindre luftiga. Koka potatisen nästan färdig först och skaka den i grytan så att ytan blir lite ruggad; då fäster oljan bättre och klyftorna får en jämn, krispig skorpa. Lägg dem inte för tätt på plåten, då ångar de i stället för att rostas, och salta först när de är klara.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air Fryer | `roasted_potatoes-air_fryer.md` | 6 sources (UK, US, DK) - groups B, D, 0 numeric |
| Boil | `roasted_potatoes-boil.md` | 4 sources (SE, TR, IT, UK) - groups B, C, D, 0 numeric |
| Oven Roast | `roasted_potatoes-oven_roast.md` | 7 sources (UK, ES, IN, AU, TR, DK) - groups A, B, C, D, 3 numeric (consensus opened) |

## Names for this cut in other languages - reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| B | French | pommes de terre | 750g, "Pommes de terre vapeur": ingredient "12 pommes de terre à chair ferme (comme la charlotte)" | this cut |
| B | Italian | patate | GialloZafferano, "Patate lesse": ingredient "Patate 500 g"; title names the boiled potato dish | this cut |
| B | Greek | πατάτες | Άργυρω (argiro.gr), "Πατάτες στο air fryer": ingredient "4 μέτριες πατάτες" | this cut |
| C | Turkish | patates | Yemek.com, "Fırında Patates": ingredient "4 adet orta boy patates" | this cut |
| D | Swedish | potatis | Köket.se, "Koka potatis": ingredient "1 kg potatis" | this cut |
| D | Danish | kartofler | Madensverden.dk, "Kartofler i airfryer": ingredient "750 g kartofler (små og med skræl)" | this cut |

**Evidence and caveats.** Every name above comes from a real page fetched with `curl` on 2026-12-29; the URLs are logged in the leaves (`750g.com/pommes-de-terre-vapeur-r38297.htm`, `ricette.giallozafferano.it/Patate-lesse.html`, `argiro.gr/recipe/patates-sto-air-fryer/`, `yemek.com/tarif/firinda-patates/`, `koket.se/koka-potatis`, `madensverden.dk/kartofler-i-airfryer/`). The rows are single-vegetable names with no butchery distinction; each source uses the name for the potato itself, so all are marked `this cut`.

## Summary

- **Records:** 17 in **3** method leaves - `air_fryer` 6, `boil` 4, `oven_roast` 7.
- **Leaves:** 3; `methods:` lists `air_fryer`, `boil` and `oven_roast`. `cooking_methods_researched: 0` because the method sweep is open.
- **Culinary groups present:** **A, B, C, D** in the cut file. `air_fryer` covers B and D; `boil` covers B, C and D; `oven_roast` covers A, B, C and D.
- **Numeric sources:** 3, all in `oven_roast` (the three cited records state 92-96 °C). The `air_fryer` and `boil` leaves have 0 numeric sources. Only `oven_roast` opens a `## Temperature consensus`; `air_fryer` and `boil` stay on comparator tables.
- **Negative searches:** logged in each leaf. The 2026-12-29 pass added one Danish air-fryer record, one Turkish and one Danish oven-roast record, and four boil records. No Group C or A air-fryer potato recipe was found; the boil leaf has no numeric internal-temperature source.

## Collection status

| Field | Value |
|-------|-------|
| Records | 17 (3 numeric, all `oven_roast`; 14 non-numeric) |
| Method leaves | 3 (`air_fryer`, `boil`, `oven_roast`) |
| Culinary groups | cut `[A, B, C, D]`; `air_fryer` [B, D]; `boil` [B, C, D]; `oven_roast` [A, B, C, D] |
| Numeric sources | 3 (`oven_roast` 3); `air_fryer` 0; `boil` 0 |
| `cooking_methods_researched` | 0 - method sweep open |
| Leaf warning marker | `air_fryer` and `boil` carry `ANALYSIS GATE NOT MET`; `oven_roast` carries `CONFORMS TO TOR` |

## Open gaps

- `air_fryer` is missing Groups A and C, and has 0 numeric sources, so its consensus table stays closed.
- `boil` has 4 records covering Groups B, C and D; Group A is missing and all four sources judge doneness by a knife, fork, stick or time, so the consensus table stays closed.
- `oven_roast` now covers Groups A, B, C and D with 7 records; 3 numeric records all cite the 92-96 °C band, so the spread is narrow, and 4 comparators state no core temperature.
- Method sweep is open: `boil` was added 2026-12-29. `steam` has two real French fetched candidates (`marmiton.org` and `750g.com` vapeur cards) but not a four-tradition set yet; `pressure_cooker` has Italian and Turkish candidates fetched; `grill` has no confirmed leaf source yet. `cooking_methods_researched` stays 0.
