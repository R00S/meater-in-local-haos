<!-- KCE:CUT
type: cut
slug: lamb_rib
name: Lamb Rib
name_sv: Lammrevben
name_da: Lammeribben
category: lamb
meat: lamb
cut_type: Roasts
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- oven_roast
- grill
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
improvement_potential: 2143
cooking_methods_researched: 0 # 2026-12-15: oven_roast and grill leaves written; slow-cooker and smoker lamb ribs were seen as leads but not yet given leaves, so the survey is not concluded.
quality_assessed: 2026-12-15
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Lamb Rib — Cut Overview

## Cut profile

Lamb rib covers two related but culinarily distinct cuts: (1) **rack of lamb** — the French-trimmed rib section (ribs 6–13, eye of rib = longissimus dorsi), sold whole (6–8 bones, 750–900 g) or as individual rib chops (lollipops, 80–120 g each); and (2) **lamb spare ribs / breast** — the lower, fattier rib section which behaves more like pork ribs and requires a long slow cook.

**Anatomy (rack-style)**: the rack is a curved slab of rib bones with a compact, tender eye muscle and a fat cap on the outer face. When frenched (French-trimmed), the rib bones are scraped clean for presentation. The eye-of-rib muscle has low connective tissue content and very little internal fat banding — it is genuinely tender and should be cooked fast to medium-rare, exactly like a prime rib-eye steak.

**Anatomy (spare rib / breast)**: the breast ribs are flatter, wider bones with more fat and collagen-rich intercostal meat. These require 1–2 hours at low heat (175–180 °C sealed in foil or braised) to become fall-off-the-bone tender.

**How the rib behaves at different temperatures**: on a rack, 54–57 °C (130–135 °F) gives a rosy, juicy eye and above about 63 °C the lean eye turns grey and dry, because there is almost no collagen to hold the juice; carryover is 2–3 °C and the rack rests 5–15 minutes. On spare ribs the opposite applies: they need to reach 77–82 °C (170–180 °F) before the intercostal collagen converts and the meat pulls from the bone. The cut file keeps both targets rather than averaging them.

**Probe placement (rack)**: insert from one end of the rack into the eye-of-rib, parallel to the rib bones, tip at the geometric centre of the eye. Do not insert into the fat cap or through a bone — both give misleading readings. For individual chops, insert from the side of the chop.

## Styckesprofil

Lammrevben täcker två snitt som beter sig helt olika: racks, den frenserade revsektionen från främre kotlettraden, och tunnbringa, den nedre och fetare revsektionen med mer bindväv. Racken ugnsstekas eller grillas som den är och skärs i skivor per revben — mät i kotlettradens muskel borta från benet och dra den vid medium-rare, rosa kärna; vid 54–57 °C är köttet saftigt och över omkring 63 °C blir det grått och torrt. Tunnbringan ska i stället ha lång tid: bräsera eller ugnsrosta tills köttet faller från benen, vilket sker kring 77–82 °C. Svenskt Kött kallar tunnbringan för slaksida och säljer de tunna revbenen separat.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Oven Roast | `lamb_rib-oven_roast.md` | ✅ 4 fetched records, Groups A, B, C and D |
| Grill | `lamb_rib-grill.md` | ✅ 4 fetched records, Groups A, B, C and D |

Both declared methods have a leaf and both meet the 4–6-source gate. A slow-cooker or smoker leaf was seen as a lead but is not written yet; `cooking_methods_researched` stays 0 for that reason.

## Improvement potential

**2143** under the current system (base 3455). The improvement potential counts: the cut-file row (128); two finished leaves (2 × 96); the leaf recipe rows and their group bonuses (oven roast 4 × 32 + A,B,C,D = 256; grill 4 × 32 + A,B,C,D = 256); cut preferred temperatures (64); safe temperature (32); the behaviour rows in English and Swedish (2 × 96); and the two leaf certificate rows (2 × 96).

### Improvement priorities

1. Slow-cooker and smoker leaves are owed; both methods were seen in the search for lamb ribs (slow-cooker lamb ribs; smoked ribs on a Big Green Egg) but not yet given leaves, so `cooking_methods_researched` stays 0.
2. No grill source publishes an internal temperature; the grill leaf records that gap instead of supplying one.
3. The oven leaf's only numeric rack record is Swedish; a second numeric rack would test the 52–55 °C against 60–65 °C split.
4. No recipe in the cut file itself.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
