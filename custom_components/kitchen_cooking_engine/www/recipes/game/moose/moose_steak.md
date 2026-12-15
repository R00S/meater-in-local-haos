<!-- KCE:CUT
type: cut
slug: moose_steak
name: Moose Steak
name_sv: Älgbiff
name_da: Elgbøf
category: game
meat: moose
cut_type: Moose
usda_safe_c: 63
usda_safe_f: 145
recommended_doneness: medium_rare
methods:
- grill
- oven_roast
- pan_sear
- smoker
- sous_vide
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
improvement_potential: 1455
cooking_methods_researched: 1
quality_assessed: 2026-12-06
rest_time_min: 5
rest_time_max: 10
carryover_temp_c: 3
-->
# Moose Steak — Cut Overview

## Cut profile

Moose steak (*älgbiff*, Norwegian *elgbiff*, Finnish *hirvipihvi*, German *Elchsteak*) is cut across
the grain from the loin, the backstrap or the top round of *Alces alces*, the largest deer and an
animal of the boreal forest from Sweden and Finland through Russia to Canada and Alaska. The muscle is
built for walking and for cold: it carries 1–3 % fat, almost no intramuscular marbling, a fine grain
and a dark, mineral flavour that most sources describe as closer to liver than to beef. That leanness
is what governs every temperature decision in this file. At 54 °C the fibres are still relaxed, the
steak is juicy and the cut face is a deep red; at 57 °C the fibres have begun to contract and the slice
reads medium but still moist; at 60 °C and above the contraction squeezes water out faster than the
meat can reabsorb it, and the steak turns dry and mealy while still looking pink. Fat rendering plays
almost no part — there is no seam of intramuscular fat to melt and baste the muscle from inside, which
is why the sources either brush the steak with butter, wrap it in bacon, lard it, or serve it with a
cream or butter sauce. Surface fat and added fat do the work. Carryover is 3–5 °C on a steak and rather
more on a roast, and because the window between rare and dry is only about six degrees wide, the rest
is part of the recipe rather than a courtesy.

## Styckesprofil

Älgbiff skärs tvärs över fibrerna ur ryggbiffen, ytterfilén eller innanlåret på en älg, och är den
detalj svenska, norska och finska jägare lagar oftast och helst. Muskeln är byggd för att gå och för
kyla: den har ett par procent fett, nästan ingen marmorering, fin fiber och en mörk, mineralisk smak
som källorna oftare liknar vid lever än vid nöt. Magerheten styr varje temperaturbeslut. Vid 54 grader
är fibrerna avspända och biffen saftig med djupröd kärna; vid 57 grader har de börjat dra ihop sig och
skivan känns medium men fortfarande fuktig; vid 60 grader och över pressar sammandragningen ur vattnet
snabbare än köttet hinner ta upp det, och biffen blir torr och mjölig fast den ser rosa ut. Fettet
spelar nästan ingen roll eftersom det inte finns någon marmorering som kan smälta och ösa muskeln
inifrån — därför penslar källorna biffen med smör, lindar den i bacon, späckar den eller serverar en
gräddsås eller ett kryddsmör till. Det är ytfettet och det tillsatta fettet som gör jobbet.
Eftervärmen är 3–5 grader på en biff och mer på en stek, och eftersom fönstret mellan rött och torrt
bara är omkring sex grader brett är vilan en del av receptet och inte en artighet. Sonden sätts i
mitten av den tjockaste muskeldelen, aldrig i ben eller fettkappa.

## Prominent recipes

### Grillad älgbiff med rödvinssås (Swedish, Anders Johansson / Feeders)
**Source**: feeders.se; https://feeders.se/2021/05/25/grillad-algbiff-med-fantastisk-rodvinssas (fetched 2026-12-05) · **Serves** not stated by source (600–800 g of steak)
Moose calf backstrap in 3–4 cm slices grilled over charcoal or gas to **55 °C** inside the author's own
55–60 °C band, brushed with butter and wrapped in foil the moment it comes off — the Swedish grill
reading, and the cut's most common published form. The source gives no grilling time, only the core.

### Älgfilé med spetskål och café de Paris-smör (Swedish, Foodfolder)
**Source**: foodfolder.se; https://www.foodfolder.se/foodfolder/algfile-med-spetskal-och-cafe-de-paris-smor (fetched 2026-12-05) · **Serves** 4
600 g moose fillet seared and roasted at 100 °C to the source's own three cores — 52 °C rare, 57 °C
medium, 65 °C well done — and rested 10 — the oven version, where the fillet's leanness is answered
with a compound butter rather than with time. No roasting time is given, only the core.

### Elgbiff med bacon (Norwegian, MatPrat)
**Source**: matprat.no; https://www.matprat.no/oppskrifter/gjester/elgbiff-med-bacon (fetched 2026-12-05) · **Serves** not stated by source (about 800 g of tenderloin)
Moose tenderloin steaks pan-fried for 20–40 minutes with bacon — the Norwegian information office's own card,
and the one that adds fat from outside instead of trusting the cut's own.

### Elgbiff sous vide (Norwegian, Njål Andersen / CremaCafe)
**Source**: cremacafe.no; https://www.cremacafe.no/elg/elg-biff-stek-sous-vide (fetched 2026-12-06) · **Serves** not stated
Moose steak in a 52/54/58/60 °C bath for 90 minutes with 20 seconds of sear per side — the only fetched
source that cooks this cut sous vide, with a table the author credits to Modernist Cuisine.

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Grill | `moose_steak-grill.md` | 5 sources (SE, FI, US, DE, CA); 2 numeric — consensus gate not open |
| Pan Sear | `moose_steak-pan_sear.md` | 4 sources (NO, US, FI, SE); 1 numeric — consensus gate not open |
| Oven Roast | `moose_steak-oven_roast.md` | 5 sources (SE, FI, CA, NO, EE); **1 numeric in the strict sense — the cut's only source with both a pull (55 °C) and a served figure (56 °C)** |
| Smoker | `moose_steak-smoker.md` | ⚠️ partial by evidence: 2 sources (US, FI), 1 numeric — see below |
| Sous Vide | `moose_steak-sous_vide.md` | 5 sources in 5 traditions: **2 of the animal itself** (NO, FI) + 3 named comparators, one each (US venison, FR roe deer ribs, CH roe deer fillet); 2 groups, 0 numeric |

`oven_roast` and `smoker` were discovered and registered on 2026-12-05: the Nordic sources sear the
steak and finish it in a 100–225 °C oven (koket, wotkins, viinilehti, meillakotona, matprat's
plank steak), and both American and Finnish sources smoke this cut, one hot to a steak temperature and
one given a short, light smoke after a dry cure and eaten cold.

`sous_vide` was registered on 2026-12-06, when a Norwegian page was found that cooks *elgbiff* in a
bath and gives a temperature table for it (52 °C rare to 60 °C medium, 90 minutes, 20-second sear).
A second pass the same day found a **Finnish** source that cooks a moose calf inner fillet at 56 °C
for about two hours (kettunet.com), so two of the leaf's five sources now cook this animal; the
remaining three are named comparators and the leaf says so. Those three were all **American** until
the same afternoon, when the leaf was read against the source-selection gate instead of against its
figures and found to break the one-source-per-tradition rule; two of them were replaced with a
French and a Swiss card, so the leaf now holds one source per tradition (see the addendum below).
No third moose source exists in Swedish, Norwegian, Finnish, German or Russian — every further hit
cooks a roast.

**Methods looked for on 2026-12-06 and deliberately not registered** (each with the evidence rather
than a verdict):

- **`charcoal_grill` — not separable for this cut.** The tree treats it as its own slug where a
tradition publishes a charcoal technique with its own regimen (bison and beef steaks do). For moose
the fuel is a *variable inside* the grill cook, not a method: the Swedish feeders page says "charcoal
or gas" in the same sentence, the Canadian Western Living page grills "over hot coals" with no
separate schedule, and Conny Arvidsson's Grilltips recipe runs the 50/50 method over glöd with the
same time-and-core-temperature logic as the gas recipes. A charcoal leaf would re-file the grill
leaf's own sources with a different fuel name, which is the inflation `HOW_I_INFLATE_CUT_FILES_AND_WHY.md`
warns about. (Corroborating the opposite for a sibling: `venison_steak.md` lists `charcoal_grill` but
has no leaf for it — that is a gap in another file, not evidence for this one.)
- **`braise` and `slow_cooker` — the stew is a different cut.** Every published moose braise read
  (North Wild Kitchen's *elggryte*, NJFF, Tine, Godt, Det glade kjøkken, semiswede's *älg gryta*,
  Kotiliesi's *hirvipata* under Ari Ruoho, Alko's beer-braised *hirvipata*) starts from **grytekjøtt**,
  *lapa*, *bog*, *kulmapaisti* or "moose steak, cut into chunks" — shoulder and round, i.e. the
  `moose_roast` cut, whose `moose_roast-braise.md` leaf already exists. Braising a 2 cm loin steak
  would dissolve nothing, because the cut has no collagen to dissolve; no source does it, so neither
  method is registered here and the stews are recorded as the sibling cut's.
- **`pressure_cooker` — searched, nothing found.** Norwegian, Swedish and Finnish searches
  (`elg trykkoker`, `älg tryckkokare`, `hirvi painekattila`) return stews and roasts; CremaCafe's
  "Trykkoker" section covers beef and pork, not elg. The one table that mentions cooking moose at
  85–90 °C (Oppskriftskroken, quoting matprat) is a simmer, and a reference table rather than a
  recipe. No leaf is owed while no recipe exists.

The **smoker** leaf stays at two sources for a reason rather than for want of searching: three more
written smoked-moose recipes were read in full on 2026-12-06 and every one of them smokes a **whole joint**
(Bowhunter 125 → 135 °F, Ontario OUT OF DOORS 160 °F, MatPrat's *røkt elgstek* at 65 °C), which is
the `moose_roast` cut. They are logged in the smoker leaf as a pointer to that cut's stub, not filed
here.

## Names for this cut in other languages — reference index

| Group | Language / region | Name | What the source says it is | Status |
|-------|-------------------|------|----------------------------|--------|
| D | Swedish | älgbiff | steak of moose; the cut is sliced across the grain from ryggbiff or filé (Feeders, GP, Foodfolder) | this cut |
| D | Swedish | älgryggbiff | the cut from the moose's back, "älgryggbiff eller älgytterfilé", suited to searing and finishing in the oven or to slicing and frying/grilling like a ribeye (Gård & Sällskapet) | this cut |
| D | Swedish | älgfilé | fillet of moose, treated as one piece and roasted or grilled whole (Foodfolder) | this cut |
| D | Norwegian | elgbiff | steak of moose; matprat.no cuts indrefilet and ytrefilet of elg into *biffer* | this cut |
| D | Norwegian | ytrefilet av elg | outer fillet of moose, cut into steaks (matprat.no) | this cut |
| D | Finnish | hirvipihvi | moose steak; viinilehti.fi labels the dish "Hirvitournedos, hirvipihvi" | this cut |
| D | Finnish | hirven ulkofilee | moose outer fillet, grilled or roasted whole and sliced (Maaseudun Tulevaisuus) | this cut |
| D | Finnish | hirven sisä-/ulkofileepihvi | steak cut from the inner or outer fillet (Lihatukku Veijo Votkin) | this cut |
| D | Finnish | hirven sisäfile (hirven vasan file) | the inner fillet of moose, cooked whole in a water bath and then cut into steaks (kettunet.com) | this cut |
| B | German | Elchsteak | moose steak, 200 g pieces, grilled (GuteKueche.de) | this cut |
| B | English (North America) | elk backstrap steak | the backstrap of elk (*Cervus canadensis*), cooked and pulled at 130 °F; anatomically the same muscle as moose ytterfilé but a different species | named comparator |
| D | Estonian | põdraliha | "moose meat", the word Rimi's recipe bank uses for the 1 kg piece it bakes at 90 °C to a 65 °C core and then brines overnight and slices thin | generic only (a piece, not a named steak cut) |
| D | Russian | лосятина | "moose meat", with no cutting line: Russian sources use it for stew, canned meat and whole baked pieces | generic only |
| A | Japanese | ヘラジカ / オオシカ | moose, glossed by the source as Finnish *hirvi* and cooked in a Finnish manner | generic only |

**Evidence and caveats.** The Swedish and Norwegian names are the sources' own words on pages fetched
2026-12-05 (feeders.se, gp.se, foodfolder.se, matprat.no); *älgryggbiff* is defined on
gardssallskapet.se as "älgryggbiff eller älgytterfilé … den detalj från älgens rygg". The Finnish
*hirvipihvi* appears as the dish name on viinilehti.fi, and *hirven ulkofilee* / *sisäfilee* are the
cuts the Finnish recipes buy; *hirven vasan file* is kettunet.com's own phrase for the calf's inner
fillet that it cooks sous vide whole before slicing it into steaks. German *Elchsteak* is the recipe title on gutekueche.de. The English
*elk backstrap* is a different species and is listed as a comparator only — the American leaves say so
in each source entry. Russian *лосятина* is a meat name, not a cut: the Russian pages read in this pass
(stew, tushonka, whole baked pieces in foil) give no cutting line, so it stays `generic only`, and no
Russian steak recipe was found to fill the row. Japanese *ヘラジカ* is the animal's name, attested on a
Japanese-language page that cooks Finnish moose; it is not a Japanese cut name and is therefore
`generic only`. The Chinese-language searches returned 鹿肉 (venison) recipes rather than 驼鹿 (moose),
so no Chinese row is written — a name was not guessed to fill it.

## Improvement potential

1455

*Former assessment under the 0–20 system (not comparable with the number above): none recorded for
this cut; the 2735 standing before this pass was a new-system improvement potential taken from a file with two
unfinished leaves.*

**Improvement potential set 2026-12-06 (unchanged):** **1 455.** The sous-vide leaf exchanged two same-tradition
comparators for a French and a Swiss one and kept five recipes, two culinary groups and the same rows, so
no row moved. This pass' worth was the gate breach it fixed, not the number.

### Improvement priorities

1. Open the temperature consensus in the grill, pan-sear and oven-roast leaves. **A served figure now
   exists in the cut, once**: Gladkokken's Norwegian tenderloin card (oven roast) probes at 55 °C, rests
   ten minutes and states that it reaches **56 °C**, which is what it serves. That makes it the cut's
   only numeric source under the strict rule, so the oven-roast leaf needs **two more** sources that
   state both figures, and the grill and pan-sear leaves need a served figure on top of the pull they
   already hold (two pulls and one pull respectively). The gate asks for three such sources per leaf.
   The German *Elchsteak* pages give times and oven settings but no core reading,
   and the Swedish producer pages give a pull (53 °C at Swedish Wild) with a served range (56–58 °C)
   only for a 2 kg roast, which is the `moose_roast` cut.
2. **Smoker — closed by evidence, not by neglect.** Three more smoked-moose recipes were read in
   full on 2026-12-06 and every one smokes a joint (Bowhunter 125 → 135 °F, Ontario OUT OF DOORS
   160 °F, MatPrat's *røkt elgstek* at 65 °C), so this leaf stays at two sources and logs them as a
   pointer.
   The debt they represent is the sibling's: `moose_roast-smoker.md` is a stub and those three sources
   would fill it. That is another cut's file and is flagged rather than written here.
3. **Sous vide holds two moose sources and would like a third.** The Norwegian CremaCafe page and the
   Finnish kettunet page both cook this animal (52–60 °C and 56 °C). The three comparators are now
   one per tradition — American venison, French roe deer ribs, Swiss roe deer fillet, the last two
   added on 2026-12-06 when the leaf was found to hold three American cards — so they no longer
   strain the diversity gate, but a third moose source would still be worth more than any of them.
   hemmanytt.se, feeders.se, ekomatvin.se, matgleden.no and metsastysjakalastus.fi all publish moose
   sous-vide and all cook *älgstek* / *hirvenpaisti*, which is `moose_roast`. Swedish, German and
   Russian searches for a moose **steak** in a bath return nothing new.
4. Cover Culinary Group A and Group C honestly: Japanese, Chinese and Korean searches were run in
   language and returned venison (鹿肉) rather than moose; Group C cuisines do not cook *Alces alces*.
   Both rows are empty and searched, not declared walls.
5. Decide whether the Finnish salt-cured fillet, given half an hour in a heated smoke box and served
   cold, is a smoking method or belongs in a curing method of its own; it is the only source in the
   tree that cooks this cut by curing, and the leaf records it as the odd one out. No source for a
   separate curing method was found, and the tree has no `curing` slug, so it stays where the source
   itself puts it.
### Handover to `moose_roast` — checked 2026-12-06

This cut has been researched in four consecutive sessions. The list below is what the survey turned up
that belongs to the **roast** cut and is therefore not filed here; it is written down so the next agent
does not search it again for `moose_steak`.

- **Smoked joints.** Bowhunter (125 → 135 °F), Ontario OUT OF DOORS (160 °F) and MatPrat's *røkt elgstek*
  (65 °C) all smoke a whole joint. `moose_roast-smoker.md` is still a stub and these would fill it.
- **The displaced plank card.** MatPrat's plank steak was replaced by Gladkokken's card in
  `moose_steak-oven_roast.md` on 2026-12-06, because a second Norwegian source would have broken the
  one-tradition-per-leaf rule and Gladkokken carried the served figure the cut was missing. The plank
  recipe itself is unfiled and is a roast-shaped cook.
- **Sous vide roasts.** feeders.se (*älgstek sous vide*, *tjälknöl på älg med sous vide*, both read
  2026-12-06), hemmanytt.se, ekomatvin.se, matgleden.no and metsastysjakalastus.fi all publish moose
  sous vide, and all of them cook *älgstek* / *hirvenpaisti* — the roast, not a steak.
- **Stews.** Every moose braise found (North Wild Kitchen, NJFF, Tine, Godt, Det glade kjøkken,
  semiswede, Kotiliesi, Alko) starts from *grytekjøtt*, *lapa*, *bog* or *kulmapaisti*.
- **Ground moose.** Norma Precision's *moose Salisbury steak* (52 °C pulled, 54 °C served) is made from
  500 g minced moose and belongs to the ground-moose file, which has its own leaves.

Two searches were closed for **this** cut and should not be repeated: a third moose sous-vide source
(three sessions, Swedish/Norwegian/Finnish/German/Russian/English, none exists — every further hit cooks
a roast), and a moose source stating both a pull and a served figure (one found, Gladkokken; no second).

### State of the cut — certified 2026-12-06

Five leaves, five traditions at or above the floor, and **nothing left that a search can fix**. Five
sessions have now covered this cut: four hunted sources and one repaired what the hunting had got wrong,
and this pass re-fetched all twenty-one cited pages and corrected the last drifts it found (six cards
whose servings or times the sources do not state, an American comparator whose substitution list had been
extended with species the page never names, a Finnish card attributed to the wrong byline, a sous-vide
card cooking for two hours that this file had recorded as one, and an arithmetic slip in the pan-sear
profile where a 52 °C pull plus 3 °C of carryover was called "medium" when the file's own band makes it
medium-rare). What remains is structural, and it is written down here so it is not searched again:

- **Consensus cannot open from this corpus.** The analysis gate wants three sources per leaf that state
  both a pull and a served figure. The cut holds exactly one — Gladkokken, 55 → 56 °C — and the two
  Nordic traditions that publish this cut publish it by eye, by beading juice and by the clock. A
  percentage over sources that never measure cannot be manufactured, and the four `## Temperature
  evidence` sections are the honest record of that.
- **Groups A and C are empty by fact.** Japanese, Chinese and Korean searches return venison (鹿肉), not
  moose, and no Group C cuisine cooks *Alces alces*. The rows stay empty and marked as searched.
- **The smoker leaf is a partial by evidence**, and the three roast-shaped smoked recipes it logged are
  the sibling cut's collection, not this one's.

### Addendum 2026-12-06 (later the same day) — one gate breach found and fixed

The certification pass above re-read all five leaves for their *figures*. Read instead against the
source-selection gate, the sous-vide leaf failed it: three of its five sources were American
(Field & Stream, Anova Culinary, Realtree) where `RECIPE_COLLECTION_TOR.md` allows one source per
national or regional tradition in a leaf. The two duplicate American cards were removed and replaced
by the **French** 61°Degrés card (roe deer ribs, 54 °C for 4 h, ice bath, blowtorch or very hot oil)
and the **Swiss** star chef Markus Ries's roe deer fillet (54 °C for about 45 min, hot-pan sear),
both fetched and read on 2026-12-06. The leaf now holds five sources in five traditions, and the
other four leaves (`grill`, `pan_sear`, `oven_roast`, `smoker`) were checked tradition by tradition
in the same pass and already held one source per tradition. Nothing else in this cut changed: the
structural walls below stand, and no figure in the corpus gained a served temperature.

**So the next pass should not open this cut again.** The value in `game/moose/` now sits in two other
files: `moose_roast-smoker.md`, which is still a stub while three fully read sources wait for it, and the
ground-moose leaves. A sixth pass over `moose_steak.md` would repeat the searches listed above and add
nothing but words.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
