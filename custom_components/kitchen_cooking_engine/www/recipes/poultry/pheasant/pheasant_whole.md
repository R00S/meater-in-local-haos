<!-- KCE:CUT
type: cut
slug: pheasant_whole
name: Whole Pheasant
name_sv: Hel fasan
name_da: Hel fasan
category: poultry
meat: pheasant
cut_type: Pheasant
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- braise
- grill
- oven_roast
- poach
- smoker
- sous_vide
doneness:
- name: medium
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: false
- name: medium_well
  target_c: 68
  target_f: 155
  min_c: 66
  min_f: 150
  max_c: 71
  max_f: 160
  usda_safe: false
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 78
  max_f: 172
  usda_safe: true
  recommended: true
- name: well_done
  target_c: 80
  target_f: 176
  min_c: 78
  min_f: 172
  max_c: 86
  max_f: 187
  usda_safe: true
cooking_methods_researched: 1 # Surveyed 2026-12-04, 2026-12-06 and again 2026-12-06 in English, German, Austrian, Swedish, Danish, French, Italian, Greek, Czech, Hungarian, Finnish and Japanese. Leaves: braise, oven_roast, smoker, grill, poach and sous_vide. Pan sear belongs to the breast cut and confit to pheasant_leg, which was split out of this one. Searched and not registered: steam (no published whole-bird recipe found in any language), slow_cooker (four American crockpot recipes found, all one tradition, so no leaf can meet the diversity rule), pressure_cooker (the French cocotte-minute pages give a time only and the American page joints the bird first) and charcoal_grill (no whole-bird source with its own coal schedule). Third pass, 2026-12-06: Hungarian (fácánleves, füstölt egész fácán), French (faisan au pot), Russian (фазан на мангале), Polish, Czech and Turkish (sülün) added to the survey; poach gained the French pot-au-feu and the Hungarian broth, smoker gained a German whole-bird smoke and lost its duplicate American entry. Fourth pass, 2026-12-23: all six leaves rebuilt in the current format; new whole-bird records added for braise (Chinese, Group A), grill (Russian, Group D) and oven_roast (Czech and Turkish, Groups D and C); sous_vide stays a two-source partial. Searched and not registered: air_fryer, boil, charcoal_grill, cure, deep_fry, oven_bake, oven_broil, pressure_cooker, salt_bake, saute, simmer, slow_cooker, steam, stir_fry, whole_roast.
quality_assessed: 2026-12-23
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 3
culinary_groups: [A, B, C, D]
-->
# Whole Pheasant — Cut Overview

## Cut profile

A whole pheasant is a 0.8–1.5 kg bird with two incompatible halves: a small, lean breast that is done
at 63–70 °C, and legs and thighs wrapped in collagen and tendons that are only pleasant at 80 °C or
after a long braise. No single oven temperature solves that, and every tradition in this file answers
it differently — bacon over the breast, a brine, a pot with a lid, or taking the bird apart and cooking
each half its own way.

The bird also has less fat under the skin than a chicken, so it dries faster, and its skin tears more
easily. Swedish and British sources add fat on the outside (butter inside the cavity, bacon or pancetta
over the breast, basting); French sources braise it with cabbage and cream; Danish sources pot-roast it
with bacon and finish the sauce with cream and redcurrant jelly; American sources brine it for hours
and roast it hot. Age matters too: an old cock bird needs hanging and long cooking, a pen-reared hen is
mild and cooks in half an hour.

## Styckesprofil

En hel fasan är en fågel på 0,8–1,5 kilo med två oförenliga halvor: ett litet, magert bröst som är
klart vid 63–70 grader, och lår och klubbor som är inbäddade i bindväv och senor och bara blir trevliga
vid 80 grader eller efter en lång brässering. Ingen ugnstemperatur löser det, och varje tradition i den
här filen svarar olika — bacon över bröstet, en lag, en gryta med lock, eller att man delar fågeln och
tillagar varje halva för sig.

Fågeln har också mindre fett under skinnet än en kyckling, så den torkar snabbare, och skinnet
spricker lättare. Svenska och brittiska källor lägger till fett på utsidan — smör i håligheten, bacon
eller pancetta över bröstet, ösning — franska källor bräserar den med kål och grädde, danska källor
grytsteker den med bacon och avslutar såsen med grädde och ribsgelé, och amerikanska källor lagar den i
saltlag i timmar och steker den sedan hett. Åldern spelar roll: en gammal tupp behöver hängning och lång
tillagning, en uppfödd höna är mild och klar på en halvtimme.

## Behaviour across temperatures

| Core temperature | What the bird does |
|---|---|
| 60–65 °C breast | Pink and juicy; the legs at this point are still tough and slightly bloody at the bone. British sources give 63 °C for a cock breast and 60 °C for a hen. |
| 70 °C breast | White through, still moist if rested. Swedish Tasteline pulls here. |
| 68–71 °C thigh | Hank Shaw's target for a brined roast: "about 155 to 160 °F", juices running clear. |
| 74 °C breast | USDA's safe minimum for game birds; the breast is dry at the thin end. |
| 80–82 °C leg | Where the leg collagen finally gives — BBC Food asks for 80–82 °C in the leg of a roasted bird, and confit and braises reach it by time rather than by oven. |

## Temperature evidence — the consensus gate is not met

This is not a `## Temperature consensus` table: no source in any of the six leaves states both a
pull temperature and a numeric final serving temperature, so the analysis gate in
`RECIPE_ANALYSIS_TOR.md` is not met and the table below records what the sources actually say.

| Source | Country | Figure | Method |
|---|---|---|---|
| BBC Food, roast pheasant | UK | breast 63 °C cock / 60 °C hen; leg 80–82 °C | 190 °C roast |
| Hank Shaw, roast | US | thigh 68–71 °C | Brined, 260 → 175 °C roast |
| Eduard Láska, roast | CZ | thigh 74 °C | 180 °C roast under foil, then uncovered |
| OÖ Landesjagdverband, grilled | AT | breast 60 °C, a stated maximum | indirect grill, finished in foil |
| FIRE&FOOD, grilled | DE | core 72 °C | 160 °C indirect, beer-can stand |
| Project Upland, smoked | US | breast 160 °F; legs 180–190 °F | 180 → 275 °F smoker |
| Bradley Smoker Europe, smoked | DE | core 72 °C | cold smoke 3 h, then 160 °C |
| Waldemar Thomas, roast | DE | no figure; fixed 10 + 10 + 20 minutes | 220 °C roast |
| Martina Willmann, roast | AT | no figure; about 45 minutes | 200 °C roast |
| vardar, roast | TR | no figure; 45 minutes | 190 °C oven after browning |
| 大廚網 (dachu.co), red-braised | CN | no figure; simmer until tender | clay pot, low heat |
| мисс, grilled | RU | no figure; about 20 minutes | burnt-down coals, butterflied bird |
| Danish pot-roast sources (Madens Verden, Arla) | DK | no figure; time and "slightly pink is ideal" | Pot roast, cream |
| USDA FSIS | US | 74 °C | Safety minimum |

The sources agree that the breast is served in the 60s and the legs either pushed past 80 °C or
braised separately; the new Czech record probes the thigh to 74 °C, the cut's own safe floor, and the
new Chinese, Turkish and Russian records give a time or a texture cue only. That is the documented
structural conflict of the cut, not a range to average; the app recommends the 74 °C safe band for
the breast.

## Safety

USDA treats game birds as poultry: 74 °C measured in the innermost part of the thigh and wing and the
thickest part of the breast. The Danish and Swedish pot-roast sources give no figure at all, and the
British ones give figures below the American minimum, which is a documented disagreement rather than a
recommendation to undercook.

## Prominent recipes

### Roast pheasant and bread sauce (BBC Food, UK)
**Source**: BBC Food; https://www.bbc.co.uk/food/recipes/roast_pheasant_and_bread_70943 (fetched 2026-12-04) · **Serves** 4
2 pheasants coloured on the leg sides 3–5 minutes and on the breast 2–3 minutes in oil and butter,
then roasted at 190 °C for 30 minutes, turning halfway. **Breast 63 °C for a cock and 60 °C for a hen;
leg 80–82 °C.** Served with bread sauce.

### Brined roast pheasant with sage, pancetta and Marsala (delicious., UK)
**Source**: delicious. magazine; https://www.deliciousmagazine.co.uk/recipes/brined-roast-pheasant-with-sage-pancetta-and-marsala-gravy (fetched 2026-12-04) · **Serves** 4
2 birds brined 6 hours in salt, sugar, juniper and bay, stuffed with butter and sage, roasted 15
minutes at 240 °C then 15 minutes at 200 °C with pancetta laid over the breasts, **to 65 °C in the
breast**; finished with a Marsala gravy.

### Simple roast pheasant, 8-hour brine (Hank Shaw, US)
**Source**: honest-food.net; https://honest-food.net/roast-pheasant-recipe (fetched 2026-12-04) · **Serves** 6
2 birds brined 4–8 hours, dried in the fridge, roasted 15 minutes at 260 °C and then 30–45 minutes at
175 °C, **to a thigh temperature of about 68–71 °C** with clear juices; rested 10–15 minutes.

### Ausgelöster Fasan vom Grill (Rupert J. Pferzinger / OÖ Landesjagdverband, Austria)
**Source**: OÖ Landesjagdverband; https://www.ooeljv.at/home/rund-um-die-jagd/wildbret-rezepte/rezepte-von-fasan-rebhuhn/ausgeloester-fasan-vom-grill (fetched 2026-12-06) · **Serves** 4
Boned like a chicken, brined one hour (60 g salt and 30 g sugar per litre), seared hard and finished
wrapped in foil over indirect heat with thyme, garlic and butter, to a core the source caps at
**60 °C**; legs sliced thin, breasts halved lengthways.

### Grydestegt fasan med bacon og vildtsovs (Madens Verden, Denmark)
**Source**: Madens Verden; https://madensverden.dk/grydestegt-fasan/ (fetched 2026-12-04) · **Serves** 4
2 birds filled with parsley butter, wrapped in bacon and browned, then simmered covered about an hour
with port, stock, onion, parsley root and thyme; the sauce is finished with redcurrant jelly, cream and
a little apple vinegar.

## Names for this cut in other languages

| Language | Term | Source |
|---|---|---|
| German | Fasan im Ganzen | Wald-Gut — "Fasan im Ganzen pro Stück"; https://wald-gut.at/fasan |
| Danish | hel fugl; "Fasan plukket" (whole, plucked) | Alt om Jagt — "Fasan kan tilberedes som hel fugl, som bryst eller med lårene"; https://altomjagt.dk/opskrifter-og-tilberedning/fasan-opskrift-efteraar-laekker |
| French | faisan entier | Avigros — "son faisan entier ou en découpe"; https://www.avigros.fr/details-le+faisan-109 |
| Greek | φασιανός; *fasianos sti skhara* (φασιανός στη σχάρα), grilled pheasant | Greek Boston — "Greek Grilled Pheasant (Fasianos sti Skhara)"; https://www.greekboston.com/food/grilled-pheasant-recipe |
| Swedish | helstekt fylld fasan (whole, stuffed) | slimminge.eu — "Helstekt fylld Fasan"; http://www.slimminge.eu/jakt/recept/r_fasan1.html |
| Japanese | キジ (kiji), 雉肉 (kijiniku) — the bird and its meat | note.com, けもの道の狩猟ノート — "キジ肉の和風レシピ" and "キジ鍋"; https://note.com/kemono_hunters/n/nb91f720db1d9 |
| Chinese | 野雞 (traditional; 野鸡 simplified) — wild pheasant; the braised dish 紅扒野雞 | 大廚網 (dachu.co) — "紅扒野雞"; https://zh.dachu.co/recipe/79299 |
| Turkish | sülün — pheasant; the dish sülün fırında (pheasant in the oven) | Lezzetler.com (vardar) — "Sülün Fırında"; https://lezzetler.com/sulun-firinda-tarif-12283 |
| Russian | фазан — pheasant; фазан на гриле (grilled pheasant) | Povarenok.ru (мисс) — "Фазан на гриле"; https://www.povarenok.ru/recipes/show/140948 |

The exact Danish retail string "hel fasan" was **not** verified; the sources say "hel fugl" and
"Fasan plukket", so those are what is recorded. That Danish reference is also weaker than it looks:
Alt om Jagt discloses that its texts are largely written with AI, so it is used here only as a
statement of the Danish wording and never as a recipe source.

## Research files by cooking method

| Method | Leaf | Records | Traditions | Groups | Numeric sources | Status |
|--------|------|---------|------------|--------|-----------------|--------|
| Braise | [Braise](./pheasant_whole-braise.md) | 5 | DK, UK, FR, IT, CN | A, B, D | 0 | complete |
| Grill | [Grill](./pheasant_whole-grill.md) | 5 | AT, DE, US, GR, RU | B, D | 0 | complete |
| Oven Roast | [Oven Roast](./pheasant_whole-oven_roast.md) | 6 | UK, US, DE, AT, CZ, TR | B, C, D | 0 | complete |
| Poach | [Poach](./pheasant_whole-poach.md) | 4 | UK, US, FR, HU | B, D | 0 | complete |
| Smoker | [Smoker](./pheasant_whole-smoker.md) | 5 | US, UK, SE, AT, DE | B, D | 0 | complete |
| Sous Vide | [Sous Vide](./pheasant_whole-sous_vide.md) | 2 | US, DE | B | 0 | PARTIAL — below the 4-record floor |

Searched and not registered as methods (15, 2026-12-06 and again 2026-12-23): `air_fryer` (no
whole-bird recipe; a whole bird does not fit domestic air-fryer baskets), `boil` (no whole-bird boiled
pheasant recipe; the liquid whole-bird cooks are in `poach` and `braise`), `charcoal_grill` (no
whole-bird source publishes its own coal schedule; ember and indirect heat are in `grill`), `cure`
(smoking brines live in `smoker`; no cured whole-pheasant dish as its own method found), `deep_fry`
(no whole-bird recipe in any language searched; fried pheasant is a breast-cut method), `oven_bake`
(no whole-bird bake distinct from `oven_roast` found), `oven_broil` (no whole-bird broil recipe
published; radiant heat on the whole bird is in `grill`), `pressure_cooker` (the French
cocotte-minute pages give a time only and the American page joints the bird first), `salt_bake` (no
whole-bird recipe found), `saute` (a whole bird cannot be sautéed; pan-searing belongs to
`pheasant_breast`), `simmer` (covered by `poach` and `braise`), `slow_cooker` (four American crockpot
recipes, one tradition only), `steam` (no published whole-bird recipe in any language), `stir_fry`
(whole-bird stir-fries are simmer-then-shred hybrids such as Hunan Dong'an pheasant; stir-fried
pheasant belongs to `pheasant_breast`), `whole_roast` (this cut's whole-bird roast is `oven_roast`).

## Open gaps

### State of the cut — 2026-12-23 (fourth pass)

Six leaves, six methods, and `methods:` still equals the leaves exactly. This pass rebuilt all six
leaves in the current format, added one `**Tradition**` line to every HEAD record, added the
`culinary_groups` field to the cut and the leaves, and added four new whole-bird records:

1. `braise` gained its first Group A source, the Chinese red-braised 紅扒野雞 (大廚網 / dachu.co) —
   five records, Groups A ×1, B ×3, D ×1. Group C is still empty.
2. `grill` gained its first Group D source, the Russian butterflied charcoal grill (Povarenok.ru) —
   five records, Groups B ×4, D ×1. Groups A and C are still empty.
3. `oven_roast` reached its six-record ceiling with a Czech roast (Eduard Láska, Receptovna.cz) that
   probes the thigh to 74 °C — its first Group D record and its first figure inside the cut's safe
   band — and a Turkish oven roast (vardar, Lezzetler.com), its first Group C record. Groups B ×4,
   C ×1, D ×1; Group A is still empty.
4. `poach` (UK, US, FR, HU), `smoker` (US, UK, SE, AT, DE) and `sous_vide` (US, DE) received no new
   record this pass; their in-language searches are logged in each leaf.

Still open, as search results rather than assertions:

1. **`sous_vide` remains the only partial leaf**: two whole-bird sources where the floor is four.
   The 2026-12-23 search found one new whole-bird page (keepitsimpleannasue.com, US home blog), but it
   duplicates the US tradition, and the other whole-bird lead (sousvidemagazine.com's *Pheasant
   A L'Orange*) removes the breasts and legs and bags them separately.
2. **Groups A and C are still empty in `grill`, `poach` and `smoker`**, Group C is empty in `braise`,
   and Group A is empty in `oven_roast` and `sous_vide`. In-language searches in Chinese, Japanese,
   Korean, Turkish, Russian, Polish, Czech and English were logged in each leaf; the absence is
   unproven, not proven negative.
3. **No leaf meets the consensus gate**: no source states both a pull temperature and a numeric
   serving temperature, so no `## Temperature consensus` is opened. The measured meat figures the cut
   holds are pull/core figures: 60 °C (grill r1), 72 °C (grill r2), 63/60 °C breast and 80–82 °C leg
   (oven_roast r1), 68–71 °C thigh (oven_roast r2), 74 °C thigh (oven_roast r5), 160 °F breast and
   180–190 °F legs (smoker r1) and 72 °C (smoker r5), plus two bath figures (sous_vide r1 and r2). Six
   records print a meat figure below the 74 °C safe floor and are flagged in their leaves (grill r1
   and r2, oven_roast r1 and r2, smoker r1 and r5).
4. **No new method leaf qualified**, and 15 methods are logged as honest negatives in the
   Research-files section above.
5. **Leads logged and not counted (2026-12-23):** povar.ru's Russian whole roast (Group D, no meat
   figure; `oven_roast` had already reached its six-record ceiling), keepitsimpleannasue.com and
   sousvidemagazine.com (`sous_vide`), bradleysmokers.pl's Polish translation of the Bradley Smoker
   whole-bird smoke (it repeats the brand and recipe behind smoker record 5), as well as the rejected
   or non-whole-bird pages listed in each leaf's search log.

### Cross-cut URL overlaps

Two record URLs are shared with other cuts and are declared here: `grill` record 1 (ooeljv.at) is also
`pheasant_breast-grill.md` record 1, and `oven_roast` record 3 (frankfurt-tipp.de) is also cited in
`pheasant_leg.md`. The four URLs added on 2026-12-23 (dachu.co, povarenok.ru, receptovna.cz and
lezzetler.com) were checked tree-wide in `recipes/` and appear in no other file.
