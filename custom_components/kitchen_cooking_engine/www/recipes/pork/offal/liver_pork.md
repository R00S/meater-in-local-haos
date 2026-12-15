<!-- KCE:CUT
type: cut
slug: liver_pork
name: Liver
name_sv: Fläsklever
name_da: Lever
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
improvement_potential: 1407
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-27
rest_time_min: 2
rest_time_max: 5
carryover_temp_c: 2
-->
# Liver — Cut Overview

## Cut profile

Pork liver is a large, smooth, mahogany-brown organ weighing 1–1.5 kg as a whole lobe, most commonly sold pre-sliced into 6–12 mm portions. It is milder and less intense than beef liver, with a finer hepatocyte structure and a thinner outer capsule. Because it contains almost no connective tissue, it responds to **direct dry heat**: a rapid sear on both sides leaves the centre pink or just set, while long cooking pushes it toward a dry, grainy texture. The four leaves in this cut show the range. Pan-fry records from China, Kenya, Spain and Poland all judge by **time and colour** and publish no internal temperature. Pan-sear records from Spain and Cuba also publish none; the Galician recipe explicitly requires the thickest piece to be completely done with no pink. Braise records from Britain, Italy, East India and Denmark cover the liver for **40 minutes to 2 hours**, again without numeric endpoints. Oven-bake records for pâté and leverpostej from Sweden, Denmark and France do publish core temperatures: **70 °C**, **75 °C**, and one high **80–90 °C** outlier.

The useful temperature window is narrow. The registry's `well_done` target is **71 °C (160 °F)**, band 68–77 °C; European pan-fry books in the sibling leaf pull pink at **60–65 °C (140–149 °F)**; and **75–77 °C (167–170 °F)** is where liver turns dry and mineral. Carryover in thin slices is only 1–2 °C, so the probe should be pulled early if a pink centre is wanted, or taken to 71 °C if the well-done target is followed. The leaf set covers Groups A, B, C and D across the cut; no single leaf covers all four.

**Anatomy and structure**: pork liver is a single-lobe organ, uniform in texture when sliced, with no intramuscular fat or collagen bands to break down. There is nothing to slow-cook into gelatin — the only textural objective is surface browning while the interior stays as moist as the chosen doneness allows.

**Probe placement**: insert horizontally into the centre of the thickest slice in the pan, tip at the geometric centre of the slice. There are no bones to avoid. Avoid placing the probe in a very thin or edge slice — it will overcook before the thick centre reaches target temperature.

**Relationship to `pork_liver` entry**: both this slug (`liver_pork`) and the `pork_liver` slug represent the same anatomical cut. The `pork_liver` slug has its own four method leaves with further book and fetched records.

## Styckesprofil

Fläsklever är en stor, mörkt rödbrun lever som oftast säljs färdigskuren i tunna skivor. Den är mildare och mindre mineralrik än nötlever, med finare fibrer och tunnare hölje, och tål därför kryddor som lök, salvia, enbär och kapris utan att smaken dränks. Lever innehåller varken fett eller bindväv att bryta ner, så allt handlar om ytan: snabb bryning som ger färg medan mitten förblir mjuk. De fyra metoderna visar spannet: pannstek och plancha bedöms efter tid och färg, bräsering ger 40 minuter till 2 timmar under lock, och ugnsbakad pastej har publicerade kärntemperaturer på 70 °C, 75 °C och i ett danskt recept 80–90 °C. Registrets mål är 71 °C; vid 60–65 °C är mitten rosa och mjuk, vid 71 °C är den fast, och vid 75–77 °C blir den torr och grynig. Eftervärmen i tunna skivor är bara 1–2 °C.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Pan Fry | [liver_pork-pan_fry.md](./liver_pork-pan_fry.md) | ✅ 4 fetched sources (Groups A, B, C, D) |
| Pan Sear | [liver_pork-pan_sear.md](./liver_pork-pan_sear.md) | ⚠️ 4 fetched sources (Groups B, C); Groups A, D missing |
| Braise | [liver_pork-braise.md](./liver_pork-braise.md) | ⚠️ 4 fetched sources (Groups A, B, D); Group C missing |
| Oven Bake | [liver_pork-oven_bake.md](./liver_pork-oven_bake.md) | ⚠️ 4 fetched sources (Groups B, D); Groups A, C missing |

## Improvement potential

Improvement potential measured **1407** on 2026-12-15 under the current potential scale. The cut has four finished method leaves — pan fry, pan sear, braise and oven bake — with **16 fetched source records** across **11 culinary-group placements** (pan fry A/B/C/D, pan sear B/C, braise A/B/D, oven bake B/D). All four leaves meet the four-record floor. The gaps are the missing Group A on pan sear/braise/oven bake, Group C on braise, and the absence of numeric internal temperatures in the pan fry, pan sear and braise records (the oven-bake pâté records do give core temperatures). `cooking_methods_researched` remains 0 because grill and stir-fry variants have not been surveyed as separate leaves.

### Improvement priorities

1. Culinary Group A on pan sear, braise and oven bake; Group C on braise — add one fetched source each to close the group matrix.
2. Temperature evidence: find one fetched pan-fry or pan-sear recipe that publishes an internal temperature to anchor the 60–71 °C window; the current four records are time-and-colour only.
3. Survey remaining methods — grilled liver slices (the Danish butcher page mentions grilling 2 minutes per side), stir-fry as a separate leaf, and confit/terrine variants — then set `cooking_methods_researched: 1` once complete.
4. Avoid duplicating the sibling `pork_liver` leaves without cross-reference; the two slugs represent the same organ and their sources should be kept distinct where possible.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
