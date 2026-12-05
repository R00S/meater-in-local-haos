<!-- KCE:CUT
type: cut
slug: chicken_burger
name: Chicken Burger
name_sv: Kycklingburgare
name_da: Kyllingeburger
category: poultry
meat: ground_poultry
cut_type: Ground
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: safe
methods:
- air_fryer
- grill
- oven_bake
- pan_fry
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
improvement_potential: 1710
cooking_methods_researched: 1 # Surveyed 2026-12-05 in Swedish, Danish, Turkish, Japanese and English; four methods registered with a leaf each (air_fryer, grill, oven_bake, pan_fry). Deep-frying of a breaded patty is real but is a breaded whole-fillet preparation in the Nordic sources read, not this cut.
quality_assessed: 2026-12-05
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Chicken Burger — Cut Overview

## Cut profile

A chicken burger is minced chicken pressed into a disc: in practice thigh meat, breast meat, or the two
blended, at 3–15 % fat, bound with egg, breadcrumbs, oats, potato starch or cream and seasoned with
whatever the tradition puts in its meatball spice canon. Mincing is what defines the cut. It destroys the
muscle structure that gives a whole cut its gradient, multiplies the surface area, and distributes
surface bacteria through the whole mass — which is why ground poultry is the one chicken preparation with
no pink window at all, and why every leaf in this tree is organised around a safety endpoint rather than
a doneness preference. The second defining fact is water: the mixture is roughly three-quarters water and
very little fat, so heat that drives moisture out faster than the binder can hold it produces a dry,
mealy patty while the centre is still cool. That is why the four methods below differ less in their
temperatures than in how they move heat — contact (pan fry), radiation (grill), a fast dry airstream (air
fryer), or still hot air on every face (oven bake).

**How the mixture behaves at different temperatures**: at 60–65 °C the proteins have set enough to hold
the shape but the centre still looks pink and the patty is at its wettest and most fragile — this is the
state in which a badly timed flip tears it. Through 70–75 °C the myosin and actin have coagulated, the
patty firms, the juices turn from pink to clear and the binder has done all the water-holding it can; the
safety endpoint for ground poultry sits at the top of that band, which is why the band is also the whole
useful cooking window. Above 80 °C the remaining water is driven off and the connective protein shrinks,
the patty contracts and rounds, and the texture goes from firm to chalky — a chicken burger has no fat to
fry itself in once its own moisture is gone, so there is no second chance. Fat content moves the whole
window: a 3 % breast mince is dry at 76 °C, a 15 % thigh mince is still juicy at 80 °C, and that is the
real reason the sources disagree about times while agreeing about the endpoint.

## Styckesprofil

Kycklingburgare är mald kyckling formad till en biff — i praktiken lår, bröst eller en blandning, med
ägg, ströbröd, havregryn, potatismjöl eller grädde som bindemedel. Malningen är det som definierar
detaljen: den slår sönder muskelstrukturen, fördelar bakterierna i hela massan och gör att hela biffen
måste värmas igenom, till skillnad från en hel kycklingfilé där ytan är det som gäller. Färsen består
dessutom till tre fjärdedelar av vatten och har mycket lite fett, så den blir torr så fort värmen driver
ut mer vatten än bindemedlet kan hålla kvar. Därför skiljer sig metoderna mindre i temperatur än i hur
de flyttar värme: kontakt i pannan, strålning på grillen, snabb torr luft i airfryern och stilla varm luft
runt om i ugnen. Livsmedelsverket räknar färs som genomstekt vid 70 °C. Appens måltemperatur för malet fjäderfä är
74 °C enligt USDA:s tabell. Mät alltid i mitten av den tjockaste biffen, från sidan, och lita mer på
termometern än på tiden — ytan kan se färdig ut långt innan kärnan är det.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Pan Fry | `chicken_burger-pan_fry.md` | ✅ 4 sources (SE, AU, TR, JP), all four groups, 0 numeric — consensus not open (2026-12-05) |
| Grill | `chicken_burger-grill.md` | ✅ 4 sources (SE, US, TR, JP), all four groups, 1 numeric at 74 °C — consensus not open (2026-12-05) |
| Air Fryer | `chicken_burger-air_fryer.md` | ✅ 4 sources (JP, DK, TR, US), all four groups, 2 numeric (75 °C held, 74 °C) — consensus not open (2026-12-05) |
| Oven Bake | `chicken_burger-oven_bake.md` | ⚠️ partial — 1 source (TR), **new method 2026-12-05** |

## Method survey (2026-12-05)

Four methods are confirmed with real published recipes for this cut and all four have leaves. `oven_bake`
was discovered in this pass — a Turkish oven-baked chicken köfte at 180 °C on parchment — and registered
with a partial leaf. Rejected after search: **deep-fry** (the Nordic breaded-chicken burger recipes found,
Köket.se and Cervera, bread a whole thigh fillet rather than this cut, and the one ground-chicken
deep-fry source, Turkish *tavuk köftesi* fried in oil, is the same pan method at a higher heat, already
covered by the pan-fry leaf); **steam/poach** (no published recipe for a burger patty, though Japanese
tsukune are boiled before grilling in some sources, which is a preparation step rather than a serving
method); **sous vide** (no credible published recipe for ground poultry patties was found in any of the
five languages searched).

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| D | Swedish | kycklingburgare | Köket.se: "Burgare på kycklingfärs med getost"; ingredient line "400 g kycklingfärs" | this cut |
| D | Swedish | kycklingfärs | Arla: the ingredient of *kycklingsliders*, "små grillade kycklingburgare gjorda på kycklingfärs" | this cut, the mince itself |
| D | Danish | kyllingefrikadeller | Mad for Madelskere: "Saftige og sundere frikadeller af hakket kyllingekød laver i airfryeren" | named comparator, the Danish open-shaped patty of the same mince |
| D | Danish | hakket kylling | Mad for Madelskere ingredient line, 3–7 % fat | this cut, the mince itself |
| C | Turkish | tavuk köftesi | Yemek.com: "Tavuk kıymasından köfte"; 50 g portions, grilled both sides in a pan | this cut, patty form |
| C | Turkish | tavuk kıyması | Yemek.com ingredient line, 750 g | this cut, the mince itself |
| C | Turkish | ızgara tavuk köfte | Sabah: köfte for "ızgara tavanız veya mangalınız" (grill pan or charcoal grill) | this cut, grilled form |
| A | Japanese | 鶏つくね (tsukune) | Delish Kitchen: "鶏ひき肉と玉ねぎで作る"; shaped into 8 patties and pan-glazed | this cut, Japanese patty form |
| A | Japanese | 鶏ひき肉 | Delish Kitchen and ナカシ ingredient line, "ground chicken" | this cut, the mince itself |
| A | Japanese | つくねバーグ | Nadia: a tsukune shaped as a hamburger patty (*バーグ*), grilled over charcoal | this cut, patty form |
| B | English (US) | ground chicken | Salt & Lavender: "1 pound ground chicken"; Always Use Butter: "1 lb ground chicken" | this cut |
| B | English (US) | chicken patty | Always Use Butter: "Chicken Patties in Air Fryer", pressed to ½ inch | this cut |

**Evidence and caveats.** Every row is the source's own wording on a page fetched 2026-12-05 (koket.se,
arla.se, madformadelskere.dk, yemek.com, sabah.com.tr, delishkitchen.tv, oceans-nadia.com,
nakashisama.com, saltandlavender.com, alwaysusebutter.com). The Danish *frikadelle* is recorded as a
*named comparator* rather than as this cut because it is an open, hand-shaped patty served as a dish in
its own right rather than a burger; the mince it is made from, *hakket kylling*, is this cut. The Greek
*μπιφτέκι κοτόπουλου* and the Arabic *كفتة دجاج* were not written into the table: no fetched page in this
pass defined them, and a name without a source is not a name.

## Improvement potential

1710

### Improvement priorities

1. **Finish the oven-bake leaf** — it has one source and no numeric one. A Swedish or Danish oven-baked
   ground-chicken patty and a UK or US baked patty would close both the diversity and the count.
2. **Open a consensus somewhere.** Every leaf has four sources and every leaf is short of the three
   numeric sources the analysis gate needs; the whole cut currently holds three numbers (74 °C twice,
   75 °C held once). A fourth numeric source in any leaf is the single highest-value addition.
3. **Groups A and C now appear in every finished leaf**, which was the cut's largest documented gap
   before this pass; keep that when adding sources rather than replacing one tradition with another.
4. **Deep-fry and steam remain unregistered** on purpose. If a real ground-chicken deep-fry recipe is
   found (a breaded minced patty, not a breaded fillet), it needs its own method and leaf.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
