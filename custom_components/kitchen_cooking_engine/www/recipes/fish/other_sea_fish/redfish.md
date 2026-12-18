<!-- KCE:CUT
type: cut
slug: redfish
name: Redfish
name_sv: Uer
name_da: Rødfisk
category: fish
meat: other_sea_fish
cut_type: Other Sea Fish
culinary_groups: []
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- pan_fry
- pan_sear
- oven_bake
- grill
- smoker
- simmer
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
cooking_methods_researched: 0
quality_assessed: 2026-12-08
rest_time_min: 0
rest_time_max: 3
carryover_temp_c: 2
-->
# Redfish — Cut Overview

> **Which fish this file means.** Redfish here is the North Atlantic rockfish *Sebastes norvegicus*
> (golden redfish) and *S. mentella* (beaked redfish), family Sebastidae — the fish sold as
> *Rotbarsch* in Germany, *rødfisk* in Denmark, *uer* in Norway and Sweden, *sébaste* in France,
> *karmazyn* in Poland and 赤魚 (*akauo*) at Japanese fish counters. It is **not** the American
> "redfish" or red drum (*Sciaenops ocellatus*, a drum from the Gulf and South Atlantic coast), which
> is a different fish, a different cut and a different cooking tradition; no red drum source belongs
> in this file. The earlier version of this profile also listed the Swedish name *havskatt*, which is
> the wolffish (*Anarhichas lupus*) and has never been this cut; it is removed.

## Cut profile

Redfish is a deep-water rockfish of the North Atlantic, one of the commercially most important fish
in Scandinavia and Germany, sold year-round as fillet at fish counters across the region. Its flesh
is pink to white, moderately firm, with a coarse short grain and a mild, faintly sweet flavour; the
fat content is 3–5 g per 100 g, leaner than salmon but richer than cod. Fillets are usually thin,
10–20 mm, and often sold skinless, which matters because the skin is what holds a fillet together in
a pan or on a grate. The cut is cooked by pan-frying, searing, baking, grilling and hot smoking in
its home waters, and by simmering in Japan, where the same species group reaches the counter as
*akauo*. Its weakness is that it dries quickly once it is past the point of setting; its strength is
that it holds its shape and takes butter, miso, lemon and cream without losing its own taste.

## Styckesprofil

Uer är en djuphavsfisk från Nordatlanten, en av de kommersiellt viktigaste fiskarna i Skandinavien och
Tyskland, där den säljs året runt som filé. Köttet är rosa till vitt, måttligt fast, med grov kort
fiber och en mild, svagt sötaktig smak; fetthalten är 3–5 g per 100 g, magrare än lax men fetare än
torsk. Filén är oftast tunn, 10–20 mm, och säljs ofta utan skinn, vilket spelar roll eftersom skinnet
är det som håller ihop filén i en panna eller på ett galler. I sina hemmavatten tillagas detaljen
genom pannstekning, stekning på huden, ugnsbakning, grillning och varmrökning, och i Japan genom
kokning, där samma artgrupp når disken som *akauo* (赤魚). Svagheten är att den torkar snabbt när den
gått förbi stelningen; styrkan är att den håller formen och tar emot smör, miso, citron och grädde
utan att tappa sin egen smak.

## Research files by cooking method

| Method | Leaf file | Records | Numeric | Groups | Status |
|---|---|---|---|---|---|
| Pan fry | [redfish-pan_fry.md](./redfish-pan_fry.md) | 5 | 0 | A, B, D | ⚠️ 5 records, gate met; 0 numeric; Group C absent |
| Pan sear | [redfish-pan_sear.md](./redfish-pan_sear.md) | 5 | 3 | A, B, D | ⚠️ 5 records, gates met; Group C absent |
| Oven bake | [redfish-oven_bake.md](./redfish-oven_bake.md) | 5 | 1 | B, D | ⚠️ 5 records, gate met; numeric below gate; Groups A and C absent |
| Grill | [redfish-grill.md](./redfish-grill.md) | 4 | 2 | A, B, D | ⚠️ 4 records, gate met; numeric below gate; Group C absent |
| Smoker | [redfish-smoker.md](./redfish-smoker.md) | 0 | 0 | — | ❌ Searched-negative stub; no weighed hot-smoking recipe found |
| Simmer | [redfish-simmer.md](./redfish-simmer.md) | 4 | 0 | A, D | ⚠️ 4 records (new leaf), gate met; Groups B and C absent |
| **Total** | **6 leaf files** | **23** | **6** | **A, B, D** | 5 methods with records; 1 searched-negative stub; Group C absent everywhere |

> **Note on the pan_fry temperatures.** The 2026-12-18 pass re-fetched the four earlier `pan_fry`
> pages and replaced their unsourced 60 °C / 140 °F pull and 62 °C serving claims with `not stated by
> source` and each page's own cue. Those figures should not be read as evidence.

## Names for this cut in other languages — reference index

Every name below comes from a page fetched for this cut on 2026-12-08 or 2026-12-18. It is the search
key for the next pass, not a glossary, and the status column says what the source itself shows.

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | German | Rotbarsch, Rotbarschfilet | eat.de bakes "Rotbarschfilets" as fillets and never states a species or another name; gutekueche.de sells "Rotbarschfilet, frisch" the same way (both fetched 2026-12-08) | this cut |
| D | Danish | rødfisk | Arla titles a whole-fish recipe "Rødfisk med lun salat" and gives skinless "rødfiskefilet" as the alternative, about 500 g (fetched 2026-12-08) | this cut |
| D | Swedish | uer, uerfilé | Köket.se titles a *Sveriges mästerkock* dish "Uer" and lists "150 g uer, delad i två portionsbitar" (fetched 2026-12-08) | this cut |
| D | Norwegian | uer, uerfilet | Godfisk (Norges sjømatråd) writes "Ta skinnet av uerfiletene" and bakes them on vegetables; its quantities are behind a control the fetch did not reach (fetched 2026-12-08) | this cut |
| B | French | sébaste, dorade sébaste | CuisineAZ titles the dish "Dorade sébaste entière au four" and glosses the fish as "également appelé un sébaste", white flesh, slightly rosy skin (fetched 2026-12-08) | this cut |
| B | French (Canada) | sébaste | Aliments du Québec names Québec sébaste from the Gulf of St Lawrence, "reconnaissable à sa peau rouge et à ses grands yeux" (fetched 2026-12-08) | this cut |
| D | Polish | karmazyn | DoradcaSmaku and mamawkuchni both cook "karmazyn" / "filety z karmazyna" and neither states a species or a cutting line (both fetched 2026-12-08) | comparator — the Polish trade name for Sebastes, but no source fetched here proves the species |
| D | Russian | морской окунь | Shuba.life titles "Филе морского окуня, тушеное с картофелем и овощами" and gives no species line; the Russian name also covers sea bass (fetched 2026-12-18) | comparator — the Russian name for sea perch/redfish; species not stated |
| A | Japanese | 赤魚 (*akauo*), 赤魚切身 | Co-op Kobe sells "骨取り赤魚切身" for a foil-grill; Ajinomoto, デリッシュキッチン and macaroni publish "赤魚の煮付け" with no species line (fetched 2026-12-08 and 2026-12-18) | comparator — the Japanese counter name for red-fleshed Sebastes, species not stated by the sources |
| B | Spanish | gallineta | PequeRecetas and alsurdelsur.net both cook "gallineta" but name no species; in Spain the word is used for *Helicolenus dactylopterus* as well (search snippets 2026-12-08, pages not used) | named comparator — **not** used as a source, because the species is not established |

Two cautions belong with the table. The Japanese 赤魚 is a market name — literally "red fish" — and the
pages fetched here never say which *Sebastes* it is, so the index records it as a comparator and
not as this cut. The Spanish *gallineta* is the sharper warning: it is the word a Spanish fishmonger
uses for a fish that may be neither this species nor this family, and nothing in this file rests on it.

## How the flesh behaves, and what the sources say about temperature

The cut's own safe figure is 63 °C, from the USDA tables in the frontmatter, and its `well_done`
target sits at the same number. What the fetched sources say around that figure is more useful than
the figure itself:

- **Below about 50 °C** the flesh is still glassy at the centre and the fibres have not set. A Swedish
  television chef pulls it here on purpose, for a warm starter served with dill mayonnaise — the fish
  is just set at the edges and soft through the middle (Köket.se, Adam Lund, fetched 2026-12-08).
- **Around 54–60 °C** is where a German barbecue guide places this fish: 54 °C as the translucent
  point, 60 °C as done, with the general statement that fish is "glasig" at 50–59 °C and "durch" at
  60–62 °C (Grillfürst, fetched 2026-12-08). At this point the flesh separates into flakes with
  gentle pressure and the coarse grain is at its most visible.
- **At 63 °C**, the cut's own target, the flake is clean and the fish is still moist; this is the
  point the project's safe-temperature table selects, and it is the default for a reason.
- **At 71 °C and above** the muscle fibres have contracted hard: the flakes break rather than part and
  the fish reads dry. A Québec teaching kitchen publishes 71 °C as its doneness figure (Aliments du
  Québec, chef Aymeric Pillaud, fetched 2026-12-08), which is a food-safety-led number rather than a
  texture one, and the 21 °C spread between that and the Swedish 50 °C is the widest disagreement in
  this cut's sourced material.
- **The fat renders early and is not the limiting factor.** At 3–5 % fat there is too little of it to
  baste the flesh from inside; what protects the fish is the skin, the pan fat, or a liquid — which is
  why the baked and grilled sources all keep the fish covered or skin down, and why the smoked forms
  of this fish in the Nordic trade are sold as a preserved product rather than cooked to a number.

Smoking is where this file is thinnest: *Rotbarsch*, *rødfisk* and *uer* are all hot-smoked
commercially in Germany and Scandinavia, but no fetched source cooked this specific fish in a smoke
box — the Swedish and Danish smoking pages found describe salmon, trout or generic fish, and the
German hot-smoking booklet from Deutsche See describes the process (60–100 °C chamber) without a
redfish recipe.

## Summary

Redfish is cooked here by pan frying, pan searing, oven baking, grilling, hot smoking and simmering.
The five leaves with records hold **23 records** across culinary groups A, B and D; the `smoker`
leaf is a searched-negative stub. The 2026-12-18 pass added the new `simmer` leaf (three Japanese
home recipes and one Russian-language Ukrainian recipe), expanded `pan_sear` (Spanish numeric record
and Japanese sauté) and `grill` (Swedish and Danish records), added an American numeric oven-bake
record, and corrected the unsourced temperature claims in the earlier `pan_fry` records to `not stated by source`. `cooking_methods_researched` stays 0 because the
method survey is open; Group C is absent from every leaf with records and the smoker leaf still has
no recipe.

## Collection status

| Item | Value |
|---|---|
| Records | 23 across five leaves (pan_fry 5, pan_sear 5, oven_bake 5, grill 4, simmer 4) + smoker stub 0 |
| Method leaves | 6 files, all registered in `methods:` (five with records, one searched-negative stub) |
| Culinary groups | A, B, D across the leaves; Group C absent; cut own recipes `[]` |
| Numeric sources | 6 (pan_sear 3, oven_bake 1, grill 2) |
| Non-numeric comparators | 17 (pan_fry 5, pan_sear 2, oven_bake 4, grill 2, simmer 4) |
| Reviewer sign-off | signed off 2026-12-18 (0 items) |

`cooking_methods_researched` is **0**: the 2026-12-18 pass added `simmer` as a sixth method. **Steam**,
**sous vide**, **air fryer**, **oven broil**, **braise** and **deep fry** were not searched to a
conclusion in this pass and no lead is claimed for them.

## Method survey

`cooking_methods_researched: 0` records that the survey is still open. The declared methods are now
`pan_fry`, `pan_sear`, `oven_bake`, `grill`, `smoker` and `simmer`. The 2026-12-18 pass searched the
missing simmer material and added the leaf; the smoker method still has only a searched-negative
stub. **Air fryer**, **oven broil**, **braise**, **deep fry**, **steam** and **sous vide** were not
searched to a conclusion.

## Open gaps

1. **Smoker has a stub and no recipe.** No weighed hot-smoking recipe for redfish (*Sebastes*) was
   found in Swedish, Norwegian, Danish, German, English or Korean searches on 2026-12-08 and
   2026-12-18; German and Nordic trade products are attested, but a named smokehouse's recipe sheet
   is still needed to close the leaf.
2. **Group C is absent from every leaf with records.** No Turkish, Arabic, Persian, North African or
   other Group C redfish recipe was found for any method in this pass; *kalkan* in Turkish is turbot,
   not redfish.
3. **Only `pan_sear` reaches the three-numeric analysis gate.** `pan_sear` has 3 numeric of 5; `grill`
   has 2 of 4; `oven_bake` has 1 of 5; `pan_fry` and `simmer` have 0; `smoker` has none. The smoker,
   grill, oven bake, pan fry and simmer leaves need more numeric sources before a consensus range can
   be stated.
4. **The doneness conflict stays open.** Numeric sources range from 50 °C (Swedish pan sear) and
   54–60 °C (German grill) to 63 °C (Spanish pan sear, American oven bake) and 71 °C (Québec pan
   sear), against the cut's `well_done` target of 63 °C; the cut's `medium_rare` and `medium` levels
   match the lower end.
5. **`simmer` is dominated by one tradition.** Three of its four records are Japanese and one is
   Russian-language Ukrainian; a Chinese or Korean recipe with full quantities and a species line
   would strengthen it, and Groups B and C are absent.

## Data state and gaps

<!-- ledger-state: leaves=6 sources=23 silent=0 silent_leaves=1 methods=pan_fry,pan_sear,oven_bake,grill,smoker,simmer -->

State on 2026-12-18: six leaf files (five with records, one searched-negative stub), 23 records,
6 numeric sources, 17 non-numeric comparators, and culinary groups A, B and D across the leaves
(the cut itself has no own recipes, so `culinary_groups: []`). Group C is absent everywhere.

| gap | status | evidence | effort | yield |
|---|---|---|---|---|
| `smoker_no_recipe` | searched-negative | stub with 0 records after 2026-12-08 and 2026-12-18 searches | L | a named smokehouse's redfish recipe |
| `group_c_absent` | searched-negative | no Group C record in any leaf | L | one Group C redfish recipe |
| `numeric_below_gate` | open | only pan_sear has 3 numeric; grill 2, oven_bake 1, pan_fry 0, simmer 0 | M | numeric sources for the open leaves |
| `simmer_single_tradition` | open | three Japanese records and one Russian-language Ukrainian record | M | a Chinese or Korean simmer recipe with quantities |
