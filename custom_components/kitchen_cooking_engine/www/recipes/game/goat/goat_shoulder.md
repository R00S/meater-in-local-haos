<!-- KCE:CUT
type: cut
slug: goat_shoulder
name: Goat Shoulder
name_sv: Getskuldra
name_da: Gedebov
category: game
meat: goat
cut_type: Goat
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: pulled
methods:
- braise
- grill
- oven_roast
- slow_cooker
- sous_vide
doneness:
- name: pulled
  target_c: 93
  target_f: 200
  min_c: 88
  min_f: 190
  max_c: 96
  max_f: 205
  usda_safe: true
  recommended: true
improvement_potential: 1023
cooking_methods_researched: 0 # A method sweep on 2026-12-14 found grill and sous_vide and both now have leaves, but pressure_cooker, smoker and air_fryer were not searched, so the field stays 0.
quality_assessed: 2026-04-26
rest_time_min: 15
rest_time_max: 30
carryover_temp_c: 5
-->
# Goat Shoulder — Cut Overview

## Cut profile

Goat shoulder (Swedish *getskuldra* / *getbog*) is the upper foreleg — heavily worked, dense with collagen and intramuscular fat. Like the lamb shoulder, it is a quintessentially low-and-slow cut: tough beyond chewing if cooked to medium-rare, but transformed by long, wet cooking into fork-tender, gelatin-rich meat that pulls in long strands. Internal temperature is necessary but insufficient: the cut needs time at 88–93 °C internal for 2–3 hours after reaching that temperature. Probe horizontally through the thickest part of the muscle, away from bone or large connective sheets.

## Styckesprofil

Getskuldra är den övre framdelen med skulderbladet, hårt arbetad och rik på kollagen och intramuskulärt fett. Som lammbogen är den för seg att äta som stek till medium-rare men förvandlas av lång, fuktig värme till gaffelmör, gelatinrik mat. Bräsera eller ugnsstek den lågt med vätska i formen tills köttet lättar från benet. Sonden behövs men räcker inte: detaljen kräver tid efter att den nått temperaturen, och sonden sätts i den tjockaste muskeldelen borta från ben och stora bindvävsark.

## Research files by cooking method

| Method | Leaf | Sources | Gate status |
|---|---|---|---|
| Braise | [braise](./goat_shoulder-braise.md) | 6 (Levantine, Swedish, British, Latin American, Moroccan-Jewish, US) | ✅ count + distinct met |
| Grill | [grill](./goat_shoulder-grill.md) | 4 (US, Indian *raan*, British, German) | ✅ count + distinct met |
| Oven roast | [oven_roast](./goat_shoulder-oven_roast.md) | 7 (Caribbean ×1, Jamaican, Indian, Turkish, US ×2, Australasian) | ✅ count + distinct met |
| Slow cooker | [slow_cooker](./goat_shoulder-slow_cooker.md) | 4 (book adaptations of the braise) | ⚠️ distinct row open |
| Sous vide | [sous_vide](./goat_shoulder-sous_vide.md) | 4 (British, Caribbean, Mexican, US) | ✅ count + distinct met |

## Improvement potential

**1023** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less
is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 480 leaves (five leaves at 96 each — all five now carry four or more fetched records),
800 records (6, 7, 4, 4 and 4 per leaf at 32 each), 352 culinary groups (three in the braise leaf, three in the oven roast
leaf, three in the slow cooker leaf, two in the grill leaf — US/British/German and the Indian *raan* — and two in the sous
vide leaf — British/US and Caribbean/Mexican), 64 cut temperatures, 32 safe temperature, 96 cut behaviour (the profile
reasons from a 88–93 °C hold to the medium-rare band the cut would be chewy at), and 480 leaf certificate rows (96 for each
of the five leaves).

What is open, and where the next pass would gain most:

1. `cooking_methods_researched` is still 0 — pressure_cooker, smoker and air_fryer were not searched on 2026-12-14. A
   British kettle-smoker record now exists (KungFuBBQ, 225 °F for 9 hours to 90 °C) and is named on the grill leaf; there is
   no `smoker` leaf for it to live in.
2. **The grill leaf has four records and one number.** Only Our Everyday Life publishes an internal figure (68 °C); the
   other three finish on a bone or fork test. A record that pulls a grill-cooked shoulder at 88–96 °C would close that.
3. The slow cooker leaf's four records are all book adaptations of the braise; no fetched slow-cooker page with a full
   ingredient list and a temperature was found on 2026-12-14, so the leaf's temperatures are still borrowed.
4. No Group A record with a temperature exists on this cut: the Indian *raan* on the grill leaf and the two Indian records
   in the oven roast leaf publish no internal temperature, only a fork or bone test.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
