<!-- KCE:CUT
type: cut
slug: reindeer_roast
name: Reindeer Roast
name_sv: Renstek
name_da: Rensdyrsteg
category: game
meat: reindeer
cut_type: Reindeer
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- braise
- oven_roast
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
improvement_potential: 2711
cooking_methods_researched: 1
quality_assessed: 2026-10-27
rest_time_min: 10
rest_time_max: 20
carryover_temp_c: 5
-->
# Reindeer Roast — Cut Overview

## Cut profile

The reindeer roast is the boned and rolled round of *Rangifer tarandus* — the topside (*innanlår*), the
silverside (*ytterlår*), or the saddle — and it is the festive joint of the Sámi and Scandinavian north, from
Finnmark and Swedish Lapland to Finnish Lapland and across to the Siberian herders. The animal is a browser of
lichen and birch scrub that migrates hundreds of kilometres a year, so the haunch muscle is long-fibred, very
dark and extremely lean: roughly 1–2 % fat, with almost none between the muscles and only a thin silverskin
cap over the round. That fat figure is the defining fact about the cut — leaner than moose, leaner than hare,
and with none of the intramuscular marbling that lets a beef roast survive a hot oven.

The bone and the shape of the joint matter for cooking. A bone-in *poronpaisti* is a large, irregular piece
with an internal bone and a thin fat layer on one face; the boned and rolled *surret reinsdyrstek* is compact
and even, and cooks far faster per kilogram. Trimmed, the round is nearly cylindrical, which is why the
Nordic instruction is always "sear, then a very low oven, then a thermometer" — there is no fat to protect
the surface and no collagen bulk to justify a long braise.

Because it is so lean, reindeer is also the one game cut where the temperature argument is genuinely open:
the sources in the oven-roast leaf span 55–75 °C for the same joint, and the disagreement is cultural rather
than technical. The probe goes in from the thick end, into the centre of the largest muscle, clear of the
silverskin and of the seam between topside and silverside.

## Styckesprofil

Rensteken är den urbenta och ihopbundna rundan av *Rangifer tarandus* — innanlår, ytterlår eller sadel — och
den är den festliga steken i det samiska och skandinaviska norr, från Finnmark och svenska Lappland till
finska Lappland och vidare till de sibiriska renskötarna. Renen betar lav och björkris och vandrar hundratals
kilometer om året, så bakmuskulaturen är långfibrig, mycket mörk och extremt mager: 1–2 % fett, nästan inget
mellan musklerna och bara en tunn silverhinna över rundan. Benet och styckningens form spelar roll — en benfast
*poronpaisti* är stor och oregelbunden med ben inuti, medan den urbenta och ihopbundna *surret reinsdyrstek* är
kompakt och går mycket snabbare per kilo. Sond från den tjocka änden in i mitten av den största muskeln.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Oven roast | [reindeer_roast-oven_roast.md](./reindeer_roast-oven_roast.md) | ✅ 5 fetched sources (Swedish Köket.se, Finnish HS.fi, Norwegian NJFF, Finnish Lapin Liha, Gwich'in Old Crow), 2026-12-14 — **gate met, Groups B and D** |
| Braise | — | ⬜ Owed. Confirmed by matprat.no *reinsdyrstek i gryte* (125 °C, 2–3 h, 60–65 °C); not yet collected |
| Smoker | [reindeer_roast-smoker.md](./reindeer_roast-smoker.md) | ⚠️ Stub — the *savuporo* / *røkt reinsdyr* tradition is real, but no written recipe has been fetched |

## Improvement potential

**2711** — the base for this category is 3455. The improvement potential falls as the file gains data, so a lower number means less is left to add. It is not a quality mark.

The rows it counts: 128 cut file, 104 leaves (oven roast finished at 96, the smoker stub at 8; no braise leaf exists), 160 records (five in the oven roast leaf at 32 each), 64 culinary groups (Groups D and B in that leaf), 64 cut temperatures, 32 safe temperature, 96 cut behaviour (the profile reasons from a 54 °C pull to the Norwegian 75 °C band), and 96 leaf certificate rows (oven roast only).

### Data state and gaps

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `leaf_below_gate` | **closed 2026-12-14** | oven-roast now has 5 records: Lapin Liha's 250 g rump roast at 54 °C and the Gwich'in *Caribou Roast with Gravy* at 250 °F, covered | — | done |
| `group_B_absent` | **closed 2026-12-14** | Old Crow's Gwich'in Kitchen page is a Northern Canadian community recipe, counted as Group B | — | +32 group row |
| `unwritten_leaf:braise` | open | matprat.no *reinsdyrstek i gryte*, 125 °C, 2–3 h, 60–65 °C medium; no leaf yet | M | 96 leaf + 4 braised records |
| `stub_leaf:smoker` | open | *savuporo* (Finnish) and *røkt reinsdyr* (Norwegian) are real hot-smoking traditions; no written recipe fetched | M | 4 smoked-reindeer records |
| `recommended_doneness` | open, sharper | the cut's default is `medium_rare` 54 °C, and the leaf now holds a **54 °C** record (Lapin Liha) below NJFF's 55 °C floor | S | the default is now supported at its own number |

### Improvement priorities

1. **Owed leaf** · `braise` — a confirmed Norwegian method with a published temperature band and no leaf. Worth 96 plus four records.
2. **Stub leaf** · `smoker` — the smoking tradition is real; either four written sources or removal of the stub.
3. **The 54 °C figure is a portion-size story.** Lapin Liha pulls 250 g rump roasts at 54 °C; the same leaf holds the Finnish four-hour bone-in *poronpaisti* at 65–70 °C. A reader needs to know which joint the number belongs to, and the cut profile now says so.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
