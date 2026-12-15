<!-- KCE:CUT
type: cut
slug: venison_loin
name: Venison Loin
name_sv: Hjortfilé
name_da: Hjortefilet
category: game
meat: venison
cut_type: Venison
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- oven_roast
- pan_sear
- sous_vide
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
improvement_potential: 2367
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-28
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 4
-->
# Venison Loin — Cut Overview

## Cut profile

Venison loin (also: backstrap, saddle, or haunch steak — depending on country) from roe deer (*Capreolus capreolus*) or red deer (*Cervus elaphus*) is the premium lean cut from the back muscle running alongside the spine. The meat is very lean, deep red-brown, and has a rich, gamey flavour prized throughout European and South Asian cooking. It has negligible fat or connective tissue, which means it cooks quickly and must be pulled early (medium-rare to medium) to avoid drying out. It is structurally comparable to beef tenderloin but with a more pronounced flavour.

Pan-searing 2–3 minutes per side over high heat is the most common technique. Oven-roasting (sear + finish in oven) is used for whole loins and for larger restaurant presentations. Sous vide at 54–57 °C gives excellent control for the medium-rare target. The USDA safe temperature is 63 °C (145 °F); most culinary sources recommend serving below this for optimal texture.

Temperature guide (from Köket.se, Sweden — accessed 2026-04-27):
- Rådjur/hjort ytterfilé & filé: rare 52 °C, medium 57 °C, well done 65 °C
- Stekdetaljer: 55/62/68 °C

## Styckesprofil

Hjortfilén är ryggens möraste del och består av två delar: ytterfilén (*longissimus dorsi*) längs ryggraden och den mindre innerfilén (*psoas major*) på insidan. Sitter båda kvar med ryggraden kallas stycket sadel, och det är den festdetalj som svenska vilthandlare tar bäst betalt för. Köttet är mycket magert, djupt rödbrunt och har en rik, något söt viltsmak som blir bitter om det steks för länge. Pannstekning vid hög värme är den vanligaste metoden i Sverige: 3–4 minuter per sida ger en brynt yta och rosa kärna. Dra filén vid 54 °C, räkna med omkring 4 °C eftervärmning och låt den aldrig gå över 60 °C, då torkar den.

## Research files by cooking method

| Method | Leaf | Records | Culinary groups | Gate status |
|---|---|---|---|---|
| Pan sear | [pan_sear](./venison_loin-pan_sear.md) | 4 | B (British ×3, German) | ✅ count met · ⚠️ distinct row open |
| Oven roast | [oven_roast](./venison_loin-oven_roast.md) | 4 | B (British, Swiss German), A (Indian), D (Swedish) | ✅ count met, distinct met |
| Sous vide | — | — | — | ⬜ leaf not created |

## Improvement potential

**2367** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 192 leaves (pan sear and oven roast, 96 each), 256 records (four in each leaf at 32 each), 128 culinary groups (one in the pan sear leaf, three in the oven roast leaf — A, B and D), 64 cut temperatures, 32 safe temperature, 96 cut behaviour (the profile reasons from a 49 °C rare to the 60 °C drying line), and 192 leaf certificate rows (96 for each leaf).

### What is open

1. **The sous vide leaf does not exist**, although `sous_vide` is in the `methods:` list. It is worth 96 for the leaf plus four records. No bath temperature for venison loin has been fetched on this pass.
2. **The pan sear leaf is single-group.** All four records are Group B. The oven roast leaf now covers A, B and D, so the group row there is closed; the pan sear leaf's is not.
3. `cooking_methods_researched` stays 0 — grill and smoker for the loin were not searched on 2026-12-14.
4. Culinary Group C has no record on either leaf. Venison loin is genuinely uncommon in African, Caribbean and Middle Eastern cooking, and no source in a form the TOR accepts was found.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
