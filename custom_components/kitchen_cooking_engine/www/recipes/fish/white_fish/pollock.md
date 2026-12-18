<!-- KCE:CUT
type: cut
slug: pollock
name: Pollock
name_sv: Sej
name_da: Sej
category: fish
meat: white_fish
cut_type: White Fish
culinary_groups: [B, D]
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- pan_fry
- oven_bake
- air_fryer
- smoker
- grill
doneness:
- name: medium
  target_c: 57
  target_f: 135
  min_c: 54
  min_f: 130
  max_c: 60
  max_f: 140
  usda_safe: false
- name: well_done
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 68
  max_f: 154
  usda_safe: true
  recommended: true
cooking_methods_researched: 0 # Surveyed 2026-12-18: five methods have leaves (pan_fry, oven_bake, air_fryer, smoker, grill). Steam, poach, sous_vide, oven_broil, braise, boil and deep fry were not searched to a conclusion, so the field stays 0.
quality_assessed: 2026-12-08
rest_time_min: 0
rest_time_max: 2
carryover_temp_c: 2
-->
# Pollock — Cut Overview

## Cut profile

This cut is saithe, *Pollachius virens* — sold as sej in Sweden, sei in Norway, sej or mørksej in
Denmark, Seelachs or Köhler in Germany, lieu noir in France and saithe or coley in Britain. It is a
North Atlantic gadoid, a cousin of cod with a greyish raw fillet that turns white on heat, a coarse
flaky grain, very little fat and a fuller, slightly sweeter flavour than cod. It is one of the cheapest
white fish in northern Europe and the one most often sold as frozen fillet, which is why it carries so
many everyday dishes: floured and fried, breadcrumbed, baked under a crumb or a spiced butter, poached
in a bag, or smoked. It must not be confused with Alaska pollock (*Gadus chalcogrammus*), a different
species fished in the North Pacific and sold as fish fingers and surimi, nor with the smaller pollack
(*Pollachius pollachius*, French lieu jaune, Danish lyssej), which is a different fish with a paler
fillet. Probe placement is the thickest cross-section of the fillet, entered from the side.

## Styckesprofil

Den här detaljen är sej, *Pollachius virens* — sei i Norge, mørksej i Danmark, Seelachs eller Köhler i
Tyskland, lieu noir i Frankrike och saithe eller coley i Storbritannien. Den är en nordatlantisk
torskfisk med gråaktig rå filé som vitnar vid värme, grov och flagande fiber, mycket lite fett och en
fylligare, något sötare smak än torsk. Den är en av de billigaste vitfiskarna i Nordeuropa och säljs
oftast som fryst filé, och därför bär den så många vardagsrätter: mjölad och stekt, panerad, ugnsbakad
under brödsmul eller kryddsmör, ångad i påse eller rökt. Den får inte blandas ihop med alaska pollock
(*Gadus chalcogrammus*), en annan art som fiskas i norra Stilla havet och säljs som fiskpinnar och
surimi, inte heller med den mindre lyren (*Pollachius pollachius*, lieu jaune, mørksej/lysej i dansk
handel), som är en annan fisk med ljusare filé. Sonden sätts i filéns tjockaste tvärsnitt, in från
sidan.

## Research files by cooking method

| Method | Leaf file | Records | Numeric | Non-numeric | Culinary groups | Pull/serving range (numeric sources only) | Status |
|---|---|---|---|---|---|---|---|
| Pan fry | [pollock-pan_fry.md](./pollock-pan_fry.md) | 4 | 0 | 4 | B, D | — | ✅ 4 records, gate met; Groups A and C open |
| Oven bake | [pollock-oven_bake.md](./pollock-oven_bake.md) | 4 | 0 | 4 | B, D | — | ✅ 4 records, gate met; Groups A and C open |
| Air fryer | [pollock-air_fryer.md](./pollock-air_fryer.md) | 1 | 1 | 0 | B | 70 °C for at least 2 minutes (safety directive) | ⚠️ 1 of 4 records; gate open |
| Smoker | [pollock-smoker.md](./pollock-smoker.md) | 0 | 0 | 0 | — | — | ⚠️ Stub, 0 of 4 records; searched negative |
| Grill | [pollock-grill.md](./pollock-grill.md) | 3 | 1 | 2 | B, D | 37 °C (Köket.se, deliberate chef exception) | ⚠️ 3 of 4 records; gate open |
| **Total** | | **12** | **2** | **10** | **B, D** | — | 5 of 5 declared leaves present |

Counts read from the five leaf files after the 2026-12-18 pass: **12 records** (pan_fry 4, oven_bake 4, grill 3, air_fryer 1, smoker 0), **2 numeric sources** and **10 non-numeric comparators**, with 7 group instances. The pass added 3 fetched records (1 pan fry Dutch, 1 grill German, 1 air fryer; all fetched 2026-12-18), verified the two grill records, named the culinary groups on every record, gave every leaf `culinary_groups`, Tradition/Group lines, a consensus heading, Collection status, dated search log, `## Limits` and a PARTIAL marker, and rewrote this cut from the leaves. Earlier records were accepted as written and not re-fetched.

## Temperature consensus

The records do not support one band. Only two of twelve records state a temperature figure, and both are exceptions rather than a norm: Köket.se's Swedish grilled *sejrygg* gives a deliberate **37 °C** pink-centre pull under cured pork, and Kochzauber's air-fryer recipe gives a thermometer safety directive of **70 °C for at least 2 minutes**. Everything else cooks by time, colour and flake; eat.de's 55 °C glassy / 60 °C done is general guidance, not a recipe step, and the cut's frontmatter keeps `well_done` (63 °C target) as the safe recommendation. No leaf has the three numeric sources a consensus needs, so none claims one.

## Summary

Pollock (saithe, *Pollachius virens*) is cooked five ways in this tree: pan fry, oven bake, air fryer, smoker and grill. The five leaves hold **12 source records** across Groups B and D: pan_fry has 4 records in four traditions, oven_bake 4 in four traditions, grill 3 in three traditions, air_fryer 1 record, and smoker remains a searched-negative stub. The 2026-12-18 pass added the Dutch Food and Friends pan-fry, the German Simfisch.de grilled recipe and the Kochzauber air-fryer recipe, and cleaned the stale 60 °C normalisation from the cut's status and ledger. `cooking_methods_researched` stays 0 because the method survey is open.

## Collection status

| Item | Value |
|---|---|
| Leaf records | 12 across five leaves (pan_fry 4, oven_bake 4, grill 3, air_fryer 1, smoker 0) |
| Cut own recipes | 3 (not counted as leaf records; `culinary_groups: [B, D]`) |
| Method leaves | 5 files, all registered in `methods:` |
| Culinary groups | B and D across the leaves; Groups A and C absent |
| Numeric sources | 2 (grill 1, air_fryer 1) |
| Non-numeric comparators | 10 (pan_fry 4, oven_bake 4, grill 2) |
| Language index | 7 verified rows |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` is **0**: the 2026-12-18 pass searched the declared methods and recorded the results, but steam, poach, sous vide, oven broil, braise, boil and deep fry were not searched to a conclusion; no lead is claimed for them.

### Names for this cut in other languages — reference index

Every name below comes from a source fetched for this cut, and the status says what that source's
cutting lines do. The species question is the whole point of this table: three separate fish are sold
under names that sound like "pollock".

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | German | Seelachs; Köhler; Kohlfisch | eat.de: "Beim Seelachs handelt es sich eigentlich um den Köhler oder Kohlfisch (Pollachius virens)" — the trade name is marketing, the fish is this one (fetched 2026-12-08); Simfisch.de grilled recipe uses Seelachsfilets (fetched 2026-12-18) | this cut |
| B | French | lieu noir; "colin noir" (improper) | Régal: "le lieu noir, parfois improprement appelé colin noir", a gadid without the cod's barbel, distinct from cabillaud and from *colin d'Alaska* (fetched 2026-12-08) | this cut |
| B | English (Britain) | pollock | Raymond Blanc's British-published recipe uses "pollock fillet" for a French repertoire dish (fetched 2026-12-08); in British trade use "pollock" normally means *Pollachius pollachius* | named comparator — the source's word, not proven to be this species |
| B | Dutch | koolvis | Food and Friends *Gebakken koolvis* names koolvis fillets for this cut (fetched 2026-12-18) | this cut |
| D | Danish | mørksej (against lyssej) | Skagenfood: mørksej has a faint grey-pink cast, is lean, and has a stronger, more marked flavour than lyssej; good fried, grilled, breadcrumbed or baked (fetched 2026-12-08) | this cut; lyssej is the other species |
| D | Norwegian | sei | Godt.no and Godfisk use "sei" and "seifilet" for the fillet this cut describes (fetched 2026-12-08) | this cut |
| D | Swedish | sej, sejfilé, sejrygg | Köket.se uses sejfilé for the fillet and sejrygg for the bone-in back (fetched 2026-12-08) | this cut |

Two cautions belong with the table. The German "Seelachs" is not a salmon and the site says so itself;
"Alaska-Seelachs" is the other species and eat.de warns against the confusion in the same paragraph.
The Danish pair mørksej/lysej is a trade distinction between two *Pollachius* species, and the leaf
records which one a recipe means rather than translating "sej" loosely.

## Prominent recipes for this cut

### 1. Stekt sej med romsås och dillgurka (Swedish)
**Inspired by**: Tareq Taylor, Köket.se (TV4), *Kökets middag*;
https://www.koket.se/stekt-sej-med-romsas-och-dillgurka (fetched 2026-12-08, HTTP 200).
**Tradition**: Swedish home cooking — **Culinary Group D** (Swedish).
**Serves**: 4 · **Prep**: 10 min · **Cook**: 6 min · **Rest**: 2 min

**Ingredients**
- 600 g sejfilé, without skin
- 2 dl rye flour
- 50 g butter, 2 tbsp olive oil
- 1 lemon
- 2 tbsp lumpfish roe, 3 dl crème fraîche, 0.5 dl chives, 1 tsp Dijon mustard
- 1 bunch dill, 1 punnet garden cress, 1 cucumber
- Salt, pepper; boiled potatoes to serve

**Method**
1. Cut the fillet into portions, season, and rub in lemon zest and a few drops of juice; leave a few
   minutes.
2. Turn the pieces in rye flour.
3. Fry in butter and oil over medium-high heat about **3 minutes a side**, then rest on paper a couple
   of minutes.
4. Insert the probe into the thickest piece from the side while it rests if you want a reading.
5. **Pull temperature: not stated by source.**
6. *Final serving temperature: **not stated by source**.*
7. Stir the roe sauce cold; shave the cucumber and toss with dill and cress.

---

### 2. Ovnsbakt sei med kryddersmør (Norwegian)
**Inspired by**: Lise Finckenhagen, Godt.no (VG), published 2019-11-22;
https://www.godt.no/oppskrifter/fisk/9023/ovnsbakt-sei (fetched 2026-12-08, HTTP 200).
**Tradition**: Norwegian home cooking — **Culinary Group D** (Norwegian).
**Serves**: 4 · **Prep**: 15 min · **Cook**: 55 min · **Rest**: not stated by source

**Ingredients**
- 800 g seifilet
- 600 g potatoes, 400 g small tomatoes, mild olive oil, salt, ground pepper
- 100 g butter, 2 cloves garlic, 2 tsp grated fresh ginger, 2–3 tsp curry powder, 2–3 tsp paprika,
  1 tsp chilli powder, chopped parsley

**Method**
1. Roast the potatoes at **210 °C** for 25 minutes, add the tomatoes and roast 10 minutes more.
2. Lower the oven to **180 °C**, lay the fillet on the vegetables, season, and bake about **20 minutes**
   "or until the fish flakes at a light press".
3. Insert the probe into the centre of the thickest part before the fish goes in.
4. Sizzle the garlic, ginger and spices in the butter and spoon it over.
5. **Pull temperature: not stated by source.** The cue is the flake.
6. *Final serving temperature: **not stated by source**.*

---

### 3. Papillote de filet de lieu noir au fenouil et pamplemousse (French)
**Inspired by**: Manuella Chantepie and Pauline Guillet, Régal n°111, updated 2023-03-07;
http://www.regal.fr/recettes/poissons-crustaces-et-fruits-de-mer/papillote-de-filet-de-lieu-noir-au-fenouil-pamplemousse-et-sauce-au-beurre-1076629
(fetched 2026-12-08, HTTP 200).
**Tradition**: French home cooking — **Culinary Group B** (French).
**Serves**: 4 · **Prep**: 25 min · **Cook**: 8–10 min · **Rest**: not stated by source

**Ingredients**
- 4 lieu noir fillets
- 2 grapefruit, 2 small fennel bulbs
- 10 cl white wine
- 80 g salted butter
- Salt, pepper

**Method**
1. Heat the oven to **180 °C**. Segment the grapefruit over a bowl, slice the fennel finely.
2. Bag the fillets with the fennel and grapefruit, season, and seal.
3. Insert the probe through the bag into the thickest fillet.
4. Bake **8–10 minutes** depending on fillet thickness.
5. Reduce the wine and grapefruit juice by a third and whisk in cold butter.
6. **Pull temperature: not stated by source.**
7. *Final serving temperature: **not stated by source**.*

---

## How this fish behaves at temperature

The cut has two verified numbers from fetched sources and one older reference, and they disagree by a
few degrees — which is the useful part. eat.de states, for this species, **55 °C "schön glasig"** and
**60 °C "durchgegart"** (fetched 2026-12-08), and the 2026-10-26 ledger of this file records a Swedish
reference, godfisk.nu citing svenskfisk.se, giving **about 52 °C** for white fish such as cod, pollock
and saithe, +4 °C for a whole fish. Köket.se's grilled *sejrygg* gives a deliberate **37 °C** (fetched
2026-12-08), and Kochzauber's air-fryer recipe gives a **70 °C for at least 2 minutes** safety directive
(fetched 2026-12-18). The USDA safe minimum carried in the frontmatter is 63 °C.

What happens between those numbers is the same for every method in this cut. Saithe is roughly 78 %
water and 1–2 % fat, with a fine, short muscle fibre and very little connective tissue, so there is
almost no collagen to melt into gelatin and nothing to hold moisture once the proteins have tightened:

- **Around 50–55 °C** the myosin has set, the flesh turns from translucent to opaque and starts to
  flake. It is still very moist, and this is where the "glassy" reading comes from.
- **Around 60 °C** the fibres have contracted enough to press water out; the fillet is done and juicy,
  and the flake separates cleanly at a light press. Everything above this is a loss, not a gain.
- **Above 65–70 °C** the water that leaves is visible as a pool under the fish and in the pan. The
  flesh goes chalky and the flake breaks into dry shards instead of separating.
- **Smoking is the exception.** A cold-smoked fillet never reaches these temperatures in the kiln (FAO
  records 27 °C for 3–5 hours), and it is a cured product with its own salt and water rules rather than
  a cooked one.

Carryover is small but not zero: the fillet is thin, so 1–2 °C after it leaves the pan or the oven, and
the rest time in the frontmatter is 0–2 minutes. That is why the `well_done` band tops out at 68 °C
rather than running higher: on a fish this lean, the gap between "done" and "dry" is about five degrees.

## Method survey

`cooking_methods_researched: 0` records that the survey is still open. The 2026-12-18 pass searched the five declared methods (pan fry, oven bake, air fryer, smoker, grill) and logged what was found and rejected in each leaf. **Steam, poach, sous vide, oven broil, braise, boil and deep fry were not searched to a conclusion in this pass and no lead is claimed for them.** No new method leaf was created.

## Open gaps

1. **Smoker is still a stub (0 of 4 records).** Hot-smoked saithe searches in 2026-12-08 and 2026-12-18 found only general guides and FAO cold-smoking evidence, not a named recipe; a Nordic cookbook chapter is needed.
2. **Air fryer has 1 of 4 records** (Kochzauber, Group B), so its gate is open.
3. **Grill has 3 of 4 records** (British, Swedish, German); it needs one more tradition-distinct record and at least two more numeric sources before a consensus could be opened.
4. **Groups A and C are absent from every leaf**; saithe is a North Atlantic species and in-language searches returned no qualifying recipe.
5. **Numeric evidence is thin:** 2 of 12 records state a figure (37 °C chef exception in grill; 70 °C safety directive in air fryer), and none supports the 60 °C or 63 °C targets directly.
6. **Oven bake has 0 numeric sources** and its four records are all Group B or D.
7. **Method survey open:** steam, poach, sous vide, oven broil, braise, boil and deep fry were not searched to a conclusion; `cooking_methods_researched` stays 0.
8. **Earlier records were accepted as written and not re-fetched;** the 2026-12-08 records carry their original fetch dates.

## Data state and gaps

<!-- ledger-state: leaves=5 sources=4+4+1+0+3 = 12 methods=pan_fry,oven_bake,air_fryer,smoker,grill -->

State on 2026-12-18: five declared methods, five leaf files. pan_fry and oven_bake meet the collection floor (4 records each); grill holds 3; air_fryer holds 1; smoker is a searched-negative stub. The cut file itself holds three saved recipes (not counted as leaf records).

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `leaf_below_gate:smoker` | open | 0 records; searched negative 2026-12-08 and 2026-12-18 | M | a Nordic cookbook smoking chapter |
| `leaf_below_gate:air_fryer` | open | 1 record, Kochzauber Group B | M | three more qualifying records |
| `leaf_below_gate:grill` | open | 3 records, one numeric (37 °C) | M | one more tradition and two numeric sources |
| `groups_a_c_absent` | open | all records are Group B or D | L | no qualifying recipe in those traditions |
| `numeric_evidence_thin` | open | 2 of 12 records; no leaf has 3 numeric sources | M | chef or test-kitchen recipes with pull figures |
| `method_survey_open` | open | `cooking_methods_researched: 0` | L | search the undeclared methods to a conclusion |
