<!-- KCE:CUT
type: cut
slug: sea_bass
name: Sea Bass
name_sv: Havsabborre
name_da: Havbars
category: fish
meat: other_sea_fish
cut_type: Other Sea Fish
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- grill
- oven_bake
- oven_roast
- pan_sear
- steam
doneness:
- name: medium_rare
  target_c: 49
  target_f: 120
  min_c: 46
  min_f: 115
  max_c: 52
  max_f: 125
  usda_safe: false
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
cooking_methods_researched: 0 # Surveyed 2026-12-18: five methods have leaves (pan_sear, grill, oven_roast, steam, oven_bake). Queued leads: poach has qualifying full recipes found but no leaf built yet; charcoal_grill recipes remain inside the grill leaf with fuel flagged per row; air_fryer, sous_vide, pan_fry, smoker and oven_broil were not searched to a conclusion. The field stays 0 while the survey is open.
quality_assessed: 2026-12-12
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Sea Bass — Cut Overview

## Cut profile

European sea bass (*Dicentrarchus labrax*, Italian: branzino/spigola, Turkish: levrek,
Swedish: havsabborre, Danish: havbars, French: bar/loup, Greek: λαβράκι, Spanish: lubina,
Russian: сибас) is a prized lean white fish with moderately firm, flaky
white flesh and a thin but distinctly flavoured skin that renders beautifully crisp in a hot
pan. The fish is built for whole-fish cookery: a slender, torpedo-shaped body with a relatively
thin belly and a much thicker shoulder behind the head, so a single fish carries a real
internal gradient — the shoulder is the only place where a probe reads the true done-ness.
Flesh fat is low (well under 5 %), which is why every tradition here either protects the
surface (salt crust, steaming, skin-on searing) or cooks it fast; there is almost no
intramuscular fat to baste the fish from within. Sea bass is sold as whole fish (typically
400 g–1.5 kg), as skin-on fillets, and as butterflied/boneless fish; the cut's `methods` list
reflects all three forms.

Internal temperature is the reliable doneness indicator: the flesh transitions from
translucent to opaque at roughly 55–58 °C and is fully cooked at 60–63 °C (USDA minimum for
finfish 63 °C / 145 °F). A MEATER probe in thin fillets must be inserted from the edge
(laterally) rather than from above; in whole or butterflied fish it goes through the shoulder
behind the head, never into the belly cavity.

## Styckesprofil

Europeisk havsabborre (*Dicentrarchus labrax*), branzino på italienska och levrek på turkiska, är en uppskattad vitfisk med måttligt fast, flagigt vitt kött och en ren, lätt söt smak. I Sverige säljs den mest som odlad hel fisk eller filé, och den är en av de vanligaste restaurangfiskarna i Medelhavsköken. Klassisk beredning är hel, rensad och grillad eller ugnsbakad med citron, olivolja och fänkål, eller filé i panna med krispigt skinn. Havsabborren är klar när köttet släpper från benet och skinnet är krispigt, och den är känslig för överstekning eftersom den är mager. Sonden sätts i den tjockaste delen bakom huvudet.

## Per-method temperature application

| Method | Form | Published temperature evidence | House pull / check | Time and setting |
|---|---|---|---|---|
| `pan_sear` | Skin-on fillets | **145 °F / 63 °C** in the thickest part (US source, verbatim); AU, GR and IT sources judge by time and opacity | 60 °C (140 °F) lateral pull | 2–3 min skin side + 1–2 min flesh side; 3 + 3 min at 2 cm (AU); 3–4 + 2–3 min and 145 °F (US) |
| `grill` | Whole fish and fillets | **63 °C / 145 °F** in the thickest flesh near the backbone (IT source, verbatim); US, TR, GR and SE sources use release-from-grate or time | 60 °C (140 °F) at the shoulder | 5–7 min + 5 min (US); ~15 min (TR); 15–20 min (GR); 7–9 min + 7–9 min (IT); ~4 min fillets (SE) |
| `oven_roast` | Whole fish | **145 °F / 63 °C** internal (US/Greek-style source, verbatim); IT, RU, SE and TR sources use time and texture | 63 °C (145 °F) at the shoulder | 400 °F 5 + 5–7 min then broil 3–4 (US); 180 °C fan 20–35 min (IT); 180 °C 20 min after sear (RU); 200 °C ~30 min (SE); 230 °C 15–20 min (TR) |
| `steam` | Whole fish and bone-in cuts | **None** — TH, CN, JP and VN sources all use time plus a covered rest | 58–60 °C (136–140 °F) before the rest | 8–12 min over boiling water (TH); 10 min + 5 min off heat (CN); ~6 min microwave (JP); 5 + 3–5 min (VN) |
| `oven_bake` | Whole unscaled fish in a salt crust | **None** — and two of four sources give no oven temperature either | 60–63 °C (140–145 °F) through a lifted patch of crust | 220 °C 25 min per 500 g + 15 min per extra 500 g (IT); weight table 20–45 min (ES); ~35 min (RU); 180 °C 25 min for 800 g (FR) |

Three leaves now publish a number that agrees with the cut's `usda_safe_c`: the US/Greek-style
roast prints **145 °F / 63 °C**, the American pan-sear record prints **145 °F / 63 °C**, and the
Italian grill source prints **63 °C / 145 °F** for the thickest flesh near the backbone. All
three are exactly 63 °C. Everything else in the table above is house guidance derived from
those numbers, and it is labelled as such in every leaf. The wider finding stands: the rest of
the world's sea-bass cookery relies on mechanical and visual cues (translucency, release from
the grate, the tail pulling free) rather than on thermometers.

## Research files by cooking method

| Method | Leaf file | Records | Numeric | Groups | Status |
|---|---|---|---|---|---|
| Pan sear | [sea_bass-pan_sear.md](./sea_bass-pan_sear.md) | 4 | 1 | B | ⚠️ 4 records, count gate met; 1 numeric; Group B only |
| Grill | [sea_bass-grill.md](./sea_bass-grill.md) | 5 | 1 | B, C, D | ⚠️ 5 records, count gate met; 1 numeric; Group A absent |
| Oven roast | [sea_bass-oven_roast.md](./sea_bass-oven_roast.md) | 5 | 1 | B, C, D | ⚠️ 5 records, count gate met; 1 numeric; Group A absent |
| Steam | [sea_bass-steam.md](./sea_bass-steam.md) | 4 | 0 | A | ⚠️ 4 records, count gate met; 0 numeric; Groups B, C and D absent; quantity shortfall |
| Oven bake | [sea_bass-oven_bake.md](./sea_bass-oven_bake.md) | 4 | 0 | B, D | ⚠️ 4 records, count gate met; 0 numeric; Groups A and C absent |
| **Total** | **5 leaves** | **22** | **3** | **A, B, C, D** | 5 of 5 declared leaves present |

Counts read from the five leaf files after the 2026-12-18 pass: **22 records**, **3 numeric
sources** (pan_sear 1, grill 1, oven_roast 1) and **19 non-numeric comparators**. The pass
added one fetched record to each leaf (US pan-sear, Swedish grill, Turkish oven-roast,
Vietnamese steam, French salt-crust oven-bake), added `culinary_groups`, tradition lines,
Collection status, dated search logs, `## Limits` and PARTIAL markers to every leaf, fixed
stale conformance markers and the grill record order, and set `cooking_methods_researched`
from 1 to 0. Earlier records were accepted as written.

## Names for this cut in other languages — reference index

Every name below comes from a page fetched for this cut in 2026 (dates in the row).

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | English | sea bass, branzino | US and British recipes use "sea bass" and "branzino" (Little Ferraro Kitchen, Tasting with Tina, The Mediterranean Dish) | this cut |
| B | Italian | branzino, spigola | Italian recipes (Cookaround, Ioincucina, I Love Italian Food, Fatto in Casa da Benedetta) use branzino and spigola | this cut |
| B | Greek | λαβράκι, λαβράκια | Greek recipes title *Λαβράκι σοτέ* and *Λαβράκια στα κάρβουνα* (argiro.gr, Cookpad Greece) | this cut |
| C | Turkish | levrek | Turkish recipes (Mutfak Sırları, Turkish Food & Recipes, Lezzet) use levrek for the fish | this cut |
| D | Swedish | havsabborre | Swedish recipes (Köket.se *Hel havsabborre*, Vinliv) name the fish havsabborre | this cut |
| D | Russian | сибас | Russian recipes (Povar.ru salt crust and oven) title сибас | this cut |
| B | French | bar, loup | French salt-crust pages title *Bar en croûte de sel* and gloss "bar (ou loup)" (Pourdebon; Casserole et Chocolat) | this cut |
| B | Spanish | lubina | Spanish salt-crust recipe (Directo al Paladar) titles *lubina a la sal* | this cut |
| A | Chinese | 鲈鱼, *lǜyú* | Xiachufang recipe titles 清蒸鲈鱼 and the leaf transliterates the fish as *lǜyú* | comparator — regional Asian sea-bass name; page states no species line |
| A | Japanese | スズキ, *suzuki* | Cookpad Japan recipe titles スズキの酒蒸し; *suzuki* is the Japanese sea bass | comparator — Japanese sea bass; page states no species line |
| A | Thai | pla gapong | Hot Thai Kitchen titles *Pla Gapong Neung Manao* and names the fish barramundi / Asian sea bass | comparator — Asian sea bass; species not *D. labrax* |
| A | Vietnamese | cá chẽm, cá vược | BepXua titles *cá chẽm hấp hành gừng* and states the fish is also called *cá vược*, English name *lates calcarifer* (Asian sea bass/barramundi) | comparator — Asian sea bass; species not *D. labrax* |

Caution: the East and Southeast Asian records (Thai, Chinese, Japanese, Vietnamese) name
regional sea bass or Asian sea bass/barramundi, not the European *Dicentrarchus labrax*; the
Vietnamese page itself gives the English name *lates calcarifer*. The European records are
true European sea bass.

## Summary

Sea bass is cooked five ways in this tree: pan sear, grill, oven roast, steam and oven bake.
The five leaves hold **22 records** across all four culinary groups. The 2026-12-18 pass added
five fetched records (US pan-sear, Swedish grill, Turkish oven-roast, Vietnamese steam, French
salt-crust oven-bake), added `culinary_groups`, tradition lines, search logs, limits and
PARTIAL markers, fixed the stale grill profile and record order, and set
`cooking_methods_researched` to 0. Three leaves now publish a 63 °C / 145 °F figure, all
matching the cut's `well_done` target; `steam` and `oven_bake` still have no numeric source,
and Group A is present only in the steam leaf. `cooking_methods_researched` stays 0 because
the method survey is open.

## Collection status

| Item | Value |
|---|---|
| Records | 22 across five leaves (pan_sear 4, grill 5, oven_roast 5, steam 4, oven_bake 4) |
| Method leaves | 5 files, all registered in `methods:` |
| Culinary groups | A, B, C, D across the leaves; cut own recipes `[]` |
| Numeric sources | 3 (pan_sear 1: 63 °C; grill 1: 63 °C; oven_roast 1: 63 °C) |
| Non-numeric comparators | 19 (pan_sear 3, grill 4, oven_roast 4, steam 4, oven_bake 4) |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` is **0**: the 2026-12-18 pass surveyed the queued leads. `poach`
has qualifying full recipes found in the survey (for example Alton Brown *The Frenchman's
Bass*, Food Network court-bouillon, Butest Seafoodie), but no leaf was built this pass;
`charcoal_grill` recipes remain inside the `grill` leaf with fuel flagged per row; air fryer,
sous vide, pan-fry, smoker and oven broil were not searched to a conclusion.

## Method survey

`cooking_methods_researched: 0` records that the survey is still open. The 2026-12-18 pass
surveyed the queued methods named in the frontmatter: **poach** produced several qualifying
full recipes (US and French/British traditions) and is the next method to build as a leaf;
**charcoal_grill** is present inside `grill` (Turkish and Greek recipes grill over charcoal);
**air_fryer**, **sous_vide**, **pan_fry**, **smoker** and **oven_broil** were not searched to a
conclusion and no lead is claimed for them.

## Open gaps

1. **`steam` has no numeric source and one group only.** Four records, all Group A (Thai,
   Chinese, Japanese, Vietnamese), and two of the earlier records have quantity shortfalls
   (Xiachufang lists no amounts; Cookpad Japan uses 少々). A Group B or D steamed sea bass
   record with full quantities would fill the gap.
2. **`oven_bake` has no numeric source.** Four records (Italy, Spain, Russia, France), Groups
   B and D; Groups A and C are absent. No source states an internal temperature.
3. **Numeric evidence is 3 of 22.** `pan_sear`, `grill` and `oven_roast` each have one 63 °C
   figure; `steam` and `oven_bake` have none.
4. **Group coverage.** `pan_sear` is Group B only; `oven_bake` is B and D only; `steam` is A
   only; `grill` and `oven_roast` lack Group A. Group C appears only in `grill` and
   `oven_roast` (Turkish).
5. **`poach` leaf is owed.** Full recipes were found in the survey; register the method only
   together with its complete leaf.
6. **Queued methods remain unbuilt.** `charcoal_grill` (inside `grill`), `air_fryer`,
   `sous_vide`, `pan_fry`, `smoker`, `oven_broil` — none has a leaf this pass.
