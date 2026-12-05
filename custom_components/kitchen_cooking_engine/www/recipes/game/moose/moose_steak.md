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
improvement_potential: 1719
cooking_methods_researched: 1
quality_assessed: 2026-12-05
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

## Research files by cooking method

| Method | Leaf file | Status |
|--------|-----------|--------|
| Grill | `moose_steak-grill.md` | 5 sources (SE, FI, US, DE, CA); 2 numeric — consensus gate not open |
| Pan Sear | `moose_steak-pan_sear.md` | 4 sources (NO, US, FI, SE); 1 numeric — consensus gate not open |
| Oven Roast | `moose_steak-oven_roast.md` | 4 sources (SE, FI, CA, NO); 2 numeric — consensus gate not open |
| Smoker | `moose_steak-smoker.md` | ⚠️ partial, 2 sources (US, FI), 1 numeric |

`oven_roast` and `smoker` were discovered and registered on 2026-12-05: the Nordic sources sear the
steak and finish it in a 100–225 °C oven (koket, wotkins, viinilehti, meillakotona, matprat's
plank steak), and both American and Finnish sources smoke this cut, one hot to a steak endpoint and
one cold as a cure.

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
| B | German | Elchsteak | moose steak, 200 g pieces, grilled (GuteKueche.de) | this cut |
| B | English (North America) | elk backstrap steak | the backstrap of elk (*Cervus canadensis*), cooked and pulled at 130 °F; anatomically the same muscle as moose ytterfilé but a different species | named comparator |
| D | Russian | лосятина | "moose meat", with no cutting line: Russian sources use it for stew, canned meat and whole baked pieces | generic only |
| A | Japanese | ヘラジカ / オオシカ | moose, glossed by the source as Finnish *hirvi* and cooked in a Finnish manner | generic only |

**Evidence and caveats.** The Swedish and Norwegian names are the sources' own words on pages fetched
2026-12-05 (feeders.se, gp.se, foodfolder.se, matprat.no); *älgryggbiff* is defined on
gardssallskapet.se as "älgryggbiff eller älgytterfilé … den detalj från älgens rygg". The Finnish
*hirvipihvi* appears as the dish name on viinilehti.fi, and *hirven ulkofilee* / *sisäfilee* are the
cuts the Finnish recipes buy. German *Elchsteak* is the recipe title on gutekueche.de. The English
*elk backstrap* is a different species and is listed as a comparator only — the American leaves say so
in each source entry. Russian *лосятина* is a meat name, not a cut: the Russian pages read in this pass
(stew, tushonka, whole baked pieces in foil) give no cutting line, so it stays `generic only`, and no
Russian steak recipe was found to fill the row. Japanese *ヘラジカ* is the animal's name, attested on a
Japanese-language page that cooks Finnish moose; it is not a Japanese cut name and is therefore
`generic only`. The Chinese-language searches returned 鹿肉 (venison) recipes rather than 驼鹿 (moose),
so no Chinese row is written — a name was not guessed to fill it.

## Improvement potential

1719

*Former assessment under the 0–20 system (not comparable with the number above): none recorded for
this cut; the 2735 standing before this pass was a new-system reading taken from a file with two
unfinished leaves.*

### Improvement priorities

1. Open the temperature consensus in the grill, pan-sear and oven-roast leaves: each needs one more
   numeric source from a tradition not already represented. Norwegian and German sources are the
   likeliest, since both traditions give core temperatures elsewhere.
2. Fill the smoker leaf from 2 to 4 sources: a Norwegian hot-smoked `elgbiff` or a Swedish
   `varmrökt älgfilé` would do it, and would give the leaf a second numeric source.
3. Cover Culinary Group A and Group C honestly: Japanese, Chinese and Korean searches were run in
   language and returned no moose steak; Group C cuisines do not cook moose. Neither is a declared
   wall — both rows are simply empty and need another pass, not an exception.
4. Decide whether the Finnish cold-smoked, salt-cured fillet in the smoker leaf is a smoking method or
   belongs in a curing method of its own; it is the only source in the tree that cooks this cut by
   curing.

*Improvement potential is recalculated each time a new method leaf is added or the cut profile is updated.*
