<!-- KCE:CUT
type: cut
slug: roasted_parsnips
name: Roasted Parsnips
name_sv: Rostade palsternackor
name_da: Bagte pastinakker
category: vegetables
meat: root_vegetables
cut_type: Root Vegetables
methods:
- air_fryer
- oven_roast
doneness:
- name: tender
  target_c: 95
  target_f: 203
  min_c: 90
  min_f: 195
  max_c: 100
  max_f: 212
  usda_safe: true
  recommended: true
- name: caramelized
  target_c: 160
  target_f: 320
  min_c: 150
  min_f: 300
  max_c: 175
  max_f: 350
  usda_safe: true
cooking_methods_researched: 0 # Sweep open: steam, pressure_cooker, saute, grill and boil not yet written as leaves.
quality_assessed: 2026-04-26
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 1
culinary_groups: [A, B, D]
-->
# Roasted Parsnips — Cut Overview

## Cut profile

Parsnips (*Pastinaca sativa*) in the air fryer become golden, caramelised and crispy at the tips in 16–20 minutes at 190–200 °C — faster than oven roasting (25–30 minutes). Parsnips have a high natural sugar content (≈ 12 g/100 g — significantly higher than carrots) and caramelise readily. They should be cut into batons or long wedges, oil-coated and placed in a single layer. Pull temperature: 86–90 °C (187–194 °F) for caramelised, fluffy-interior parsnips. MEATER probe inserted along the long axis of the thickest baton.

## Styckesprofil

Palsternackan är en rotfrukt som i Sverige är som bäst under hösten och vintern, då kylan omvandlar stärkelse till socker och roten blir sötare; den säljs i butik året runt men är billigast på hösten. Roten är vit, fast och har en söt, nötig smak som påminner om morot men är djupare, och den passar därför både i rotmos och som egen rätt. Skär den i klyftor eller stavar och rosta i ugn eller airfryer med olja, salt och gärna honung — kanterna karamelliserar och insidan blir mjuk. Den grova kärnan i stora rötter kan vara träig och ska skäras bort, och palsternackan behöver lika lång tid som moroten eller lite längre.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Air Fryer | `roasted_parsnips-air_fryer.md` | 6 sources (UK, CA, US) - groups B only, 0 numeric |
| Oven Roast | `roasted_parsnips-oven_roast.md` | 4 sources (UK, SE, IN) - groups A/B/D, 4 numeric (consensus opened) |

## Names for this cut in other languages - reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| B | French | panais | 750g, "La recette pour de parfaits panais": ingredient "1 kg de panais"; Marmiton, "Poêlée de panais": ingredient "6 panais" | this cut |
| D | Swedish | palsternacka | Köket.se, "Palsternacka med messmör och citron": ingredient "4 palsternackor, skalade" | this cut |
| D | Danish | pastinak | Madens Verden, "Pastinakker i ovn" and "Hasselback pastinakker": recipe titles name the vegetable | this cut |
| C | Turkish | yabani havuç | Nefis Yemek Tarifleri, "Yabani Havuç Krem Çorbası": ingredient "500 gram yabani havuç"; the page does not define the species | comparator |

**Evidence and caveats.** Every name above comes from a real page fetched with `curl` on 2026-12-29; the URLs are logged in the leaves (`750g.com/la-recette-pour-de-parfaits-panais-r33528.htm`, `marmiton.org/recettes/recette_poelee-de-panais_35717.aspx`, `koket.se/palsternacka-med-messmor-och-citron`, `madensverden.dk/hasselback-pastinakker/`, `nefisyemektarifleri.com/yabani-havuc-krem-corbasi/`). The Turkish row is marked `comparator` because the soup page uses "yabani havuç" without defining it as *Pastinaca sativa*; Turkish "yaban havucu" is the usual word for parsnip, but this page alone does not prove the equivalence, so no group C record relies on it. The French, Swedish and Danish rows are single-vegetable names with no butchery distinction to record.

## Summary

- **Records:** 10 in **2** method leaves - `air_fryer` 6, `oven_roast` 4.
- **Leaves:** 2; `methods:` lists `air_fryer` and `oven_roast`. `cooking_methods_researched: 0` because the method sweep is open.
- **Culinary groups present:** **A, B, D** in the cut file. `air_fryer` covers B only; `oven_roast` covers A, B and D. **Group C is missing from both leaves.**
- **Numeric sources:** 4, all in `oven_roast` (the four cited records state 88–92 °C). The `air_fryer` leaf has 0 numeric sources. Only `oven_roast` opens a `## Temperature consensus`; `air_fryer` stays on the comparator table.
- **Negative searches:** logged in each leaf. The 2026-12-29 pass found no Group C parsnip recipe for either method and no numeric internal temperature for air-fried parsnips.

## Collection status

| Field | Value |
|-------|-------|
| Records | 10 (4 numeric, all `oven_roast`; 6 non-numeric `air_fryer`) |
| Method leaves | 2 (`air_fryer`, `oven_roast`) |
| Culinary groups | cut `[A, B, D]`; `air_fryer` [B]; `oven_roast` [A, B, D] |
| Numeric sources | 4 (`oven_roast` 4); `air_fryer` 0 |
| `cooking_methods_researched` | 0 - method sweep open |
| Leaf warning marker | `air_fryer` carries `ANALYSIS GATE NOT MET`; `oven_roast` carries `CONFORMS TO TOR` with the Group C gap recorded |

## Open gaps

- Group C is missing from the cut and from both leaves. Searches in Turkish, Arabic, Moroccan and Persian terms on 2026-12-29 found no parsnip recipe that qualifies for either leaf; the only Turkish page using "yabani havuç" is a soup (see the language index).
- `air_fryer` has 6 records, all Group B, and 0 numeric sources, so its consensus table stays closed. `oven_roast` has 4 numeric records that all cite the same 88–92 °C range, so the consensus has no observed spread.
- Method sweep is open: `steam` and `pressure_cooker` found no qualifying fetched source; `saute` has two real fetched candidates (French Marmiton poêlée, Swedish Köket palsternacka med messmör) but not a full four-tradition leaf; `grill` and `boil` have no confirmed leaf yet.
