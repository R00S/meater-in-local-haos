<!-- KCE:CUT_METHOD
type: cut_method
slug: roe_deer_haunch
method: smoker
name: Roe Deer Haunch × Smoker
category: game
meat: roe_deer
cut_type: Roe Deer
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 3
-->
# Roe Deer Haunch × Smoker — Recipe Temperature Research

## Tree position

| Field | Value |
|-------|-------|
| Category | `game` |
| Cut type folder | `roe_deer/` |
| Cut slug | `roe_deer_haunch` |
| Method slug | `smoker` |
| File | `roe_deer_haunch-smoker.md` |
| Full path | `custom_components/kitchen_cooking_engine/www/recipes/game/roe_deer/roe_deer_haunch-smoker.md` |

## Cut profile

Smoking a roe deer haunch is grilling with the fire pushed to one side and a handful of wood on top
of the charcoal: the leg cooks in 110–120 °C of air that carries smoke, for hours rather than
minutes, and comes off with a dark, dry surface and a pink centre. It is the gentlest of the fire
methods for this cut and the one that suits it least obviously, because the leg is thin-skinned and
almost fatless — there is very little subcutaneous fat for the smoke to settle into, so the flavour
lands on the surface rather than in the meat. Both sources here deal with that the same way: a wet
marinade or paste first, mild wood (fruit, beech, alder, cherry) rather than the hickory and mesquite
that would swamp a small animal, and a probe in the thickest part the whole time, because a smoker
holds its temperature too steadily to tell the cook anything by feel.

## Styckesprofil

Att röka en rådjursstek är att grilla med elden skjuten åt sidan och en näve ved ovanpå kolet:
steken går i 110–120 graders luft som bär rök, i timmar snarare än minuter, och tas av med mörk, torr
yta och rosa kärna. Det är den mildaste av eldmetoderna för den här detaljen och den som passar den
minst självklart, eftersom benet har tunt skinn och nästan inget fett — det finns mycket lite
underhudsfett som röken kan sätta sig i, så smaken hamnar på ytan i stället för i köttet. Båda
källorna här löser det likadant: en blöt marinad eller pasta först, mild ved (frukt, bok, al, körsbär)
i stället för hickory och mesquite som skulle dränka ett litet djur, och termometern i den tjockaste
delen hela tiden, eftersom en smoker håller värmen så stadigt att känslan inte säger kocken något.

## Source recipes

### 1. JÄGER-Redaktion (Pauline von Hardenberg) — Keule vom Reh aus dem Smoker (German)
**Inspired by**: JÄGER-Redaktion, "Keule vom Frischling aus dem Smoker", Jäger-Magazin; https://www.jaegermagazin.de/jaeger-praxis/wildrezepte/keule-vom-frischling-aus-dem-smoker (fetched 2026-12-06, HTTP 200, all four pages read)
**Serves**: not stated · **Prep**: 30 min + several hours or overnight in the marinade · **Cook**: "in unter einer Stunde" · **Rest**: about 10 min in foil

*The hunting magazine's method for a whole leg on a kettle grill: boned, butterflied, marinated, seared direct and then finished in the smoke on the cold side.*

**Ingredients**
- 1 roe deer haunch (the source also gives a young boar's leg the same way)
- *Marinade for the roe deer leg*: the source's own paste, brushed on thickly (its boar version is 2 tbsp wild garlic pesto, 1 tbsp mustard, 1 tbsp honey)
- Buchenholz charcoal and smoking wood — the source recommends fruit woods or hickory
- Kettle grill with a lid, roasting thermometer, tongs

**Method**
1. Free the leg of all membranes; bone it out along the thigh bone and open it out like a butterfly steak.
2. Brush the marinade on thickly, cover and leave several hours or overnight in the refrigerator.
3. Pile the lit beech charcoal on one side of the grill and add the smoking wood; the source's own note is that the smoke gives "ein intensives Aroma".
4. Sear the meat over the coals, then move it to the side with no direct heat and close the lid.
5. Keep the roasting thermometer in the meat throughout. **Pull at 65 °C (149 °F)** — the source's figure for a roe deer leg ("Rehkeulen haben mit 65 Grad Celcius die richtige Kerntemperatur"); a young boar's leg is still pink at 75 °C.
6. Take it off in good time, wrap it in foil and rest about 10 minutes before carving. Final serving temperature: **not stated by source**.

---

### 2. Grillfürst — Rehkeule im Smoker (German)
**Inspired by**: Grillfürst Magazin, "Rehkeule grillen", section "Rehkeule im Smoker: Holzart und Temperatur"; https://www.grillfuerst.de/magazin/grillrezepte/rehkeule-grillen/ (fetched 2026-12-06, HTTP 200)
**Serves**: 4 · **Prep**: 10 min · **Cook**: 3–4 h for about 2 kg · **Rest**: 10–15 min

*The same page's smoker section gives the method its figures without a separate ingredient list: 110–120 °C, three to four hours for a two-kilo leg, and the same 58–60 °C core as its grill recipe.*

**Ingredients**
- 1 roe deer haunch on the bone, about 2 kg
- Mild smoking wood: beech, alder, cherry or apple (the source rules out hickory and mesquite for game)
- A handful of smoking chips in a smoker box, if smoking on a gas or kettle grill

**Method**
1. Set the smoker to 110–120 °C.
2. Put the leg in, probe in the centre, and smoke 3–4 hours for a 2 kg leg.
3. **Pull at 58–60 °C** (136–140 °F) — the source's stated core for the same joint on the grill, which it repeats for the smoker.
4. Rest 10–15 minutes loosely in foil before carving. Final serving temperature: **not stated by source**.

---

## Temperature evidence — the consensus gate is not met

This leaf holds **2 sources, both German (Group B)**. That is below the 4–6 source floor of
`RECIPE_COLLECTION_TOR.md`, and the leaf says so rather than padding the count with grill recipes
that merely mention wood. The analysis gate is not met either: **no** source states a temperature
after resting, so no `## Temperature consensus` can be opened.

| Source | Country | Core temperature | Smoker temperature | Time |
|---|---|---|---|---|
| JÄGER | DE | 65 °C for a roe deer leg | kettle grill, coals one side, lid down | "unter einer Stunde" |
| Grillfürst | DE | 58–60 °C | 110–120 °C | 3–4 h for 2 kg |

The two German sources are 5–7 °C apart and describe different animals in practice: the magazine's
65 °C is for a boned, butterflied leg that has been seared first, the retailer's 58–60 °C is for a
bone-in leg cooked only in smoke. Neither gives a served figure.

## What makes this method special

Smoke is a surface treatment, and on a roe deer haunch the surface is thin: a leg carries almost no
subcutaneous fat, so there is nothing for the smoke to dissolve into and the flavour stays on the
outside. That is why both sources marinate or paste the meat first — the wet layer is what the smoke
lands on — and why both choose mild wood. The other difference from grilling is time: at 110–120 °C
the leg takes three to four hours instead of one and a half, and the long, steady heat collapses the
gradient between the rump and the shank that makes this cut difficult to roast. The cost is the
crust: a smoker cannot sear, so the JÄGER method sears first over the coals and the retailer's
method accepts a dark, matte surface instead.

## Summary

Smoked, a roe deer haunch is a gentle, long cook that gives the leg an even pink centre and a smoky
rind, at the price of the crust a grill or an oven would give it. It suits a bone-in leg, a mild wood
and a cook with three hours to spare; it does not suit anyone hoping the smoke will compensate for a
leg that was not trimmed of its membranes. Both sources here end with the same instruction — probe,
then rest — and neither states what the joint reads when it reaches the table.

## Collection status and search log

- **Created 2026-12-06 as a partial.** Two sources, both German, so the 4–6 floor and the tradition
  row are both unmet; the leaf is registered anyway because the method is real and published for
  this cut, and leaving it out would be a false statement about what cooks do with a haunch.
- **Searched in-language (2026-12-06):** German (`Rehkeule räuchern Kugelgrill`, `Rehkeule im
  Smoker`), Danish (`rådyrkølle røget`), Swedish (`rökt rådjursstek`), Norwegian (`røkt rådyr`).
  No Nordic smoked-haunch recipe could be fetched.
- **Fetched and read in full (HTTP 200, 2026-12-06):** jaegermagazin.de (pages 1–4), grillfuerst.de.
- **Examined and not used:** the same Grillfürst page's grill recipe (collected in the grill leaf, not
  duplicated here); jagdfakten.at's remark that a lightly smoked whole haunch is "ein Highlight"
  (a sentence, not a recipe).
- **Numeric sources:** 0. **No `## Temperature consensus` is opened.**

> ⚠️ **PARTIAL — 2 SOURCES (both German), COLLECTION FLOOR AND TRADITION ROW NOT MET; ANALYSIS GATE NOT MET (0 numeric sources).** Verified 2026-12-06.
