<!-- KCE:CUT
type: cut
slug: buffalo_steak
name: Buffalo Steak
name_sv: Buffelbiff
name_da: Bøffelbøf
category: game
meat: buffalo
cut_type: Buffalo
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- charcoal_grill
- grill
- pan_sear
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
- name: medium_well
  target_c: 66
  target_f: 150
  min_c: 63
  min_f: 145
  max_c: 68
  max_f: 155
  usda_safe: true
improvement_potential: 2767
cooking_methods_researched: 0 # Set only to '1' after proper research is done on common cooking methods for this cut conducted, that is not yet in the cut file!
quality_assessed: 2026-04-27
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Buffalo Steak — Cut Overview

## Cut profile

> **Context note**: In this project, *buffalo* refers to **water buffalo** (*Bubalus bubalis* — carabao in the Philippines, bhaisa in India) rather than American bison (which is in the `bison/` category). Water buffalo is the most widely eaten large ruminant in Asia, with very large production in India, China, Pakistan, the Philippines, Vietnam, and Indonesia. It is also consumed in parts of Africa and South America.

Water buffalo steak is cut from the same primal positions as beef (loin, rib, rump) — the *longissimus dorsi*, *biceps femoris*, and *psoas major* are the main steak muscles. The meat is similar in structure to lean beef: deep red, slightly sweeter than standard bovine beef, with lower intramuscular fat. Because it is leaner than grain-fed beef, it cooks faster and becomes tough above 70 °C. Medium-rare to medium (57–63 °C) is the recommended range across all culinary traditions using this cut.

## Styckesprofil

Buffelbiff skärs av rygg och bakdel från vattenbuffel och påminner om magert nötkött: mörkt, fast och sparsamt fettat, men något sötare i smaken. Eftersom fettet är så sparsamt går köttet snabbt från rosa till torrt, så det ska stekas eller grillas snabbt på hög värme och dras tidigt. Sonden sätts i den tjockaste muskeldelen borta från ben, och eftervärmningen är omkring 3 °C — låt biffen vila innan den skivas. Bräserade delar av samma djur blir däremot möra först långt över biffgraderna.

## Research files by cooking method

- [Grill](./buffalo_steak-grill.md)
- [Pan Sear](./buffalo_steak-pan_sear.md)
## Improvement potential

**Improvement potential: 2767.** The rows it counts: 128 cut file, 16 for two cut-method leaves that exist with full source records but are **not finished** (neither has a source consensus, a method description or method-specific temperature discussion), 224 records (4 in the grill leaf, 3 in the pan-sear leaf, both below the eight-record threshold), 128 culinary groups counted per leaf (Groups A and B in each: a Filipino *bistek*, an Indian pepper fry, a German Chefkoch page and a Canadian producer), 64 cut temperatures, 32 safe temperature, 96 cut behaviour (the profile reasons from the recommended 57–63 °C to the "tough above 70 °C" limit), and **0 leaf certificate rows** — the two leaves carry a house doneness table, not a source consensus.

This pass added one fetched record to the grill leaf (Reverent Acres' two-stage gas method) and no
new source to the pan-sear leaf, so the improvement potential is high by design and the cut is the head of the
queue next time. Its three open items are unchanged and are the reason for that: `charcoal_grill`
is declared nowhere and has no leaf; `cooking_methods_researched` is still 0, so the method list
has never been swept; and neither existing leaf has a source-based temperature consensus. The
Fading D Farm producer guide and the Cannundrums grilled-ribeye blog were found on 2026-12-14 and
are queued as leads, not counted — the first has no ingredient quantities and the second was not
fetched.

### Improvement priorities

1. Cooking methods not researched
2. Missing `buffalo_steak-charcoal_grill.md`
3. Group C tradition missing
4. Group D tradition missing

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
