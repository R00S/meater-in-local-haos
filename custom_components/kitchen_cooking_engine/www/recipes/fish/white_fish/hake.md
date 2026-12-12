<!-- KCE:CUT
type: cut
slug: hake
name: Hake Fillet
name_sv: Kummel
name_da: Kulmulefilet
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- oven_roast
- pan_fry
- pan_sear
- poach
- simmer
- steam
doneness:
- name: medium
  target_c: 54
  target_f: 130
  min_c: 52
  min_f: 125
  max_c: 57
  max_f: 135
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: true
  recommended: true
improvement_potential: 1462
cooking_methods_researched: 1 # 2026-10-24: all six declared methods now have leaves built on fetched sources; enum-wide disposition recorded below. Nothing in the fetched set states an internal temperature.
quality_assessed: 2026-12-12
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Hake Fillet — Cut Overview

## Cut profile

Hake (*Merluccius merluccius*, European hake; *Merluccius capensis/paradoxus*, Cape hake; *Merluccius productus*, Pacific hake) is a slender, elongated fish of the family Merlucciidae. The fillet is cut from the flanks, running from behind the pectoral fins to the tail; the flesh is lean (< 1% fat), firm when raw, and produces large clean flakes when cooked. The lateral muscle is composed of W-shaped myotomes separated by collagen-rich myosepta; this structure gives hake its characteristically large flake and means it separates cleanly at the natural seams when cooked. The flesh is slightly softer than cod raw but firms to a similar texture under heat. It is the dominant food fish of Iberian cuisine (*merluza* in Spanish, *pescada* in Portuguese) and important in Moroccan, West African, and British traditions. Carryover is minimal (2–3 °C); pull at 60–63 °C for moist flakes.

## Styckesprofil

Kummel (*Merluccius merluccius*) är en slank torskfisk från nordöstra Atlanten och Medelhavet, där den är den viktigaste matfisken i spansk och portugisisk matlagning (*merluza*, *pescada*). Filén skärs från flankerna och är mager, med fast kött som delar sig i stora, rena flagor när det är klart. Det är just flagorna som kännetecknar kummel: köttet hänger ihop i långa segment som släpper rent vid de naturliga sömmarna, vilket gör fisken lätt att servera men också känslig — den tål inte att ligga kvar i pannan. Kummel är något mjukare än torsk rått och blir fastare vid värme; ta den av värmen när flagorna precis blivit ogenomskinliga och släpper från benet. Sonden sätts i den tjockaste delen av filén, från sidan.

## Research files by cooking method

- [Pan Fry](./hake-pan_fry.md) — rebuilt on three fetched sources (CL, US, UK-Indian); ⚠️ partial.
- [Pan Sear](./hake-pan_sear.md) — three fetched sources (UK, US, ZA); ⚠️ partial.
- [Oven Roast](./hake-oven_roast.md) — three fetched sources (MSC/Mitch Tonks sear-and-roast at 200 °C; two Swedish recipes at 150 °C and 125 °C that publish 52 °C and 44–50 °C, added 2026-12-12); ⚠️ partial, but the only leaf with published internal temperatures.
- [Poach](./hake-poach.md) — six fetched sources (UK, ZA ×2, IE, PT, FR-ambiguous).
- [Simmer](./hake-simmer.md) — six fetched sources (Basque ×2, EC, ZA, NG, UK-Indian).
- [Steam](./hake-steam.md) — three fetched sources (MSC/Charo Val, StarChefs, Dom in the Kitchen); ⚠️ partial.

All six declared methods now have a leaf. Until 2026-12-12 none of the fetched sources stated an internal temperature; the two Swedish oven recipes added that day do, at **52 °C** (Johans mat, 150 °C oven) and **44–50 °C** (Arla Mat, 125 °C oven), so the claim now holds for five leaves only. No pull temperature was carried from one leaf to another.

## Method inventory — 2026-10-24 (completed survey)

| Enum method | Disposition |
|---|---|
| pan_fry | leaf, three fetched recipes; five earlier cookbook records removed as unverifiable |
| pan_sear | leaf, three fetched (skin-side sear; one stage-only) |
| oven_roast | leaf, one fetched (sear + 200 °C oven finish) |
| poach | leaf, six fetched (court-bouillon + sauce-poached) |
| simmer | leaf, six fetched (raw-in-sauce and two hybrids) |
| steam | leaf, three fetched (steamer, bamboo, sealed parcel) |
| grill, grill over charcoal, oven_bake, oven_broil | not found as species-specific hake recipes this session — recorded as an unexhausted negative search, not as absence of the method |
| braise, saute, pressure_cooker, slow_cooker, sous_vide, air_fryer, boil | no species-specific hake recipe fetched; left undecided rather than assumed impossible |
| curing / gravlax / salt cod | not enum methods; out of scope |

`cooking_methods_researched: 1` is set on the strength of that disposition, not because every method has been exhausted: the six declared methods each carry fetched evidence, and the uncollected methods are recorded as leads rather than silently dropped.

## Improvement potential

1462

How the number was reached is written in the branch timeline, `docs/22f5f8cd174ece44c9d712fd-0.11.0.x.md`. The cut's `doneness` block is still inherited guidance rather than a fetched hake figure for most leaves: only `oven_roast` now carries published endpoints (52 °C and 44–50 °C, both Swedish, both added 2026-12-12), and the spread between them is recorded as two textures rather than averaged into one band.

### Improvement priorities

1. Four of six leaves are below the 4–6-source gate; `oven_roast` now has three sources after the two Swedish recipes were added on 2026-12-12. Fetch more species-specific recipes (North African, Latin American, Nordic) rather than adding non-hake "any white fish" pages.
2. Temperature record: five leaves still publish nothing. `oven_roast` is the first with numbers, both Swedish and both low (44–50 °C under butter, 52 °C with vegetables), so a Mediterranean or Latin American source that probes would show whether the Swedish band is a national habit or the fish's limit.
3. Culinary Group A: look for Indian/Pakistani (e.g. hake/pink perch style), East Asian or Filipino hake recipes as primaries.
4. Culinary Group D: hake is fished throughout the North Atlantic and Baltic; no Danish/Swedish/Polish hake recipe has been fetched yet.
5. Watch item: `hake.md` declares six methods and `cooking_data.py` now registers the same six, so panel and engine agree; keep them in step when a method is added.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
