<!-- KCE:CUT
type: cut
slug: pork_liver
name: Pork Liver
name_sv: Grislever
name_da: Svinelever
category: pork
meat: pig
cut_type: Other / Offal
usda_safe_c: 71
usda_safe_f: 160
recommended_doneness: well_done
methods:
- pan_fry
- pan_sear
- braise
- oven_bake
doneness:
- name: well_done
  target_c: 71
  target_f: 160
  min_c: 68
  min_f: 155
  max_c: 77
  max_f: 170
  usda_safe: true
  recommended: true
improvement_potential: 1343
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-27
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Pork Liver — Cut Overview

## Cut profile

Pork liver is a large, bilobed organ weighing 1–1.5 kg whole, commonly sold pre-sliced into 6–12 mm portions. It is milder, slightly sweeter and more delicate than beef liver — a paler chestnut-brown with finer-grained structure and a thinner capsule. The lower iron intensity means it tolerates assertive aromatics (onion, sage, juniper, allspice, capers, paprika, vinegar) well. Because it contains almost no connective tissue or intramuscular fat, it cooks by direct heat applied to its surfaces: a hard sear develops a browned exterior while the centre stays as moist as the chosen doneness allows. Overcooking above **75 °C (167 °F)** produces a dry, grainy, strongly mineral result. The traditional European preparation — a brief milk soak to mellow the iron, a dusting of flour, a sear in fat — appears across French, Italian, British and Scandinavian traditions.

The four leaves now cover four methods. The two original book-based leaves (pan fry and pan sear) pull at **56–66 °C (133–151 °F)** for a pink centre and each gained a fifth, fetched record: a Chinese poach-then-stir-fry recipe for pan fry and a Cuban pan-fried recipe finished covered off the heat for pan sear. Both fetched records publish no internal temperature and rely on colour and time. The new braise leaf covers British, Italian, East Indian and Danish recipes with **40 minutes to 2 hours** covered and no numeric endpoints. The new oven-bake leaf covers Swedish, Danish and French pâté and leverpostej recipes, and here the sources do publish core temperatures: **70 °C (158 °F)** in Sweden, **75 °C (167 °F)** in France and one Danish recipe, and **80–90 °C (176–194 °F)** in a second Danish recipe. At **60–65 °C** the centre is pink and soft; at **71 °C (160 °F)** it is firm and meets the registry's `well_done` target; at **75–77 °C** it turns dry and crumbly. Carryover in thin slices is 1–2 °C, so pull early if a pink centre is wanted.

**Relationship to `liver_pork` entry**: both this slug (`pork_liver`) and `liver_pork` represent the same anatomical cut. The `liver_pork` slug carries its own four leaves built from separately fetched records for the pan and braise methods.

## Styckesprofil

Grislever är ett tvålovat organ som säljs helt eller färdigskuret i tunna skivor. Den är ljusare och sötare än nötlever, med finare cellstruktur och tunnare hölje, och den låga järnhalten gör att den klarar kraftiga kryddor som lök, salvia, enbär, kapris och paprika. Levern har varken fett eller bindväv, så den tillagas av ytvärme: snabb bryning som ger färg medan mitten förblir mjuk. Den klassiska metoden — kort mjölkbad, vänd i mjöl, bryn i fett — gäller i svensk husmanskost likaväl som i fransk och italiensk. Fyra metoder finns nu: pannstek och plancha där de bokbaserade källorna tar ut vid 56–66 °C, bräsering i 40 minuter till 2 timmar, och ugnsbakad pastej där källorna anger 70 °C, 75 °C och i ett danskt recept 80–90 °C. Vid 60–65 °C är mitten rosa och mjuk; vid 71 °C är den fast; vid 75–77 °C blir den torr och grynig. Eftervärmen i tunna skivor är bara 1–2 °C.

## Research files by cooking method

- [Pan Fry](./pork_liver-pan_fry.md) — 5 records (4 book, 1 fetched Chinese Group A); Groups A, B, D
- [Pan Sear](./pork_liver-pan_sear.md) — 5 records (4 book, 1 fetched Cuban Group C); Groups B, C, D
- [Braise](./pork_liver-braise.md) — 4 fetched sources (Groups A, B, D); Group C missing
- [Oven Bake](./pork_liver-oven_bake.md) — 4 fetched pâté sources (Groups B, D); core temperatures 70–90 °C

## Improvement potential

Improvement potential measured **1343** on 2026-12-15 under the current potential scale. The cut has four finished method leaves — pan fry, pan sear, braise and oven bake — with **18 source records** (10 book-inspired records in the two original leaves plus 8 fetched records) across **11 culinary-group placements** (pan fry A/B/D, pan sear B/C/D, braise A/B/D, oven bake B/D). All four leaves meet the four-record floor. The gaps are Group C on braise, Groups A and C on oven bake, the absence of numeric internal temperatures in the pan and braise records, and the fact that the original pan leaves rely on book-inspired records rather than fetched pages for four of their five entries each. `cooking_methods_researched` remains 0 because grill and separate stir-fry leaves have not been surveyed.

### Improvement priorities

1. Group C on braise and Groups A/C on oven bake — add one fetched source each to close the group matrix.
2. Replace or supplement the book-inspired pan records with fetched, citable recipes that publish temperatures; the two newly added fetched records (Chinese and Cuban) are time-and-colour only.
3. Survey remaining methods — grilled liver slices, separate stir-fry leaf, confit/terrine variants — then set `cooking_methods_researched: 1` once complete.
4. Keep cross-references to the sibling `liver_pork` leaves so the duplicate cut does not drift: both describe the same organ and should not silently duplicate sources.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
