<!-- KCE:CUT
type: cut
slug: redfish
name: Redfish
name_sv: Uer
name_da: Rødfisk
category: fish
meat: white_fish
cut_type: White Fish
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: well_done
methods:
- pan_fry
- pan_sear
- oven_bake
- grill
- smoker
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
improvement_potential: 1918
cooking_methods_researched: 1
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

| Method | Leaf file | Status |
|--------|-----------|--------|
| Pan fry | [redfish-pan_fry.md](./redfish-pan_fry.md) | ✅ Complete — 4 sources (B: DE, AT, AU; D: DK), CONFORMS TO TOR (2026-05-31); its stated 60 °C pull is an inferred figure, see the note below |
| Pan sear | [redfish-pan_sear.md](./redfish-pan_sear.md) | ⚠️ Partial — 3 sources (D ×2, B), 2 numeric (SE 50 °C, QC 71 °C), Group A and C missing (2026-12-08) |
| Oven bake | [redfish-oven_bake.md](./redfish-oven_bake.md) | ⚠️ Partial — 4 sources, 4 traditions (B ×3, D), **0 numeric** (2026-12-08) |
| Grill | [redfish-grill.md](./redfish-grill.md) | ⚠️ Partial — 2 of 4 sources (B, A), 1 numeric (DE 54 / 60 °C), Groups C and D missing (2026-12-08) |
| Smoker | — | ❌ No leaf. No redfish-specific hot-smoking recipe was found in Swedish, Danish, German or Icelandic searches on 2026-12-08 (see the priorities) |

> **Note on the pan_fry leaf's 60 °C.** That leaf states 60 °C / 140 °F for all four sources and a
> "62 °C final serving temperature". None of its four sources states an internal figure, so those
> numbers are the leaf's own inference rather than sourced data. They are left untouched here
> because correcting them is its own job, but they should not be read as evidence.

## Names for this cut in other languages — reference index

Every name below comes from a page fetched for this cut on 2026-12-08. It is the search key for the
next pass, not a glossary, and the status column says what the source itself shows.

| Group | Language / region | Name | What the source says it is | Status |
|---|---|---|---|---|
| B | German | Rotbarsch, Rotbarschfilet | eat.de bakes "Rotbarschfilets" as fillets and never states a species or another name; gutekueche.de sells "Rotbarschfilet, frisch" the same way (both fetched 2026-12-08) | this cut |
| D | Danish | rødfisk | Arla titles a whole-fish recipe "Rødfisk med lun salat" and gives skinless "rødfiskefilet" as the alternative, about 500 g (fetched 2026-12-08) | this cut |
| D | Swedish | uer, uerfilé | Köket.se titles a *Sveriges mästerkock* dish "Uer" and lists "150 g uer, delad i två portionsbitar" (fetched 2026-12-08) | this cut |
| D | Norwegian | uer, uerfilet | Godfisk (Norges sjømatråd) writes "Ta skinnet av uerfiletene" and bakes them on vegetables; its quantities are behind a control the fetch did not reach (fetched 2026-12-08) | this cut |
| B | French | sébaste, dorade sébaste | CuisineAZ titles the dish "Dorade sébaste entière au four" and glosses the fish as "également appelé un sébaste", white flesh, slightly rosy skin (fetched 2026-12-08) | this cut |
| B | French (Canada) | sébaste | Aliments du Québec names Québec sébaste from the Gulf of St Lawrence, "reconnaissable à sa peau rouge et à ses grands yeux" (fetched 2026-12-08) | this cut |
| D | Polish | karmazyn | DoradcaSmaku and mamawkuchni both cook "karmazyn" / "filety z karmazyna" and neither states a species or a cutting line (both fetched 2026-12-08) | comparator — the Polish trade name for Sebastes, but no source fetched here proves the species |
| A | Japanese | 赤魚 (*akauo*), 赤魚切身 | Co-op Kobe sells "骨取り赤魚切身" for a foil-grill; Ajinomoto recipes "赤魚の煮付け" with no species line (both fetched 2026-12-08) | comparator — the Japanese counter name for red-fleshed Sebastes, species not stated by either source |
| B | Spanish | gallineta | PequeRecetas and alsurdelsur.net both cook "gallineta" but name no species; in Spain the word is used for *Helicolenus dactylopterus* as well (search snippets 2026-12-08, pages not used) | named comparator — **not** used as a source, because the species is not established |

Two cautions belong with the table. The Japanese 赤魚 is a market name — literally "red fish" — and the
two pages fetched here never say which *Sebastes* it is, so the index records it as a comparator and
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

## Improvement potential

1918

### Improvement priorities

1. **Smoker has no leaf and no source.** This is the largest single gap: five declared methods, four
   with a leaf, and the fifth with a searched negative rather than a recipe. Nordic fish smokeries sell
   hot-smoked *uer* and *rødfisk*, so a producer's own recipe sheet or a named smokehouse's method is
   the most likely place to close it.
2. **`grill` needs two more sources** (it has two of four) and one of them should be Group C or D; the
   Norwegian seafood council's grilled-uer card is the obvious first attempt, and its quantities are
   the thing to get past.
3. **`oven_bake` has four sources and no number.** It needs one numeric source — a British or American
   food-media card that states a core temperature for ocean perch/redfish would close the analysis
   gate without another Group B oven card being added.
4. **`pan_sear` needs one more numeric source** and a Group A record; the Japanese simmered *akauo*
   material found this pass is a different method and does not help this leaf.
5. **A simmer leaf is owed but not yet written.** Japanese 煮付け (*nitsuke*, simmered in soy, mirin
   and sake) is a real and common preparation for 赤魚 and is missing from `methods:`. One source was
   fetched this pass (Ajinomoto, 7–8 minutes under a drop lid, fetched 2026-12-08); it is not
   registered as a method yet because a single source cannot fill a leaf, and registering a method
   without its leaf is forbidden. Register and write it together, with a Korean or Chinese record.
6. **The `pan_fry` leaf's inferred temperatures** (60 °C pull, 62 °C served) are not in its sources
   and should be replaced with "not stated by source" the next time that leaf is opened.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
