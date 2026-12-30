"""Constants for the Kitchen Cooking Engine integration.

Last Updated: 30 Dec 2026
v0.11.11 - IMPROVE_CUT_FILES pass on roasted_sweet_potato: 21 records across air_fryer (6), oven_bake (5), oven_roast (6) and new pressure_cooker (4); culinary_groups A-D on the cut, oven_bake and oven_roast, A/B on air_fryer and pressure_cooker; oven-bake and oven-roast Temperature consensus opened over 4 numeric records each; new Korean air-fryer, Danish oven-bake, Italian and Turkish oven-roast records; method sweep still open (steam, grill, boil). Previous: v0.11.10 - Framework v0.1.11 cleanup: synced repo rituals, added Resources sections and Philosophy pointers, updated framework version pointers, and bumped version. Previous: v0.11.8 - IMPROVE_CUT_FILES pass on roasted_potatoes: 17 records across air_fryer (6), oven_roast (7) and new boil (4); culinary_groups A-D on the cut and oven_roast, B/D on air_fryer, B/C/D on boil; oven-roast Temperature consensus opened over 3 numeric records; new Turkish and Danish oven-roast, Danish air-fryer and four boil records; method sweep still open (steam, pressure_cooker, grill). Previous: v0.11.7 - IMPROVE_CUT_FILES pass on roasted_parsnips: 10 records across air_fryer (6) and oven_roast (4), culinary_groups set on the cut and both leaves, oven-roast Temperature consensus opened over 4 numeric records, air-fryer comparator table, Summary, Collection status, language index and dated negative searches (Group C and method sweep still open). Previous: v0.11.6 - IMPROVE_CUT_FILES pass on roasted_carrots: 33 records across six leaves, one new fetched Japanese Delish Kitchen simmer record (Group A), negative temperature searches logged, and a fourth boiled-beet record (Japanese Delish Kitchen) closing the roasted_beets boil floor. Previous: v0.11.5 - IMPROVE_CUT_FILES pass on roasted_beets: 9 records across oven_roast (6) and a new boil leaf (3), three new fetched Turkish, Swedish and Polish boil records, culinary_groups set on the cut, method sweep still open. Previous: v0.11.4 - IMPROVE_CUT_FILES pass on baked_potato: 14 records across oven_bake (6) and air_fryer (8), four new fetched sources (Turkish, Swedish), culinary_groups A-D, temperature evidence and language index; method sweep left open. Previous: v0.11.3 - Framework v0.1.2 cleanup: copilot instructions, CHORES, ritual version and record text, and old branch timelines. Previous: v0.11.2 - Framework shape: REPO_FRAMEWORK.md, global framework reference in AGENTS.md, local framework copy removed, refreshed copied rituals, and bug-fix orchestrator role. Previous: v0.11.1.12 - KCE framework migration: framework/ and framework/rituals/ folders for build, self-research, cut, bugfix and debugger. Previous: v0.11.1.11 - IMPROVE_CUT_FILES pass on bell_peppers: cut rebuilt with five leaves (new oven_bake), 30 records, 11 new fetched sources. Previous: v0.11.1.9 - IMPROVE_CUT_FILES pass on button_mushrooms: cut rebuilt with nine leaves (new deep_fry), 47 records, 15 new fetched sources. Previous: v0.11.1.8 - IMPROVE_CUT_FILES pass on spinach: cut rebuilt with four leaves (new boil and air_fryer), 20 records, 12 new fetched sources. Previous: v0.11.1.7 - IMPROVE_CUT_FILES pass on green_beans: cut rebuilt with six leaves (new air_fryer and grill), 31 records, 15 new fetched sources. Previous: v0.11.1.6 - Android app fixes: the WebView cut-selection bridge now posts the start-cook callback to the main thread so a changed cut replaces the active cook; a connectedDevice foreground service owns the BLE link, the reconnect loop and the ongoing cook notification so a cook continues when another app is used or the screen is off; "Done adjusting" keeps the adjusted target temperature and the cut-selection draft survives rotation and leaving the cut screen; window insets keep all content clear of the status bar, navigation bar and keyboard. Built APK 0.10.1.10 (versionCode 29). Previous: v0.11.1.5 - continues the IMPROVE_CUT_FILES passes on the oldest-updated cuts across lamb, game, pork, beef, fish, poultry and vegetables, ending with whole_chicken (22 method leaves, 243 records); sparse leaves rebuilt to at least four fetched records and new methods registered. The fish tree is split into salmonids, gadoids, flatfish, other sea fish, freshwater fish, oily fish, tuna and shellfish, with trout named Brown Trout (Öring), a new rainbow_trout cut, and the Swedish salmonids label Ädelfiskar. Panel Fahrenheit range fix. LitElement is bundled locally so the panel works offline. Lifecycle cleanup: register once, unregister on the last unload. Hassfest and test CI workflows added. Previous: v0.11.1.4 - Third-pass IMPROVE_CUT_FILES research on beef_burger and ground_beef in relay mode: fresh Planner, Researcher and Reviewer per cut, Reviewer sign-off, new method leaves and records, updated counts and timeline. Previous: v0.11.1.3 - Second-pass cut-file research on beef shank, brisket and chuck roast under IMPROVE_CUT_FILES in relay mode: fresh Planner, Researcher and Reviewer per cut, Reviewer sign-off, new records and groups, updated counts and timeline. Previous: v0.11.1.3 - Second-pass cut-file research on beef shank, brisket and chuck roast under IMPROVE_CUT_FILES in relay mode: fresh Planner, Researcher and Reviewer per cut, Reviewer sign-off, new records and groups, updated counts and timeline. Previous: v0.11.1.2 - Research four beef cuts chosen by oldest-updated order (beef shank, brisket, chuck roast, short ribs) with the fixed Planner/Researcher/Reviewer protocol and relay mode; add the short ribs grill leaf and close all four cuts with Reviewer sign-off. Previous: v0.11.1.2 - Fix Fahrenheit range conversion in the panel: convert both ends of a range and drop redundant Fahrenheit parentheticals when a Celsius value already exists. Previous: v0.11.1.1 - Register the appliance_power_off and appliance_start services (PR #128), so the services advertised in services.yaml can be called from automations and the panel, and add a regression test for service registration. Previous: v0.11.1.0 - New cut-file research system: the score and improvement-potential number are removed; cuts are chosen oldest-updated first with scripts/oldest_cuts.py; fixed Top/Planner/Researcher/Reviewer role files and RESEARCH_PROTOCOL_V2.md; cut and leaf files carry culinary_groups (A-D) and the panel shows them; better test-run cuts are salvaged (roasted_beets, short_ribs, monkfish, beef_shank, pork_sausage, roasting_joint, goose_leg, roasted_carrots); release notes now include a real What's new summary. Previous: v0.11.0.43 - Six cuts with the highest improvement potential were improved and measured: lamb neck filet 1975, reindeer loin 2063, ostrich fillet 2127, whole salmon 2286, kangaroo fillet 2295, venison shoulder 2127. New method leaves: lamb neck filet oven roast; reindeer loin grill and sous vide; ostrich fillet oven roast; whole salmon poach, steam and salt bake; kangaroo fillet sous vide; venison shoulder smoker. Previous: v0.11.0.42 - Batch 0.11.0.42 rates bell peppers, cabbage and cauliflower. Readings: bell peppers 1450, cabbage 1698, cauliflower 1290. The bell-pepper and cauliflower air-fryer leaves were rebuilt on six fetched recipes each, two fetched sautéed-pepper recipes replaced one adapted record, and three copied English profiles were rewritten. All 38 cuts in this queue now carry a research rating; 0 remain unrated. Previous: v0.11.0.41 - Batch 0.11.0.41 rates caramelized onions, roasted onion, roasted garlic, leeks and portobello mushrooms. Readings: caramelized onions 2162, roasted onion 1834, roasted garlic 2562, leeks 1842, portobello mushrooms 1538. The portobello air-fryer leaf was rebuilt on six fetched US recipes, two fetched sautéed-onion recipes replaced one adapted record, and four copied English profiles were rewritten. 3 cuts remain unrated. Previous: v0.11.0.40 - Batch 0.11.0.40 rates asparagus, broccoli, Brussels sprouts, green beans and spinach. Asparagus 1714, green beans 1602 and spinach 2258 were rated on their existing full leaves. Broccoli 1626 and Brussels sprouts 1594 had their air-fryer leaves rebuilt on six fetched recipes and one adapted record replaced in the oven-roast broccoli and pan-fried Brussels leaves. 8 cuts remain unrated. Previous: v0.11.0.39 - Batch 0.11.0.39 rates baked potato, roasted potatoes, roasted sweet potato, roasted beets and roasted parsnips. Four adapted air-fryer leaves were rebuilt on fetched recipes: baked potato 2146, roasted potatoes 2146, roasted sweet potato 1898 and roasted parsnips 2226. Roasted beets 2658 was rated on its single existing leaf. The oven-roast potato leaf replaced an adapted record with BBC Food and RecipeTin Eats. 13 cuts remain unrated. Previous: v0.11.0.38 - Batch 0.11.0.38 rates acorn squash, butternut squash, spaghetti squash, zucchini and eggplant. Acorn squash 2258 and butternut squash 1986: rated on existing full leaves with rewritten method profiles. Spaghetti squash 2322: rated on two leaves. Zucchini 1682: rated on four leaves and rewrote the air-fryer profile. Eggplant 970: its air-fryer leaf rebuilt on six fetched recipes after three cookbook adaptations were removed. 18 cuts remain unrated. Previous: v0.11.0.37 - Batch 0.11.0.37 rates two pork cuts, two rib cuts and corn on the cob. Pork shoulder 1695: added US records to all three leaves and three real slow-cooker recipes. Baby back ribs 1375: replaced an adapted grill record with four fetched US recipes and added two US smoker records. Spare ribs 1951: created the missing grill leaf on six US records and rebuilt the empty smoker leaf on five US records. Pork belly -353: filled braise, pan-fry, slow-cooker and sous-vide leaves to five records each. Corn on the cob 1178: replaced four adapted air-fryer records with six real ones and added NYT oven corn. 23 cuts remain unrated. Previous: v0.11.0.36 - Batch 0.11.0.36 rates three poultry cuts, ham and pork tongue. Turkey leg 2286: its smoker leaf rebuilt on three fetched records (US, Jamaican jerk, charcoal kettle) and remains one short. Turkey burger 1926: added an Indian masala air-fryer record and rewrote the grill profile. Ground chicken 2198: added a Chinese braise and a US pan-fried patty and rewrote the braise profile. Ham 1855: rated as it stands on three full leaves. Pork tongue 2559: added a Mexican slow-cooker record and rewrote the braise profile. 28 cuts remain unrated. Previous: v0.11.0.35 - Batch 0.11.0.35 rates five poultry cuts. Duck leg confit 2662: its oven-confit leaf was rebuilt on five fetched records, and the derived pull temperatures were removed. Whole goose 2598: Chinese-American and Russian records were added, and a duplicated paragraph was removed. Goose breast 2566: two fabricated records per leaf were removed and replaced by three real oven records and two real pan-sear records; both leaves remain short. Goose leg 2382: both leaves were rebuilt on real goose-leg recipes. Goose thigh 2230: its existing eight records were rated and mislabelled German Group D labels corrected to Group B. 33 cuts remain unrated. Previous: v0.11.0.34 - Five more unrated pork cuts improved and rated. Cured ham 1919: a fourth smoker record (Napoleon, Canada) and a new slow-cooker leaf on four fetched US recipes; slow_cooker registered. Fresh ham 2271: oven-roast leaf rewritten on four fetched records (Cuban, US x2, Norwegian) and a new smoker leaf on four fetched US records; smoker registered. Cheek 2271: braise leaf rewritten on four fetched records (Sichuan, Spanish, Polish, Danish) and a new slow-cooker leaf on four fetched records; both leave time/tenderness because no source publishes a core temperature. Liver_pork 1407: four fetched leaves (pan fry, pan sear, braise, oven bake). Pork_liver 1343: both existing pan leaves extended by one fetched record each and two new braise/oven-bake leaves. 38 cuts remain unrated. Previous: v0.11.0.33 - Five more unrated pork cuts improved and rated. Pork chop 863: its smoker leaf rewritten on four fetched US records (Hey Grill Hey, Smoked BBQ Source, Smoking-Meat.com, Salt Pepper Skillet) and smoker registered in methods. Pork shoulder steak 471: a fourth sous-vide record (Voresmad.dk/Karsten Tanggaard, Denmark, 54 C / 4 h); oven-broil remains a two-record short leaf. Secreto 767: a fourth record in each of four leaves - braise (cesarnieto.com, 45-60 min simmer), charcoal grill (braburagrills.com, 62-65 C), oven roast (carnescamponatura.com, 63-65 C) and sous vide (sousvide20.dk/Karsten Tanggaard, 60 C / 4 h). Ground pork 1503: a fourth pan-fry record (koket.se, Sweden), plus new grill and steam leaves on four records each; grill and steam registered in methods, the research flag left at 0. Pork sausage 1823: two new grill records (The Online Grill boerewors, The Meatwave sai ua), a fourth pan-fry record (Ostry-Sklep kielbasa) and a new oven-roast leaf on four records; oven_roast registered, the flag left at 0. 43 cuts remain unrated. Previous: v0.11.0.32 - Two rated lamb cuts got their Group A records. Lamb loin chops 2079: a fifth grill record (Bill Kim's Korean BBQ drunken chops, 350-375 F, 3 + 3 min, rest 4 min, no figure) and a fifth pan-sear record (Tiffin and Tea's Indian tandoori masala chops, 5-6 min a side, 57-60 C / 135-140 F, rest 10 min), so both leaves now cover all four groups. Lamb neck 1727: a fifth oven record (Hari Ghotra's Indian tandoori neck fillet, seared then 180 C oven 8-10 min, served pink, no figure), giving the oven leaf Group A; the slow-cooker leaf records a searched negative for Group A and stays at four records, Groups B and C. 48 cuts remain unrated. Previous: v0.11.0.31 - Five more unrated lamb cuts improved and rated. Lamb loin chops 2207: a new grill leaf on four records (American, Greek, Turkish, Danish; pulls 49-57 C), a fourth pan-sear record (Turkish Kevserin Mutfagi), and both profiles rewritten to the method's; Group A still owed. Lamb neck 1791: the slow-cooker leaf rebuilt from four real lamb-neck recipes (New Zealand, Australian, British, Moroccan), a fifth braise record (Chettinad lamb curry), and method-specific profiles on the braise and oven leaves. Lamb rib 2143: a new grill leaf on four records (Tandoori champ, Greek, Turkish Cypriot, Swedish) and the oven-roast leaf rewritten on four records; the flag stays 0 because slow-cooker and smoker were not settled. Lamb shank 1311: pressure_cooker registered with a full leaf on four records (French, American, Australian, Indian), a fifth braise record (Anglo-Indian nalli gosht), and method-specific profiles on the oven and slow-cooker leaves. Leg of lamb 2231: smoker registered with a partial leaf (one CIA record, 275 F pulled at 140 F), a fourth Greek grill record, an Indian mutton raan in the oven leaf, and its duplicate Mediterranean Dish record removed. 48 cuts remain unrated. Previous: v0.11.0.30 - Five more unrated lamb cuts improved and rated, from twenty fetched pages. Lamb burger 2143: a new pan-fry leaf on five records across all four groups (Anglo-Indian, Canadian, American, Swedish, Turkish) and two new grill records (Swedish Land, Indian Sinfully Spicy); two records publish 160 °F / 71 °C. Kofta 2231: a new oven-roast leaf on four records (Indian ×2, Middle Eastern, Turkish) with Nik Sharma's 160 °F / 70 °C, two new grill records (Russian lyulya kebab, Greek bifteki), and a pan-fry stub on one Turkish record. Mutton leg 2551: the oven-roast profile rewritten from the cut's to the method's, two Middle Eastern and Turkish records added (Amira's Pantry's 135-170 °F table), and a pressure-cooker stub. Mutton shoulder 1815: the braise profile rewritten to the method's, and a pressure-cooker stub on two Indian leads. Lamb loin roast 2655: a fourth record, D'Artagnan's 425 °F / 135 °F French persillade. 53 cuts remain unrated. Previous: v0.11.0.29 - Five more unrated cuts improved and rated, from twenty fetched pages. Venison roast 1951: a new braise leaf on four German and Swedish records (58-62 C pink against 70 C for two minutes) and the smoker stub filled with four American records whose pulls span 120-190 F. Venison steak 1759: a new charcoal-grill leaf on four North American records at 120-130 F, and a Japanese pan-sear record that holds 75 C for a minute, the cut's first Group A source. Wild boar chop 2239: two grill and two pan-sear records, including a Polish breaded cutlet (first Group D) and a farmed-versus-wild 63 C / 70 C split; the grill profile rewritten from the cut's to the grate's. Lamb chops 2175: a 500 F grill record and two pan-sear records, one Swedish, and the grill profile rewritten. Lamb cutlet 2143: rated as it stands, Group D still absent. 58 cuts remain unrated. Previous: v0.11.0.28 - Five more unrated cuts improved and rated, from eleven fetched pages. Rabbit legs 2367: a Chinese wok-then-oven stew took the braise leaf to four records and a Swedish 57 °C whole-rabbit roast took the oven-roast leaf to four, and the braise section was rewritten from the cut's to the method's. Rabbit saddle 2431: rated as it stands, both leaves four records deep and both single-group. Reindeer roast 2711: a Finnish 54 °C rump roast and a Gwich'in caribou pot roast at 250 °F took the oven-roast leaf to five and added Group B; one page was rejected for unverifiable authorship. Reindeer steak 2399: an American grill record at 130–140 °F and a Finnish tenderloin record closed both leaves at four. Venison loin 2367: a Swedish 110 °C and a Swiss 80 °C oven roast took that leaf from two to four, Groups A, B and D. Previous: v0.11.0.27 - Two short sous vide leaves, the goat grill leaf, the kangaroo sous vide leaf and the moose smoker leaf filled to four or more fetched records, and four cuts re-rated. Goat shoulder 1023: the grill leaf at four records (Big Green Egg raan, BBQ Magazine wrap at 75 °C, FIRE&FOOD 130 °C) and the sous vide leaf at four, split into 57–61 °C for slicing and 82–83 °C for shredding. Kangaroo steak 1983: six sous vide records spanning 48–63 °C, with TAFE NSW at 54 °C and a restaurant at 60 °C. Moose roast 1567: five smoker records, four North American at 200–275 °F and one Swedish at 90–110 °C pulled at 58 °C. Ostrich steak 1847: four sous vide records from 52 °C to 59 °C. Previous: v0.11.0.26 - Five more game cuts rated from seventeen fetched pages, and four new leaves written. Goat shoulder 1487: seven fetched records across three leaves (BBC Caribbean, Practical Self Reliance, Our Everyday Life, Meat & Livestock Australia, Allrecipes, Shepherd Song Farm, Great British Chefs), the braise profile rewritten from the cut's to the method's, and sous vide plus grill registered and written. Kangaroo steak 2167: Auspit's 52 °C pull and Man Law BBQ's 65 °C medium, and a sous vide leaf at 48–55 °C. Minced moose 1695: rated as it stands, no citable new record found. Moose roast 1879: the owed slow-cooker leaf (91–96 °C inside) and a short smoker leaf. Ostrich steak 2095: four fetched pages, two new leaves, and the Chefkoch oven record moved onto its own leaf. 68 cuts remain unrated.
v0.11.0.25 - Five more unrated cuts improved and rated, from eleven fetched pages. Bison roast 2751: four Canadian records (Rangeland Bison, Bison Ridge via the Saskatchewan association, Taste of Canada, CBA sage rubbed) took its oven-roast leaf from two to six. Bison steak 1471: three US pan-sear records, and the leaf now shows that its 46-57 °C spread is the pull-versus-served split (Miller Bison states its own +5 °F carryover). Buffalo burger 1695: the Avec Eric water-buffalo burger, the first water-buffalo record in that cut and its fourth pan-fry source. Buffalo roast 2111: a Canadian and a British oven-roast record, which clears the distinct-tradition row that failed in October. Buffalo steak 2767: one Canadian gas-barbecue record in the grill leaf; its two leaves are still unfinished. 73 cuts remain unrated.
v0.11.0.24 - Five unrated cuts improved and rated. Scallops 2310: a new grill leaf built on four fetched Swedish/Nordic pages (Tasteline, ICA, HEBA, Big Green Egg), and the pan-sear leaf gained two fetched Swedish records plus a consensus table showing five book pulls between 44 and 54 °C. Shrimp 2630: two fetched Swedish records and a consensus in which five traditions agree on 60–62 °C. Tuna steak 2102: ICA's 31–32 °C raw-core figure, Weber's 48–52 °C and Grillfürst's 48/54/60 °C ladder added, so both leaves now state the doneness span instead of one number. Halibut fillet 1294: four measured US records at 135–140 °F closed the grill leaf's open temperature debt; a Nordic source is still missing. Bison burger 2271: four fetched pan-fry records at 130–140 °F and a grill profile rewritten from the cut's to the grate's. 78 cuts remain unrated.
v0.11.0.23 - The 26 leaves of the five cuts rated last session got the two sections they lacked: a `## Temperature consensus` table built from their own records and a description of what the method does to the cut. Five cuts re-rated: hanger steak 1535, New York strip 415, picanha 1535, sirloin steak 319, skirt steak 1471. Five more unrated cuts followed: T-bone (five leaves closed, 1151), Baltic herring (rated as it stood, 566), salmon fillet (six leaves closed, 762), whole salmon (measured only, three leaves unfinished, 2878) and lobster tail (two leaves closed, 2230). 83 cuts remain unrated.
v0.11.0.22 - The grill leaf beef tenderloin roast was owed is in the tree, written from five fetched pages and
grouped B and D, and its method-research flag is now 1. Six more pages went into five more unrated cuts, readings
2271, 2271, 1703, 2303, 1607 and 2207. 88 cuts remained unrated.
v0.11.0.21 - Five more unrated beef cuts given a reading, from nine fetched pages. Tenderloin roast got
two Swedish low-oven records (ICA 55–57 °C, Arla 56–58 °C) and now covers Groups A–D; prime rib got its first
Group C record, a Turkish whole ribeye at 200 °C for 45 minutes that states no core temperature; sirloin roast
closed both of its gaps at once with a Japanese loin roast tested by skewer and a Swedish Ryggbiff i ugn; roasting
joint's Group A gap was re-examined and left open with the reason written down; filet mignon's pan-fry leaf gained
two Swedish records. Readings 2687, 2815, 2591, 2687 and 479. 93 cuts remain unrated.
v0.11.0.20 - The three leaves the last batch's surveys found and did not write are in the tree, from
sixteen fetched pages: air-fryer meatloaf (six pages, 350–375 °F basket, all pulling at 160–165 °F), boiled liver for
pâté and leverpastej (five pages, 8 to 40 minutes in water held under the boil, and no page states a core
temperature for the liver itself) and smoked tongue (five pages, 150 °F for a simmered tongue sliced cold against
207 °F for a raw one taken to collagen collapse). `cooking_methods_researched` is now 1 on meatloaf, beef_liver and
beef_tongue; their readings are 1567, 1183 and 1087, and the group gaps those leaves do not close are written into
the cut files. 98 cuts remain unrated.
v0.11.0.18 - Five more unrated cuts given a reading. Two new leaves were written from fetched pages
(beef shank pressure cooker, five pages and not one probe figure in any of them; ground beef grill, four pages at
160–165 °F) and nine older leaves gained the group labels and temperature discussions they were missing. The liver
leaf now records a contradiction it has carried since April: its recipes state 60–66 °C and its own table says no
source prints a number. 98 cuts remain unrated.
v0.11.0.17 - Five more unrated cuts given a reading, seven leaves written: round roast (braise and slow
cooker), wild boar shoulder (braise and slow cook), sirloin tip roast (braise), salmon steak (grill) and haddock
(air fryer). The findings that matter are the gaps: four slow-cooker round records and five wild boar records with no
probe figure anywhere, and a salmon grill leaf that splits 110–145 °F and settles nothing. 103 cuts remain unrated.
v0.11.0.16 - Five more unrated cuts rated, ten leaves written: langoustine (oven roast and boil, twelve
records and not one internal temperature), chuck roast (oven roast and slow cooker, the 145 °F slicing figure
against the 195–205 °F shredding one), brisket (braise and slow cooker, and a test kitchen that staged the oven
on the meat's own temperature), top round roast (braise and slow cooker, 129 °F to 205 °F on one lean cut) and
rump (grill and oven roast, with a full time-by-doneness table). 108 cuts remain unrated.
v0.11.0.15 - Five more unrated cuts improved and rated under `IMPROVE_CUT_FILES.md`: turkey thigh
(braise and smoker, both at the four-source gate, 325–350 °F and 180–250 °F), pork jowl (oven roast and pan
fry, which close the cut's long-standing group gap with a Thai roast and a Korean fry), roasted tomatoes (grill
and pan fry, nine new records and not one internal temperature), mahi mahi (air fryer at three records, and a
grill leaf where 130 °F and 145 °F disagree by fifteen degrees) and turbot (grill with four culinary groups and a
55 °C pull, and sous vide at two records). 113 cuts remain unrated.
v0.11.0.14 - Five chicken cuts with no reading yet improved and rated under `IMPROVE_CUT_FILES.md`:
chicken thigh (braise and pan fry, both to 175 °F for the second half of their records), whole chicken (air fryer
and grill, the grill at 350–450 °F indirect with four different finishing figures), chicken leg (air fryer and
grill, all nine records at 165 °F with one chef-practice band to 185 °F), bone-in breast (air fryer and grill,
where the grill pulls at 160 °F and the rest carries it to 165 °F) and chicken breast (oven roast with a
weight-to-time table, and sous vide at 63–66 °C, which contradicts the cut's own 74 °C). 118 cuts remain
unrated.
v0.11.0.13 - Three more unrated cuts improved and rated: burbot, plaice and sole, and the nine
leaves they owed. Burbot gained an oven bake from four Finnish and Russian pages (180–200 °C, 20–40 minutes
by weight), a braise from three (German, Russian, Finnish) that states no temperature at all, and a smoker
written as a searched negative; plaice gained a pan fry from five Swedish, Danish and German pages, a grill
from four whose only probe record pulls at 55 °C and rests to 60 °C, and a smoker standing at one record;
sole gained pan sear, oven bake and grill, the last carrying the cut's first 63 °C figure. 123 cuts remain
unrated.
v0.11.0.12 - Five unrated cuts improved and rated, and the nine child leaves their `methods:`
lines promised: perch (grill, oven bake and smoker leaves, 150–225 °C cook heats, one 50–52 °C figure), whitefish
(pan fry, grill and smoker leaves, 60–80 °C smoke and about 60 °C inside), trout (grill and oven roast leaves,
55–70 °C core from three of four pages), rump roast (braise and slow cooker leaves, 163–177 °C covered and the
88–96 °C shredding band against the 50–70 °C slicing bands) and lamb brisket (an oven roast leaf with an 88–93 °C
core, and a slow cooker leaf that stands one source short of the gate).
v0.11.0.11 - Kåldolmar (Swedish cabbage rolls) added with time-only STEAM, one-sided Combi-Crisp and a gentle 150 °C bake. README and guide counts now show 32 Ninja Combi recipes.
v0.11.0.10 - Five unrated cuts improved and rated, and the three leaves the `methods:` lines
promised: beef burger (a charcoal grill leaf from four pages, Group B and the Swedish 70 °C), cod fillet (an
oven roast leaf, 175-200 °C, none of the four stating an internal figure), goat shank (a slow cooker leaf,
6-10 hours on low from American, Indian and Australian pages), pork cheek (a slow cooker leaf, all four
sources Group B) and rack of lamb (a grill leaf that ends at 120-130 °F for medium-rare, Group B and C). The
same version line carries the three declared leaves added earlier in the branch: pork loin roast slow cooker,
lamb shoulder braise and lamb shoulder slow cooker.
v0.11.0.9 - Five unrated cuts improved and rated: turkey breast (an American smoked-breast cook
at 225 °F, pulled at 160 °F), whole turkey (a smoked bird pulled at 175 °F in the thigh and 160 °F in the
breast, with a per-weight chart), whole duck (a two-stage smoke, 225 °F to 145 °F in the thigh then 300 °F to
165 °F in the breast), pork loin roast (smoked at 225 °F, pulled at 135 °F) and lamb shoulder (six hours at
250–275 °F, then a foil-pan braise at 300 °F to 200–205 °F). All five filled a smoker stub, and three of the
five registered `smoker` in `methods:` where it had been missing.
v0.11.0.8 - Five unrated cuts improved and rated: reindeer loin (a Finnish Culinari fillet guide
filling the empty pan-sear leaf, and a Swedish Wild 125 °C oven record filling the oven leaf), venison leg
(a British hot roast and a German low oven, both pulled at 58 °C, in the oven leaf, plus a Swaledale Balkan
braise in the braise leaf), St. Louis ribs (grill and smoker leaves created with one fetched cook each),
kangaroo fillet (a hot-BBQ Australian striploin at 57 °C filling the grill stub) and duck breast (a Danish
sous-vide leaf at 58 °C for a method that had none).
v0.11.0.7 - Five unrated cuts improved and rated: lamb neck fillet (a BBC slow-cooker record
filling the empty leaf), ostrich fillet (a South African braai espetada filling the empty grill leaf, and a
flag on two unsourced profile figures), venison shoulder (a German covered oven braise with the leaf's first
core temperature, 80-85 °C), chicken wing (a Swedish oven record at 250 °C and 70-75 °C at the bone, the
cut's first Group D source) and goat leg (a Greek whole-leg pressure-cooker record).
v0.11.0.6 - Five unrated cuts improved and rated: mackerel (a Chinese plain-steam record for the
steam leaf and a Spanish Atlantic caballa pan-sear record), chicken thigh bone-in (a second sous-vide source
with the USDA 7-log time-for-temperature table), tri-tip (a Californian Santa Maria grill record, fourth
source and first consensus section, plus anatomy written into the cut profile), tomahawk (a South African
reverse-sear record, the cut's first Group C source) and ribeye steak (a Danish air-fryer record carrying a
four-step core chart, the cut's first Group D source).
v0.11.0.5 - Five more unrated cuts read, worked and rated: pikeperch (a Turkish sudak oven
record, its first Group C source), flank steak (a Swedish grilled record and a flag on five unverified
cookbook rows), and arctic char, swordfish and pork loin steak rated with their failed searches recorded.
v0.11.0.4 - Five cut files improved from fetched sources, skipping the thirty newest: goat
chop (a Vietnamese galangal-lemongrass grill record, taking that leaf to four sources and the cut to
Culinary Group A), quail (a US cabinet smoke pulled at 165 °F), hake (two Swedish oven recipes that
publish 52 °C and 44-50 °C, the cut's first internal temperatures), sea bass (an Italian grilled record
printing 63 °C, the fourth grill source) and herring (a Swedish böckling recipe at a constant 60 °C).
v0.11.0.3 - Five cut files improved from fetched sources, in queue order: pheasant leg
(Italian braise, Hungarian oven-bag legs), roe deer haunch (Italian slow cooker and a second numeric
oven source), eel (language index, behaviour table and two prominent recipes), pork tenderloin (a
method-specific pan-sear profile and two invented temperatures removed) and ground lamb (the steam
method registered with its leaf).
v0.11.0.2 - The Latvian kitchen is in the cuisine catalogue: 105 rows across the five
sections, each one with a Swedish name, and the six grades that cannot reach the documented floor
listed with the reason. The i18n files name the kitchen, and the source survey records maju-garsa.lv
as cultural context only, because its pages state no quantities and no temperatures.
v0.11.0.1 - Six white-fish cut files improved from fetched sources: monkfish, flounder,
pike, redfish, gilt head bream and pollock. Missing method leaves written, cut-level recipes and
language indexes added, and a grilled-pollock leaf that had normalised every source to 60 °C rewritten
from the pages themselves (four invented temperature lines removed).
v0.11.0.0 - The setup flow asks which MEATER product the app should see and names the
matching presenter file to flash: MEATER+ (accepted for any probe), plain MEATER, or MEATER 2 / Pro.
The board, the secrets and the sensors are identical in all three; only the file and what the app is
shown change. The choice is recorded with the entry, and the picker looks for the entity ids of that
file's board name.
v0.10.10.0 - The presenter's app connection works end to end: the Plus state
characteristic follows the block's link instead of the app's own, and the five Plus characteristics
carry notify, which is what the app subscribes to. The app lists the board as a MEATER+, connects,
shows the probe and starts a cook.
v0.10.9.33 - The presenter's sensors are found, not assumed: the flow tries the
bundled entity ids, then the board's sensor names (a board that already existed keeps the ids it
was first given), and shows the result in a picker. The presenter also advertises an Apption Labs
address and the name MEATER, the two things the app's scan filters on.
v0.10.9.32 - Probe setup offers two paths again: a MEATER through the ESP32 presenter,
or any sensors that already exist. The presenter reads the block and serves the same probe to the
MEATER app, so one reading reaches Home Assistant and the app.
v0.10.9.31 - Emulator reference in docs/MEATER_BLE_EMULATOR.md: setup, GATT, encodings, gates, runbook.
v0.10.9.30 - MEATER Plus emulation works: the probe serves the Plus characteristics and pairs,
connects and cooks as a Plus.
v0.10.9.29 - Type 128 (MEATER Plus) was tried and initially rejected: it expects Plus-only characteristics.
v0.10.9.28 - Ambient is displayed: a plain PROBE type needs ambient at least 5 C above internal,
so ra carries the correction.
v0.10.9.27 - The virtual probe carries a whole cook: Start Cook reaches Estimating Cook Time,
and the log-mode write the app sends is accepted.
v0.10.9.26 - Temperature and battery encoding written down from the source: little-endian
1/16 C pairs, ambient as a correction, two-byte battery.
v0.10.9.25 - The app finds, pairs and reads a virtual MEATER probe over the emulator's
emulated Bluetooth, from the recipe the ESP32 attempt left behind.
v0.10.9.24 - scripts/meater_emulator.sh: one command per step to run the app in an emulator,
check the ports, and fire the probe packet from inside the guest.
v0.10.9.23 - MEATER Link's switch is in Settings and was turned on in the emulator, but the
listener still does not start: its gate is a different stored flag set by the older devices list.
v0.10.9.22 - The app was run in an Android emulator here: it installs and works, but nothing
listens on 7878/7887 until its own MEATER Link switch (a stored flag, default off) is enabled.
v0.10.9.21 - probeId in ProbeTestMessage is a MEATERDeviceType number, not a free id; the
simulator now defaults to 0 (plain probe), and the app only applies temperatures to a paired probe.
v0.10.9.20 - The probe-simulator test needs no release and no install; the research doc now
also gives a bash /dev/udp one-liner and warns about broadcasting from a two-interface host.
v0.10.9.19 - scripts/meater_probe_sim.py sends a ProbeTestMessage to the app on UDP 7887,
so a simulated probe can be shown in the official app without any hardware.
v0.10.9.18 - MEATER Link's version gate (identifier 21578, major 17, minor 4) and the
probe-injection message on UDP 7887 are known, so a fake probe can be fed to the official app
without any hardware.
v0.10.9.17 - The full BLE UUID map, the MEATER Link field tables and the probe-simulator
protocol on UDP 7887 are now written down; the Pro and dock UUIDs are in the app after all,
the earlier zero-hit claim being a case-sensitive search.
v0.10.9.16 - MEATER Link is in every app version checked, including 5.1.0: the app
broadcasts and listens on UDP 7878 and carries Wire protobuf, so reading a WiFi dock is a
client job, not an emulator. The earlier "removed / transport missing" claim came from an
APK that was Aptoide, and is withdrawn.
v0.10.9.15 - The Block's LAN channel is UDP 7878 with a readable protobuf schema,
not HTTP (HTTP is firmware download only); the transport code is missing from the old
decompile, so reading a real block is open but small, not ruled out by design.
v0.10.9.14 - MEATER's own Pro guide says the Pro charger is a Bluetooth repeater
that the app depends on, not an empty dock, so the README now says what local reading
costs there: the dock keeps the app chain and its range, the ESP32 keeps the cook local.
v0.10.9.13 - A MEATER Block / Smart Charger is offered as the relay it is
and the step asks which probe model it relays, since its advertisement never names a
MEATER service; the charger remains the only thing refused. The Pro's own dock is not
a relay at all, so reading a Pro directly bypasses nothing.
v0.10.9.12 - The Pro / 2 Plus question is answered from Emkraan's const.py:
c9e2746c is the probe itself and dcbb67ca is its dock, which is not connectable at all, so
there is no relay to bypass for a Pro; a MEATER Block or Smart Charger is a separate
connectable device that this repo does not offer yet.
v0.10.9.11 - A MEATER+ charger that advertises both its charger service and the
MEATER service is offered as the relay it is, instead of being refused as a charger; a
charger that advertises only its own service is still refused.
v0.10.9.10 - The MEATER+ charger relays the probe and advertises as a MEATER, so
the local reader is not a bypass for that family; the docs now separate that chain from a
MEATER Block base station, where a probe's single connection is what limits us.
v0.10.9.9 - Two probes of one family share one board: meater-two.yaml and
meater-pro-two.yaml include the per-probe block file twice, so the first probe keeps its
entities and the second arrives as *_2. The docs also say plainly that reading a probe locally
means a MEATER Block/app cannot hold it at the same time.
v0.10.9.8 - Several probes of one family are supported: the flow writes the next
numbered secrets key (`meater_mac_address_2`, …) instead of overwriting the address the first
probe is flashed with, and only the first one matches the shipped board name.
v0.10.9.7 - Adding a MEATER writes the probe address and names the entities the
bundled ESPHome file will create, so the flow no longer asks for sensor ids that cannot exist
until that file is flashed; a renamed board is one Configure away. The add path is named for
the whole MEATER family, not just the Plus.
v0.10.9.6 - A probe heard only by its primary advertisement (a Bluetooth proxy
sometimes drops the scan response that carries its name and service UUID) is now configured by
picking its model, instead of being refused although its address was right.
v0.10.9.5 - The config flow hears nearby MEATER probes through Home Assistant's
Bluetooth integration, without connecting to them, and writes the chosen address into the
ESPHome secrets.yaml — so the address no longer has to be hunted down in a third-party
scanner app. It also says which YAML file matches the probe it heard. Still in this line: one
ESPHome file per probe family (meater.yaml for MEATER / MEATER+, meater-pro.yaml for MEATER
Pro / 2 Plus, because a BLE sensor binds to a single service UUID), a stall watchdog and an
active-read keepalive in both readers, an ambient plausibility guard, and manufacturer-ID
discovery in the app. Also still in this line: an agent that answers with an empty [] has failed, not answered: the
parser rides along as a validator, so the backup agent is asked instead of the cook seeing an
error. Also still in this line: the AI call waits as long as the provider asks (up to 60 s)
before handing over, the recipe is written for a cook first and the appliances second, and a
step that reads like a control-panel display is rejected
"""

DOMAIN = "kitchen_cooking_engine"

DEFAULT_LANGUAGE = "en"
SUPPORTED_LANGUAGES = ("en", "sv", "da")

# Panel version - This is updated automatically by generate_frontend_data.py
# when the integration is installed/updated. Do not edit manually.
# ⚠️ The RELEASE version must match in ALL 3 locations on every release:
#   1. manifest.json        → "version": "..."
#   2. __init__.py           → __version__ = "..."
#   3. __init__.py line 4    → Last Change: v...
#   4. const.py line 4       → Last Change: v...
#   PANEL_VERSION below is auto-incremented — do NOT edit manually.
PANEL_VERSION = "a6953f8313"

# Configuration keys
CONF_TEMPERATURE_SENSOR = "temperature_sensor"
CONF_AMBIENT_SENSOR = "ambient_sensor"
CONF_BATTERY_SENSOR = "battery_sensor"
CONF_TEMPERATURE_UNIT = "temperature_unit"
CONF_INDICATOR_LIGHT = "indicator_light"
CONF_NOTIFY_SERVICE = "notify_service"
CONF_TTS_ENTITY = "tts_entity"
CONF_MEDIA_PLAYER = "media_player"
CONF_PERSISTENT_NOTIFICATIONS = "persistent_notifications"  # Enable/disable sidebar notifications

# Appliance device control configuration keys
CONF_POWER_OUTLET = "power_outlet"          # Switch/outlet entity to control power
CONF_START_BUTTON = "start_button"          # Button/switch entity to start cooking
CONF_AUTO_SHUTOFF = "auto_shutoff_enabled"  # Auto turn off when complete
CONF_AUTO_START = "auto_start_enabled"      # Enable remote start
CONF_AI_AGENT_ID = "ai_agent_id"            # OpenAI conversation agent ID for AI Recipe Builder

# Temperature units
TEMP_CELSIUS = "celsius"
TEMP_FAHRENHEIT = "fahrenheit"

# Cooking session states
STATE_IDLE = "idle"
STATE_SETUP = "setup"
STATE_COOKING = "cooking"
STATE_APPROACHING = "approaching"
STATE_GOAL_REACHED = "goal_reached"
STATE_RESTING = "resting"
STATE_COMPLETE = "complete"

# Temperature calculation constants
APPROACHING_THRESHOLD_C = 5  # Notify when within 5°C of target
FIVE_MIN_REMAINING_THRESHOLD = 5  # Notify when 5 minutes remaining
PROGRESS_START_OFFSET_C = 10  # Offset below min temp for progress calculation
MINUTES_PER_DEGREE_C = 2.5  # Rough ETA estimate (varies by cut/method)

# Attribute keys
ATTR_PROTEIN = "protein"
ATTR_CUT = "cut"
ATTR_CUT_DISPLAY = "cut_display"
ATTR_DONENESS = "doneness"
ATTR_TARGET_TEMP_C = "target_temp_c"
ATTR_TARGET_TEMP_F = "target_temp_f"
ATTR_MIN_TEMP_C = "min_temp_c"
ATTR_MIN_TEMP_F = "min_temp_f"
ATTR_MAX_TEMP_C = "max_temp_c"
ATTR_MAX_TEMP_F = "max_temp_f"
ATTR_CURRENT_TEMP = "current_temp"
ATTR_AMBIENT_TEMP = "ambient_temp"
ATTR_BATTERY_LEVEL = "battery_level"
ATTR_PROGRESS = "progress"
ATTR_ETA_MINUTES = "eta_minutes"
ATTR_CARRYOVER_TEMP = "carryover_temp"
ATTR_REST_TIME_MINUTES = "rest_time_minutes"
ATTR_REST_TIME_REMAINING = "rest_time_remaining"
ATTR_USDA_SAFE = "usda_safe"
ATTR_COOKING_METHOD = "cooking_method"
ATTR_SESSION_START = "session_start"
ATTR_REST_START = "rest_start"
ATTR_NOTES = "notes"
ATTR_TEMP_HISTORY = "temp_history"
ATTR_TIP_SENSOR = "tip_sensor"
ATTR_AMBIENT_SENSOR = "ambient_sensor"
# Phase 4: Multi-appliance session attributes
ATTR_ACTIVE_APPLIANCES = "active_appliances"
ATTR_PRIMARY_APPLIANCE = "primary_appliance"
ATTR_SECONDARY_APPLIANCES = "secondary_appliances"
ATTR_MULTI_COOK_SESSION_ID = "multi_cook_session_id"

# Service names
SERVICE_START_COOK = "start_cook"
SERVICE_STOP_COOK = "stop_cook"
SERVICE_SET_TARGET = "set_target"
SERVICE_START_REST = "start_rest"
SERVICE_COMPLETE = "complete_session"
SERVICE_SET_NOTES = "set_notes"
SERVICE_APPLIANCE_POWER_OFF = "appliance_power_off"
SERVICE_APPLIANCE_START = "appliance_start"
# Phase 4: Multi-appliance service
SERVICE_START_MULTI_APPLIANCE_COOK = "start_multi_appliance_cook"
# Simple probe service for temperature-only monitoring
SERVICE_START_SIMPLE_PROBE_COOK = "start_simple_probe_cook"

# Event names
EVENT_APPROACHING_TARGET = "kitchen_cooking_engine_approaching_target"
EVENT_GOAL_REACHED = "kitchen_cooking_engine_goal_reached"
EVENT_FIVE_MINUTES_REMAINING = "kitchen_cooking_engine_five_minutes_remaining"
EVENT_ETA_CHANGED = "kitchen_cooking_engine_eta_changed"
EVENT_REST_START = "kitchen_cooking_engine_rest_start"
EVENT_REST_COMPLETE = "kitchen_cooking_engine_rest_complete"
EVENT_COOK_STARTED = "kitchen_cooking_engine_cook_started"
EVENT_COOK_STOPPED = "kitchen_cooking_engine_cook_stopped"

# Default values
DEFAULT_APPROACHING_THRESHOLD = 90  # Notify when 90% to target
DEFAULT_REST_ALERT_MINUTES = 1  # Alert 1 minute before rest complete
