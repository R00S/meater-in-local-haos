<!-- KCE:CUT
type: cut
slug: moose_roast
name: Moose Roast
name_sv: Älgstek
name_da: Elgsteg
category: game
meat: moose
cut_type: Moose
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- braise
- oven_roast
- slow_cooker
- smoker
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
improvement_potential: 1567
cooking_methods_researched: 1
quality_assessed: 2026-10-27
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 8
-->
# Moose Roast — Cut Overview

## Cut profile

The moose roast is taken from the hindquarter — the topside (*innanlår*), silverside or the sirloin tip —
or from the boned shoulder, and it is the whole-muscle cut most Nordic households actually cook, as opposed
to the moose steak. Anatomically the haunch is a set of long, fine-fibred muscles bound by thin silvery
seams rather than the thick collagen sheets of a beef chuck: the animal walks through snow and browse, so the
muscle is well exercised and dark, but the connective tissue is fine and short. The defining property is the
fat: roughly 1–3 % total, almost none of it intermuscular, so a roast has no self-basting layer and loses
moisture faster than any farmed red meat at the same oven setting.

That has two consequences the temperature data bears out. First, every tradition roasts it low (100–160 °C)
and almost every one puts liquid in the pan, because there is no fat to protect the surface. Second, the
target is a steak target, not a braise target: moose haunch has so little collagen that holding it at 88–96 °C
— the treatment a beef short rib needs — would simply dry it to fibre. Nordic sources pull the roast
anywhere between 58 and 70 °C, and the spread is cultural rather than technical.

The bone sits inside the haunch cut of the shoulder; in a boned and rolled topside there is none. Either way
the probe goes in from the thick end, into the centre of the largest muscle, clear of the silvery seam that
divides topside from silverside — that seam reads low and lags the meat around it by several degrees.

## Styckesprofil

Älgsteken tas från bakdelen — innanlår, ytterlår eller ryggbiffen — eller från den urbenta bogen, och den är
den hela muskeldel som de flesta nordiska hushåll faktiskt tillagar. Anatomin är långa, finfibriga muskler
bundna av tunna silverhinnor, inte av de tjocka kollagenplattor som en nötbringa har: djuret går i snö och
betar, så muskeln är välanvänd och mörk, men bindväven är fin. Det avgörande är fettet — 1–3 % och nästan
inget mellan musklerna — så steken har inget självbastande lager och tappar fukt snabbare än något annat rött
kött i samma ugn. Därför rostar alla traditioner lågt (100–160 °C) med vätska i formen, och därför är
måltemperaturen en biffstemperatur och inte en bräseringstemperatur: 58–70 °C beroende på tradition.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Braise | [moose_roast-braise.md](./moose_roast-braise.md) | ✅ 4 sources (Swedish, Norwegian, Canadian, Russian), 2026-10-27 |
| Oven roast | [moose_roast-oven_roast.md](./moose_roast-oven_roast.md) | ✅ 4 sources (German, Swedish, Norwegian, Finnish), 2026-10-27 |
| Slow cooker | [moose_roast-slow_cooker.md](./moose_roast-slow_cooker.md) | ✅ 4 sources (Newfoundland, Canadian, Canadian, US), 2026-12-14 |
| Smoker | [moose_roast-smoker.md](./moose_roast-smoker.md) | ✅ 5 sources (US ×3, Canadian, Swedish), 2026-12-14 — pit 90–275 °F, pull 52–65.5 °C |

## Improvement potential

**1567** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 384 leaves (braise, oven roast, slow cooker and smoker all finished at 96 each), 544
records (4, 4, 4 and 5 per leaf at 32 each), 256 culinary groups (three in the braise leaf, two in the oven roast leaf, one
in the slow cooker leaf, two in the smoker leaf — four North American records and one Swedish), 64 cut temperatures, 32 safe
temperature, 96 cut behaviour (the profile reasons from a 58 °C rose centre to the 70 °C the Norwegian sources call fully
cooked), and 384 leaf certificate rows (96 for each of the four leaves).

### Data state and gaps

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `group_A_absent` | searched-negative | Japanese *shika*, Chinese and Korean cuisines have no moose; *Alces alces* is not eaten in the region | — | none exists |
| `group_C_absent` | searched-negative | no moose tradition in African, Levantine, Persian or Turkish cooking | — | none exists |
| `slow_cooker_written` | **closed 2026-12-14** | girlheartfood.com (high 5–6 h / low 8–10 h), venisonfordinner.com, huntingmagazine.net (195–205 °F inside) and allrecipes.com | — | done: leaf written with four records |
| `stub_leaf:smoker` | **closed 2026-12-14** | five fetched records: bbqhero.com (275 °F, 135 °F pull), thegart.com (200 °F, 150 °F pull), rabiaahsan.com (230–250 °F, 140 → 145 °F), bowhunter.com (275 °F, 125 → 135 °F) and karnivor.se (90–110 °C, 58 °C pull) | — | done: leaf rewritten |
| `recommended_doneness` | recorded | the cut's default is `medium_rare` 54 °C, but **no fetched source pulls below 58 °C** | S | decide whether to move the default to 60–62 °C |
| `well_done_band` | open | Norwegian and German sources name 68–70 °C as fully cooked; the cut file has no `well_done` band for this cut (added 2026-10-27 alongside these leaves) | — | engine can now express what the sources do |

### Improvement priorities

1. **Smoker spread** · the leaf now has five records and two styles: the North American pages smoke at 200–275 °F and pull
   at 52–65.5 °C, mostly relying on a foil carryover, while the Swedish record runs 90–110 °C and pulls at 58 °C with no
   foil at all. Nothing settles which of 52 °C and 65.5 °C is the right medium-rare for this cut.
2. **Unresolved doneness** · the slow cooker leaf now carries the highest figures on the cut (195–205 °F inside, i.e.
   91–96 °C), against 58–70 °C on the oven-roast leaf. Both are recorded; the cut's `medium_rare` default still has no
   fetched source that pulls below 58 °C.
3. Group A and C remain genuinely absent; recorded as searched-negative rather than claimed as walls.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
