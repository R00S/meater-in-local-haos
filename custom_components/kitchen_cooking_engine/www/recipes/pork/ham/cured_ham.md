<!-- KCE:CUT
type: cut
slug: cured_ham
name: Cured Ham (Pre-cooked)
name_sv: Rökt skinka
name_da: Saltet, forkogt skinke
category: pork
meat: pig
cut_type: Ham
usda_safe_c: 60
usda_safe_f: 140
recommended_doneness: heated_through
methods:
- oven_roast
- smoker
- slow_cooker
doneness:
- name: heated_through
  target_c: 60
  target_f: 140
  min_c: 57
  min_f: 135
  max_c: 63
  max_f: 145
  usda_safe: true
  recommended: true
improvement_potential: 1919
cooking_methods_researched: 1 # Survey completed 2026-10-26 on fetched pages. Declared + leafed: oven_roast (rewritten, 4 sources) and smoker (stub replaced, 3 sources, newly registered in the cut file). Queued leads (need full recipe text before declaring): slow_cooker (Spend With Pennies' crock-pot ham was fetched but its card did not render — glaze quantities missing; Kawaling Pinoy links to its own slow-cooker pineapple ham, unfetched), boil/poach as a standalone method (the Danish record boils a smoked ham 35-40 min before glazing and the Filipino record poaches 50-60 min — both are currently recorded inside the oven_roast leaf as first stages rather than as a separate leaf), grill (no fetched record), air_fryer (ham steaks only — a different cut form). Documented searched-negative 2026-10-26: Culinary Group C — a Caribbean Christmas ham search returned only thisbagogirl.com, whose recipe bakes an UNCURED fresh ham to 145 F (a different product), so it is not counted; cookingwithria.com (Trinidad) was fetched and its recipe body did not render.
quality_assessed: 2026-10-26
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Cured Ham (Pre-cooked) — Cut Overview

## Cut profile

A cured ham is the pig's **hind leg** — the group of muscles around the femur (principally the
*biceps femoris*, *semitendinosus* and *semimembranosus*), left whole, cured in brine or dry salt,
usually smoked, and sold with the **rind and a layer of subcutaneous fat** still on. The curing
draws water out, partly denatures the proteins, and the ham is **already cooked and safe** before
it reaches the kitchen. In the spiral-sliced form that dominates the English-language corpus, the
leg is cut in one continuous spiral, so it is both a whole joint and a stack of slices.

That combination — already cooked, bone-in, rind-on, pre-sliced — makes this the only cut in the
project where the probe confirms a **reheat** rather than doneness. The three leaves converge on
**140 °F (60 °C)**: two oven records, two smoker records, three slow-cooker records and the
Napoleon smoker record give it directly, and a fourth slow-cooker card prints **145 °F (63 °C)**
while its own FAQ says 140 °F. The outlier is Smoking-Meat's **120 °F (49 °C)**, pulled because
the ham is already cooked and the cook is judging crisp edges. The difference matters in the
mouth: at **49 °C** the centre is barely warm; at **60 °C** it is thoroughly hot and juicy; at
**63 °C** the lean edges begin to tighten and dry. Carryover is small but deliberate — one US
source pulls at 135 °F to land at 140 °F — and rests are 10–20 minutes.

The rind and fat layer are the method's working parts. They insulate the meat from oven or smoker
air, hold the diamond scoring that lets a glaze reach the surface, and are what whole cloves are
pressed into. A ham with the fat trimmed behaves like a lean roast and dries at the edges. The
slow-cooker leaf adds a third mechanic: a sweet liquid in a closed pot bastes the spiral from
below and keeps the slices moist for hours.

**Cut-form caution.** Two records in the corpus concern hams that are not this cut: a Caribbean
Christmas ham baked from an **uncured** fresh leg to 145 °F, and ham *steaks*. Neither is used as
evidence here. This hub covers the cured, pre-cooked, rind-on joint.

### Per-method temperature application (researched 2026-10-26)

| Method | Leaf | Counted sources | Observed numerical evidence | Applied target | Gate status |
|---|---|---|---|---|---|
| Oven roast | [oven_roast](./cured_ham-oven_roast.md) | 4 (DK, US ×2, PH) | **140 °F** ×3; pull 135 °F → 140 °F; 1 source publishes none | 60 °C / 140 °F | ✅ count + distinct met |
| Smoker | [smoker](./cured_ham-smoker.md) | 4 (US ×3, CA) | **140 °F** ×3; **120 °F** finish (already-cooked argument) | 60 °C / 140 °F | ✅ count; distinct open (2 traditions) |
| Slow cooker | [slow_cooker](./cured_ham-slow_cooker.md) | 4 (US ×4) | **140 °F** ×3; **145 °F** card vs 140 °F FAQ | 60 °C / 140 °F | ⚠️ count met; distinct open (Group B only) |

## Styckesprofil

Rökt skinka är grisens bakben som saltats och rökts, och den är oftast färdigkokt när den köps — i svensk butik som hel julskinka eller som skivad påläggsskinka. Eftersom den redan är tillagad handlar värmningen om att få den genomvarm utan att torka ut den. Värm den långsamt i ugn under folie, i rökare med låg värme eller i långsamkokare med söt vätska. Sond i den tjockaste delen, borta från benet. Vid 49 °C är mitten knappt varm; vid 60 °C är skinkan genomvarm och saftig, och vid 63 °C har de magra kanterna börjat torka. Glasyr eller griljering läggs på mot slutet, och en kort grillning ger yta utan att höja innertemperaturen nämnvärt.

## Research files by cooking method

- [Oven Roast](./cured_ham-oven_roast.md) — 4 sources (Denmark, US ×2, Philippines); ✅ count + distinct met; covers Groups A, B and D
- [Smoker](./cured_ham-smoker.md) — 4 sources (US ×3, Canada); ✅ count met, distinct open; carries the 140 °F vs 120 °F divergence
- [Slow Cooker](./cured_ham-slow_cooker.md) — 4 sources (US ×4); ✅ count met, distinct open; 140 °F consensus with one 145 °F card

## Improvement potential

Improvement potential measured **1919** on 2026-12-15 under the current potential scale. The cut has three finished method leaves — oven roast, smoker and slow cooker — with **12 source records** across **5 culinary-group placements** (oven A/B/D, smoker B, slow cooker B). All three leaves meet the four-record floor. The remaining gaps keep the improvement potential below the top of the scale: Culinary Group C is still absent from the whole cut, there is no Group A record on the moist-heat methods, and `cooking_methods_researched` stays 0 because boil/poach and grill have not been leafed.

### Integrity work recorded this pass

The oven-roast leaf it replaces had given **all three of its sources the same 70–75 °C pull** and
had inserted "MEATER probe" steps into recipes that contain none — a Danish glazed ham whose page
publishes no internal temperature and judges the ham by the colour of its glaze, and two Chefkoch
pages that now return **403** (re-checked 2026-10-26). Those records are retracted; the Danish
recipe is kept but rewritten from the live page, and the two Chefkoch records are gone. The
smoker leaf was a literal stub — no profile, no sources, no analysis — yet the cut's
`cooking_data.py` entry listed only `oven_roast`, so the stub had never been reachable. It is now
a real leaf and the method is registered.

**Registry bug fixed this pass:** `cooking_data.py` gave this cut `recommended_doneness="well_done"`,
a band the cut does not define (its only range is `heated_through`, 57–63 °C). It now reads
`heated_through`, matching both the recipe hub and the fetched corpus.

### Improvement priorities

1. Culinary Group C: a real cured-ham record from a Caribbean, African, Levantine or Persian tradition. Trinidad is the obvious route and cookingwithria.com's page exists but did not render — a mirror or a different Trinidadian/Jamaican recipe would clear it.
2. Distinct-tradition depth on the smoker and slow-cooker leaves: one UK/European record on each would close the distinct-tradition gate (Canadian Napoleon already gives the smoker two traditions).
3. Add a fourth method leaf: `boil`/poach is the cheapest because the Danish oven record and the Filipino oven record already contain full boil/poach stages; the smoker leaf could also support a `grill` variant.
4. The 120 °F finish in smoking-meat.com should be revisited if this cut ever gets a pasteurisation-style doneness pass — it is a legitimate reheat temperature for an already-cooked ham but sits well below the registry's floor.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
