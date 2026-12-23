<!-- KCE:CUT
type: cut
slug: pheasant_leg
name: Pheasant Leg
name_sv: Fasanlår
name_da: Fasanlår
category: poultry
meat: pheasant
cut_type: Pheasant
culinary_groups: [A, B, C, D]
usda_safe_c: 74
usda_safe_f: 165
recommended_doneness: well_done
methods:
- braise
- confit
- oven_roast
- pan_fry
- pressure_cooker
- sous_vide
doneness:
- name: medium
  target_c: 63
  target_f: 145
  min_c: 60
  min_f: 140
  max_c: 66
  max_f: 150
  usda_safe: false
- name: medium_well
  target_c: 68
  target_f: 155
  min_c: 66
  min_f: 150
  max_c: 71
  max_f: 160
  usda_safe: false
- name: safe
  target_c: 74
  target_f: 165
  min_c: 74
  min_f: 165
  max_c: 78
  max_f: 172
  usda_safe: true
- name: well_done
  target_c: 80
  target_f: 176
  min_c: 78
  min_f: 172
  max_c: 86
  max_f: 187
  usda_safe: true
  recommended: true
cooking_methods_researched: 6 # 2026-12-23: 6 counted methods have a leaf (braise, confit, oven_roast, pan_fry, pressure_cooker, sous_vide); air_fryer, boil, charcoal_grill, cure, deep_fry, grill, oven_bake, oven_broil, poach, salt_bake, saute, simmer, slow_cooker, smoker, steam, stir_fry and whole_roast surveyed as honest negatives
quality_assessed: 2026-12-23
rest_time_min: 10
rest_time_max: 15
carryover_temp_c: 2
-->
# Pheasant Leg — Cut Overview

## Cut profile

The pheasant leg is the dark half of the bird: the drumstick and the thigh, taken off whole or as a
leg-and-thigh piece, with a thin skin, almost no fat under it, and a set of long tendons running the
length of the drumstick. It is the part of a pheasant that does not respond to fast heat. Where the
breast is done in half an hour and punished by a minute too long, the leg is still chewy at that
point and only becomes pleasant when its collagen and tendons have been given time. That single fact
organises the six leaves: confit buries the leg in fat, braise and the pressure cooker simmer it in
liquid, sous vide holds it at one temperature for hours, and only the oven and the frying pan put it
on a plate inside an hour — which is why those two are for young birds and the pale, sliceable leg,
and the other four for old ones and the shreddable one.

A pheasant works for a living, and an old cock bird's legs are tougher and more flavourful than a
pen-reared hen's; both traditions here scale their time to the bird's age rather than to its weight.
There is one hard limit worth stating: no amount of cooking dissolves the leg's tendons completely,
so the meat is usually shredded off the bone or served on it with the tendons pulled out, not carved
into neat slices. That is a texture endpoint, not a temperature, and the doneness bands in this
file's front matter are the app's convention for the moments a cook might probe the thigh, not a
consensus the sources state.

**What this cut holds.** Six method leaves and **30 counted records** on **30 distinct URLs**, across
four culinary groups (A ×2, B ×22, C ×1, D ×5). The old cut held six leaves in the old format —
`braise` (5), `confit` (4), `oven_roast` (6), `pan_fry` (3, marked partial), `pressure_cooker` (4)
and `sous_vide` (5), 27 records in all — with `cooking_methods_researched: 1` and no
`culinary_groups`. All six leaves are now in the current format, their HEAD records kept verbatim
under the trust rule with one `**Tradition**` line added to each. Three records were added on fetched
sources: `braise` record 6 (Japanese, Group A) and `pan_fry` records 4 and 5 (British, Italian),
lifting `pan_fry` from 3 records to 5 and from partial to floor-met. Seventeen sibling methods are
honest negatives with no leaf: `air_fryer`, `boil`, `charcoal_grill`, `cure`, `deep_fry`, `grill`,
`oven_bake`, `oven_broil`, `poach`, `salt_bake`, `saute`, `simmer`, `slow_cooker`, `smoker`, `steam`,
`stir_fry` and `whole_roast` (not in `methods:`).

**Relationship to sibling cuts and URL overlap.** The sibling pheasant cuts own the breast
(`pheasant_breast`) and the whole bird (`pheasant_whole`); this cut counts the leg and thigh, on or
off the bone. One counted HEAD record shares its URL with another pheasant leaf, carried from HEAD
and declared here: `sous_vide` record 1 (stefangourmet.com/2016/12/14) is also counted in
`pheasant_breast-sous_vide.md`. The three new URLs (cookingloverskitchen.com 2014/01/22,
deliciousmagazine.co.uk and michelecarbone.org) were checked against `www/recipes/` on 2026-12-23 and
appear nowhere else in the tree.

**Temperature targets and numeric convention.** The four HEAD bands are unchanged: `medium`
(**60–66 °C, target 63 °C**), `medium_well` (**66–71 °C, target 68 °C**), `safe` (**74–78 °C, target
74 °C / 165 °F**) and `well_done` (**78–86 °C, target 80 °C**), with `usda_safe_c: 74` /
`usda_safe_f: 165` and `recommended_doneness: well_done`. Any printed meat figure below 74 °C or
above 86 °C is flagged; a figure in 74–78 °C is inside `safe`, 78–86 °C is inside `well_done` and
165 °F is read as the cut's own 74 °C floor and is not flagged. A **numeric source** prints a pull or
core figure **and** a separate served or rested figure; a single internal figure is counted as
**pull/core**; a water-bath figure as **bath**; none as **no figure**. There are **0 numeric
sources**, **0 pull/core figures**, **5 bath figures** (all `sous_vide`) and **25 records with no
figure** (0 + 0 + 5 + 25 = 30). No leaf reaches the 3-source numeric gate, so every leaf keeps
`## Temperature evidence — the consensus gate is not met` and no `## Temperature consensus` is open.
**0 records are flagged.** Pot, oven, stock, oil and fat temperatures are medium figures and are not
counted as meat figures; the Japanese 75 °C in `pressure_cooker` record 2 is a quoted national safety
guideline and is not counted as a recipe meat figure either.

**Probe placement across the leaves.** The HEAD records name no source probe placement: `braise`
records 1–4 (record 2 gives only a stock temperature) and all four `confit` records carry no probe
step (kept verbatim under the trust rule and recorded in those leaves); the other records carry a
probe sentence naming the thickest part of a thigh or leg, and no record in this cut prints a source
probe placement.

## Styckesprofil

Fasanens lår är fågelns mörka halva: klubban och låret, tagna av i ett stycke eller som lår med
klubba, med tunt skinn, nästan inget fett under skinnet och långa senor som löper genom klubban. Det
är den del av fasanen som inte svarar på snabb värme. Bröstet är klart på en halvtimme och straffas
av en minut för mycket, medan låret fortfarande är segt då och bara blir trevligt när bindväv och
senor fått tid. Det enda faktumet organiserar de sex metodfilerna: confit lägger låret i fett,
brässering och tryckkokaren låter det sjuda i vätska, sous vide håller det på en temperatur i timmar,
och bara ugnen och stekpannan lägger det på tallriken inom en timme — därför är de två för unga
fåglar och det skärbara låret, och de fyra andra för gamla fåglar och det trådiga.

En fasan arbetar för sin föda, och en gammal tupp har segare och smakrikare lår än en uppfödd höna;
båda traditionerna skalar tiden efter fågelns ålder snarare än efter vikten. En gräns är värd att
säga rakt ut: ingen koktid löser upp lårets senor helt, så köttet plockas vanligen av benet eller
serveras på det med senorna utdragna — det skivas inte i fina skivor. Det är en känsla i köttet och
ingen temperatur, och temperaturstegen i filens frontmatter är appens konvention för de punkter där
en kock kan tänkas sticka termometern i låret, inte en samstämmighet som källorna uttrycker.

## Behaviour across temperatures

| Core temperature | What the leg does |
|---|---|
| 60–66 °C | Pink at the bone, tendons tight and chewy; the meat is safe only by the whole-muscle surface rule, and it is not what any source here aims for. |
| 68–74 °C | Cooked through and still firm; the leg is edible but the tendons have not given way. |
| 78–86 °C | The band the confit and braise sources reach by time rather than by probe: the meat comes away from the bone and shreds. |
| Above 90 °C in the fat or liquid | The cooking medium of both leaves; the meat itself does not go above the boiling point of its own moisture. |

## Safety

USDA treats pheasant as poultry: 74 °C in the innermost part of the thigh and the thickest part of
the breast. The confit, braise, sous-vide and pressure-cooker sources reach and pass that figure by cooking
for hours in fat at 80–90 °C, in liquid at a bare simmer or under pressure, so the safety point is
met long before the texture point — the leaves here record the sources' own cues rather than a
probe figure, because none of them states one.

## Names for this cut in other languages

| Language | Term | Source |
|---|---|---|
| Danish | fasanlår | DR, "Fasanlår med grønkål og Madeira"; https://www.dr.dk/mad/opskrift/fasanlar-med-gronkal-og-madeira · Foodfanatic, "Confit af fasanlår og farseret fasanbryst"; https://www.foodfanatic.dk/confit-fasan-farseret-fasanbryst |
| French | cuisses de faisan | Radio-Canada Mordu (ITHQ), "Cuisses de faisan façon coq au vin"; https://ici.radio-canada.ca/mordu/recettes/3756/cuisses-faisan-facon-coq-vin |
| German / Austrian | Keulen (die Keulen) | frankfurt-tipp.de, "Fasan aus dem Ofen" — "Zuerst die Brust servieren, die Keulen derweil im abgeschalteten Ofen nachgaren lassen"; https://www.frankfurt-tipp.de/rezepte/s/rezept/fasan-aus-dem-ofen.html |
| English | pheasant legs | Forager Chef, "Braised Pheasant Legs in Morel Sauce"; https://foragerchef.com/braised-pheasant-legs-with-morels-and-asparagus/ |
| Hungarian | fácáncomb | Mesterszakács, "Fűszervajas fácáncombok sütőzacskóban sütve" — "**4 fácáncomb**" and "A fácáncombokat besózzuk … Bőrüket újjal alányúlva föllazítjuk": the leg-and-thigh piece with the skin on, four to a recipe |
| Italian | cosce di fagiano | Alimenta Italy, "Fagiano in umido con funghi porcini" — "**4 cosce di fagiano**" browned whole in a casserole: the leg as a braising piece, four to a recipe |
| Japanese | キジもも肉 (kiji momoniku); モモ肉 | お料理ダイスキ！ — "キジ（鶏）モモ肉の生ハム包み", "腿肉は関節で上モモとドラムスティックに切り離します"; https://cookingloverskitchen.com/2014/01/22/%E3%82%AD%E3%82%B8%EF%BC%88%E9%B6%8F%EF%BC%89%E3%83%A2%E3%83%A2%E8%82%89%E3%81%AE%E7%94%9F%E3%83%8F%E3%83%A0%E5%8C%85%E3%81%BF |
| Swedish | fasanlår | Mat & Vänner, "Bräserad bröstfilé och lår av fasan med varm sallad" — "4 fasanbröst på skrov / **4 fasanlår**" in the ingredient list; https://matochvanner.se/recept/braserad-brostfile-och-lar-av-fasan-med-varm-sallad · Svensk Jakt, "Fasan Provençale" — "2 fasaner, utskurna lår och bröst", with *lårbitarna med ben* in the method; https://svenskjakt.se/viltsmak/fasan-provencale | this cut |

The Swedish compound **fasanlår** is attested: Mat & Vänner writes it as an ingredient quantity (*4
fasanlår*) and Svensk Jakt uses *lårbitarna med ben* for the same piece. The earlier note that no
Swedish source used the word was true of the pages read then and is superseded by these two; the
label is no longer flagged.

## Prominent recipes

### Confit af fasanlår (Madentusiasten, Denmark)
Legs salted 3–6 hours, then covered in duck fat and cooked at 150 °C for 2–2½ hours until the meat
falls from the bone, finished crisp in a hot oven and served with a port sauce and the roasted
breast. https://madentusiasten.dk/fasan-med-portvinssauce (fetched 2026-12-06)

### Braiseret fasanlår (berGGHolts, Denmark)
Legs salted three hours, braised at about 70 °C for four hours in a pheasant stock, then grilled
briefly for crisp skin. https://bergholts.dk/fasan (fetched 2026-12-06)

### Cuisses de faisan rôties (Cailles de Chanteloup, France)
Four legs rubbed with olive oil and seasoned, coloured skin-side down in a pan, then roasted at
180 °C for 20–30 minutes in a dish with two spoonfuls of water, basted with their own juices.
https://caillesdechanteloup.fr/nos-recettes/recettes-de-faisan/cuisses-de-faisan-roties (fetched
2026-12-06)

### Fasan Provençale (Christer Eklund, Svensk Jakt, Sweden)
Two pheasants parted into legs and breasts, browned in oil and butter and finished in the pan —
breasts about five minutes a side, the bone-in legs longer — judged by clear juices rather than by a
probe, then one minute at 170 °C under sliced garlic butter so that it melts over the meat.
https://svenskjakt.se/viltsmak/fasan-provencale/ (fetched 2026-12-06)

### Fagiano in umido con funghi porcini (Alimenta Italy, Italy)
Four legs browned in olive oil and finished in a covered casserole with porcini, white wine, a little
tomato and rosemary for about an hour and a half, until the meat is tender and the sauce reduced — the
leaf's first Italian braise, and the plainest version of the method in the cut.
https://www.alimentaitaly.com/magazine/secondi/fagiano-idee-ricette (fetched 2026-12-11)

### Fűszervajas fácáncombok sütőzacskóban (Mesterszakács, Hungary)
Four legs with the skin loosened and packed with a garlic, mustard, lemon and parsley butter, sealed
into an oven bag and roasted at 180 °C (165 °C fan) for a good hour. The bag and the butter under the
skin are, in the source's own words, what keep this very lean leg from drying.
https://mesterszakacs.hu/recept/fuszervajas-facancombok-sutozacskoban-sutve-1032 (fetched 2026-12-11)

### Cuban mojo pheasant legs (Roger Seddon, Countryside Alliance)
Four legs marinated overnight in a mojo of orange, lime, garlic, cumin, oregano, mint and coriander,
then baked skin down for 15 minutes at 180 °C fan, turned, basted and baked 15 minutes more — the
cut's only Group C recipe, and the one that shows the leg taking a Caribbean marinade without any
of the fat or liquid the northern methods add.
http://www.countryside-alliance.org/library/cuban-mojo-pheasant-legs (fetched 2026-12-06)

## Research files by cooking method

| Method | Leaf file | Status |
|---|---|---|
| Braise | `pheasant_leg-braise.md` | 6 records (A1, B4, D1), 0 numeric, 0 pull/core, 0 bath, 6 none, 0 flagged — 6-record ceiling met; rebuilt old leaf (5 HEAD records kept verbatim with one Tradition line each; 1 added: Yu, cookingloverskitchen.com, Group A, 2026-12-23); Group C absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Confit | `pheasant_leg-confit.md` | 4 records (B3, D1), 0 numeric, 0 pull/core, 0 bath, 4 none, 0 flagged — 4-record floor met; rebuilt old leaf (4 HEAD records kept verbatim with one Tradition line each); Groups A, C absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Oven Roast | `pheasant_leg-oven_roast.md` | 6 records (B5, C1), 0 numeric, 0 pull/core, 0 bath, 6 none, 0 flagged — 6-record ceiling met; rebuilt old leaf (6 HEAD records kept verbatim with one Tradition line each); warning and search log corrected from 5/5 to 6/6 (Mesterszakács); Group A absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Pan Fry | `pheasant_leg-pan_fry.md` | 5 records (B3, D2), 0 numeric, 0 pull/core, 0 bath, 5 none, 0 flagged — 4-record floor met (partial warning lifted); rebuilt old leaf (3 HEAD records kept verbatim with one Tradition line each; 2 added: delicious. magazine UK, Michele Carbone Italian tradition, 2026-12-23); Groups A, C absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Pressure Cooker | `pheasant_leg-pressure_cooker.md` | 4 records (A1, B3), 3 traditions, 0 numeric, 0 pull/core, 0 bath, 4 none, 0 flagged — 4-record floor met in count, four-tradition row short by one; rebuilt old leaf (4 HEAD records kept verbatim with one Tradition line each); Japanese 75 °C is a quoted safety guideline; Groups C, D absent; `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Sous Vide | `pheasant_leg-sous_vide.md` | 5 records (B4, D1), 0 numeric, 0 pull/core, 5 bath, 0 none, 0 flagged — 4-record floor met; rebuilt old leaf (5 HEAD records kept verbatim with one Tradition line each); Groups A, C absent; record 1 URL shared with `pheasant_breast-sous_vide.md` (declared); `## Temperature evidence — the consensus gate is not met`, no consensus (2026-12-23) |
| Air Fryer | — (no leaf) | Honest negative: only an anonymous content-farm card (thecraftsandkitchen.com) and whole-bird air-fryer pages (eatgame.co.uk, recipethis.com, projectupland.com); no 4 qualifying leg records (2026-12-23) |
| Boil | — (no leaf) | Honest negative: no boiled pheasant leg recipe found; Japanese hot-pot material (jingisu.com, 10000recipe) uses whole bird pieces or is technique-only (2026-12-23) |
| Charcoal Grill | — (no leaf) | Honest negative: no leg-on-charcoal recipe; grill leads are ember, pellet or gas cards only (2026-12-23) |
| Cure | — (no leaf) | Honest negative: no cured pheasant leg recipe found; the salt cures found are confit steps in the confit leaf (2026-12-23) |
| Deep Fry | — (no leaf) | Honest negative: leads — Great British Chefs fried pheasant (The Jugged Hare, UK, 165 °C, 8–12 min, jointed bird incl. legs), Project Upland Kansas Fried Pheasant (US, 350 °F, legs 12 min), note.com tatsuta-age (JP, no quantities), Honda フライドキジ (JP, キジ肉 not leg); two traditions with quantities, fewer than 4 (2026-12-23) |
| Grill | — (no leaf) | Honest negative: leads — Modern Huntsman grilled pheasant leg (US, Danny Christensen, 250 °F embers, 2 h), azado.ch Fasan grillieren (CH, Kevin Deak, legs 75–80 °C), plus the HEAD dvo database entry (no named author); two traditions, fewer than 4 (2026-12-23) |
| Oven Bake | — (no leaf) | Honest negative: no separate oven-bake leg recipe set distinct from oven_roast; braise and roast leads are in their leaves (2026-12-23) |
| Oven Broil | — (no leaf) | Honest negative: the broiler is used only as a short finish for skin; no leg broil recipe found (2026-12-23) |
| Poach | — (no leaf) | Honest negative: leads are mostly British whole-bird poaches (The Field, Delia Smith, Great British Food Awards, Country Life) plus US Food for Hunters Vietnamese-style whole bird and glutenfree-bread.com star-anise legs; two traditions, fewer than 4 (2026-12-23) |
| Salt Bake | — (no leaf) | Honest negative: no salt-crust pheasant leg recipe found (2026-12-23) |
| Saute | — (no leaf) | Honest negative: treated under `pan_fry`; no separate sauté leg set (2026-12-23) |
| Simmer | — (no leaf) | Honest negative: simmered leg dishes are the braise leaf; no separate simmer-only recipe set (2026-12-23) |
| Slow Cooker | — (no leaf) | Honest negative: Realtree pheasant leg and tasso ham jambalaya (US, Michael Pendley) is one tradition; Allrecipes and The Spruce Eats cards are the same US tradition; fewer than 4 (2026-12-23) |
| Smoker | — (no leaf) | Honest negative: leads — SCHEELS brined pheasant legs (US, 225 °F, internal 200 °F) and Le Marquier smoked pheasant (FR publication, 135 °C, "breasts or legs", loose quantities); two traditions and loose quantities, fewer than 4 (2026-12-23) |
| Steam | — (no leaf) | Honest negative: no steamed pheasant leg recipe found; Japanese shabu-shabu and hot-pot material is whole bird (2026-12-23) |
| Stir Fry | — (no leaf) | Honest negative: no stir-fried pheasant leg recipe found; the Japanese teriyaki pan-fry lead has no quantities (2026-12-23) |
| Whole Roast | — (no leaf) | Honest negative: whole-bird method (`pheasant_whole`) (2026-12-23) |
| Reviewer sign-off | — | see timeline (2026-12-23) |

## Open gaps

### Improvement priorities

1. **Groups A and C are thin.** Groups after this pass: A ×2 (braise record 6, Japanese; pressure_cooker
   record 2, Japanese), B ×22, C ×1 (oven_roast record 5, Cuban tradition), D ×5. Group A has two
   records in two leaves only; Group C is a single oven_roast record. Searches in Turkish, Chinese,
   Korean, Japanese, Russian and Polish on 2026-12-23 returned no further leg recipe with quantities;
   the absences are unproven, not proven negative.
2. **Numeric evidence is empty.** 0 numeric sources, 0 single pull/core meat figures, 5 bath figures
   (all `sous_vide`) and 25 records with no figure. No leaf reaches the 3-source numeric gate. The
   Japanese 75 °C (`pressure_cooker` record 2) is a quoted safety guideline and the Japanese low-temp
   roast (note.com/kemono_hunters, 65 °C internal, no quantities) is held as a lead.
3. **Traditions short in one leaf.** `pressure_cooker` holds 4 records from 3 traditions (the
   four-tradition row is short by one); the other five leaves meet the 4-tradition rule.
4. **Thin groups per leaf.** `braise` A ×1, B ×4, D ×1; `confit` B ×3, D ×1; `oven_roast` B ×5,
   C ×1; `pan_fry` B ×3, D ×2; `pressure_cooker` A ×1, B ×3; `sous_vide` B ×4, D ×1.
5. **Honest negatives (17, no leaf, not in `methods:`).** `air_fryer`, `boil`, `charcoal_grill`,
   `cure`, `deep_fry`, `grill`, `oven_bake`, `oven_broil`, `poach`, `salt_bake`, `saute`, `simmer`,
   `slow_cooker`, `smoker`, `steam`, `stir_fry`, `whole_roast`. Reasons and leads are in the
   Research-files table above. `grill`, `deep_fry`, `poach`, `smoker` and `slow_cooker` have leads
   that fall short of 4 records or 4 traditions; a future pass can re-open them.
6. **Old records not re-opened.** The 27 HEAD records were kept verbatim under the trust rule with
   one `**Tradition**` line each; their pages were not fetched again on 2026-12-23 except where a new
   record was added. `braise` records 1, 3 and 4 and all four `confit` records carry no probe step;
   this is recorded in the leaves rather than altered.
7. **Cross-cut overlap.** `sous_vide` record 1 (stefangourmet.com/2016/12/14) is counted in both
   `pheasant_leg-sous_vide.md` and `pheasant_breast-sous_vide.md`; carried from HEAD and declared in
   the cut.
8. **Searches not run to depth.** No Arabic, Persian or Hebrew (Group C) query was run for most
   methods; `air_fryer`, `steam` and multicooker methods were checked with one or two queries only.

### From HEAD (kept as history)

The text below is the HEAD `## Open gaps` section, kept verbatim as history of the 2026-12-06 pass.
Its points are superseded by this pass: all six leaves are rebuilt in the current format, three
records are added, the warnings and counts are corrected, and the evidence, Research-files table and
Open gaps above replace these notes.

### Improvement priorities

1. Six methods now have leaves. Two are still short: `pan_fry` has three sources from three
   traditions and `pressure_cooker` has four sources from three, so both miss the four-tradition row
   and say so. Neither was padded to reach it.
2. Grill is still the open lead: a recipe-database entry for pancetta-wrapped grilled legs exists and
   the Swedish and Danish magazines describe grilling the bird, but no authored grilled-leg recipe
   with quantities has been fetched, so it is recorded rather than registered.
3. No leaf of the six states a numeric source that gives both a pull temperature and a numeric
   serving temperature, so no `## Temperature consensus` is open anywhere in the cut; the sous-vide
   leaf comes closest, with bath temperatures but no internal ones. The gap is a corpus fact about how
game-bird legs are written, recorded in each leaf.
4. Culinary Group A is represented in the pressure-cooker leaf only (the Japanese hunter's guide) and
   Group C now has one source, the Cuban mojo legs in `oven_roast`; the in-language searches and what
   they returned are logged in each leaf rather than left as an assumption.
5. No separate pheasant-thigh cut is warranted: every source read treats leg and thigh as one piece
   (*legs and thighs*, *cuisses*, *fasanlår*), and the only split any source makes is the Austrian one
   between the upper leg used for roasting and the lower leg that goes into the fond — which is a
   butchery instruction for this cut, not a cut of its own.
