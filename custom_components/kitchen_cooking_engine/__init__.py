"""Kitchen Cooking Engine - Home Assistant Integration.

Last Updated: 30 Dec 2026
v0.11.11 - IMPROVE_CUT_FILES pass on roasted_sweet_potato: 21 records across air_fryer (6), oven_bake (5), oven_roast (6) and new pressure_cooker (4); culinary_groups A-D on the cut, oven_bake and oven_roast, A/B on air_fryer and pressure_cooker; oven-bake and oven-roast Temperature consensus opened over 4 numeric records each; new Korean air-fryer, Danish oven-bake, Italian and Turkish oven-roast records; method sweep still open (steam, grill, boil). Previous: v0.11.10 - Framework v0.1.11 cleanup: synced repo rituals, added Resources sections and Philosophy pointers, updated framework version pointers, and bumped version. Previous: v0.11.8 - IMPROVE_CUT_FILES pass on roasted_potatoes: 17 records across air_fryer (6), oven_roast (7) and new boil (4); culinary_groups A-D on the cut and oven_roast, B/D on air_fryer, B/C/D on boil; oven-roast Temperature consensus opened over 3 numeric records; new Turkish and Danish oven-roast, Danish air-fryer and four boil records; method sweep still open (steam, pressure_cooker, grill). Previous: v0.11.7 - IMPROVE_CUT_FILES pass on roasted_parsnips: 10 records across air_fryer (6) and oven_roast (4), culinary_groups set on the cut and both leaves, oven-roast Temperature consensus opened over 4 numeric records, air-fryer comparator table, Summary, Collection status, language index and dated negative searches (Group C and method sweep still open). Previous: v0.11.6 - IMPROVE_CUT_FILES pass on roasted_carrots: 33 records across six leaves, one new fetched Japanese Delish Kitchen simmer record (Group A), negative temperature searches logged, and a fourth boiled-beet record (Japanese Delish Kitchen) closing the roasted_beets boil floor. Previous: v0.11.5 - IMPROVE_CUT_FILES pass on roasted_beets: 9 records across oven_roast (6) and a new boil leaf (3), three new fetched Turkish, Swedish and Polish boil records, culinary_groups set on the cut, method sweep still open. Previous: v0.11.4 - IMPROVE_CUT_FILES pass on baked_potato: 14 records across oven_bake (6) and air_fryer (8), four new fetched sources (Turkish, Swedish), culinary_groups A-D, temperature evidence and language index; method sweep left open. Previous: v0.11.3 - Framework v0.1.2 cleanup: copilot instructions, CHORES, ritual version and record text, and old branch timelines. Previous: v0.11.2 - Framework shape: REPO_FRAMEWORK.md, global framework reference in AGENTS.md, local framework copy removed, refreshed copied rituals, and bug-fix orchestrator role. Previous: v0.11.1.12 - KCE framework migration: framework/ and framework/rituals/ folders for build, self-research, cut, bugfix and debugger. Previous: v0.11.1.11 - IMPROVE_CUT_FILES pass on bell_peppers: cut rebuilt with five leaves (new oven_bake), 30 records, 11 new fetched sources. Previous: v0.11.1.9 - IMPROVE_CUT_FILES pass on button_mushrooms: cut rebuilt with nine leaves (new deep_fry), 47 records, 15 new fetched sources. Previous: v0.11.1.8 - IMPROVE_CUT_FILES pass on spinach: cut rebuilt with four leaves (new boil and air_fryer), 20 records, 12 new fetched sources. Previous: v0.11.1.7 - IMPROVE_CUT_FILES pass on green_beans: cut rebuilt with six leaves (new air_fryer and grill), 31 records, 15 new fetched sources. Previous: v0.11.1.6 - Android app fixes: the WebView cut-selection bridge now posts the start-cook callback to the main thread so a changed cut replaces the active cook; a connectedDevice foreground service owns the BLE link, the reconnect loop and the ongoing cook notification so a cook continues when another app is used or the screen is off; "Done adjusting" keeps the adjusted target temperature and the cut-selection draft survives rotation and leaving the cut screen; window insets keep all content clear of the status bar, navigation bar and keyboard. Built APK 0.10.1.10 (versionCode 29). Previous: 0.11.1.5 - continues the IMPROVE_CUT_FILES passes on the oldest-updated cuts across lamb, game, pork, beef, fish, poultry and vegetables, ending with whole_chicken (22 method leaves, 243 records); sparse leaves rebuilt to at least four fetched records and new methods registered. The fish tree is split into salmonids, gadoids, flatfish, other sea fish, freshwater fish, oily fish, tuna and shellfish, with trout named Brown Trout (Öring), a new rainbow_trout cut, and the Swedish salmonids label Ädelfiskar. Panel Fahrenheit range fix. LitElement is bundled locally so the panel works offline. Lifecycle cleanup: register once, unregister on the last unload. Hassfest and test CI workflows added. Previous: v0.11.1.4 - Third-pass IMPROVE_CUT_FILES research on beef_burger and ground_beef in relay mode: fresh Planner, Researcher and Reviewer per cut, Reviewer sign-off, new method leaves and records, updated counts and timeline. Previous: v0.11.1.3 - Second-pass cut-file research on beef shank, brisket and chuck roast under IMPROVE_CUT_FILES in relay mode: fresh Planner, Researcher and Reviewer per cut, Reviewer sign-off, new records and groups, updated counts and timeline. Previous: v0.11.1.3 - Second-pass cut-file research on beef shank, brisket and chuck roast under IMPROVE_CUT_FILES in relay mode: fresh Planner, Researcher and Reviewer per cut, Reviewer sign-off, new records and groups, updated counts and timeline. Previous: v0.11.1.2 - Research four beef cuts chosen by oldest-updated order (beef shank, brisket, chuck roast, short ribs) with the fixed Planner/Researcher/Reviewer protocol and relay mode; add the short ribs grill leaf and close all four cuts with Reviewer sign-off. Previous: v0.11.1.2 - Fix Fahrenheit range conversion in the panel: convert both ends of a range and drop redundant Fahrenheit parentheticals when a Celsius value already exists. Previous: v0.11.1.1 - Register the appliance_power_off and appliance_start services (PR #128), so the services advertised in services.yaml can be called from automations and the panel, and add a regression test for service registration. Previous: v0.11.1.0 - New cut-file research system: the score and improvement-potential number are removed; cuts are chosen oldest-updated first with scripts/oldest_cuts.py; fixed Top/Planner/Researcher/Reviewer role files and RESEARCH_PROTOCOL_V2.md; cut and leaf files carry culinary_groups (A-D) and the panel shows them; better test-run cuts are salvaged (roasted_beets, short_ribs, monkfish, beef_shank, pork_sausage, roasting_joint, goose_leg, roasted_carrots); release notes now include a real What's new summary. Previous: v0.11.0.42 - Batch 0.11.0.42 rates bell peppers, cabbage and cauliflower. Readings: bell peppers 1450, cabbage 1698, cauliflower 1290. The bell-pepper and cauliflower air-fryer leaves were rebuilt on six fetched recipes each, two fetched sautéed-pepper recipes replaced one adapted record, and three copied English profiles were rewritten. All 38 cuts in this queue now carry a research rating; 0 remain unrated. Previous: v0.11.0.41 - Batch 0.11.0.41 rates caramelized onions, roasted onion, roasted garlic, leeks and portobello mushrooms. Readings: caramelized onions 2162, roasted onion 1834, roasted garlic 2562, leeks 1842, portobello mushrooms 1538. The portobello air-fryer leaf was rebuilt on six fetched US recipes, two fetched sautéed-onion recipes replaced one adapted record, and four copied English profiles were rewritten. 3 cuts remain unrated. Previous: v0.11.0.40 - Batch 0.11.0.40 rates asparagus, broccoli, Brussels sprouts, green beans and spinach. Asparagus 1714, green beans 1602 and spinach 2258 were rated on their existing full leaves. Broccoli 1626 and Brussels sprouts 1594 had their air-fryer leaves rebuilt on six fetched recipes and one adapted record replaced in the oven-roast broccoli and pan-fried Brussels leaves. 8 cuts remain unrated. Previous: v0.11.0.39 - Batch 0.11.0.39 rates baked potato, roasted potatoes, roasted sweet potato, roasted beets and roasted parsnips. Four adapted air-fryer leaves were rebuilt on fetched recipes: baked potato 2146, roasted potatoes 2146, roasted sweet potato 1898 and roasted parsnips 2226. Roasted beets 2658 was rated on its single existing leaf. The oven-roast potato leaf replaced an adapted record with BBC Food and RecipeTin Eats. 13 cuts remain unrated. Previous: v0.11.0.38 - Batch 0.11.0.38 rates acorn squash, butternut squash, spaghetti squash, zucchini and eggplant. Acorn squash 2258 and butternut squash 1986: rated on existing full leaves with rewritten method profiles. Spaghetti squash 2322: rated on two leaves. Zucchini 1682: rated on four leaves and rewrote the air-fryer profile. Eggplant 970: its air-fryer leaf rebuilt on six fetched recipes after three cookbook adaptations were removed. 18 cuts remain unrated. Previous: v0.11.0.37 - Batch 0.11.0.37 rates two pork cuts, two rib cuts and corn on the cob. Pork shoulder 1695: added US records to all three leaves and three real slow-cooker recipes. Baby back ribs 1375: replaced an adapted grill record with four fetched US recipes and added two US smoker records. Spare ribs 1951: created the missing grill leaf on six US records and rebuilt the empty smoker leaf on five US records. Pork belly -353: filled braise, pan-fry, slow-cooker and sous-vide leaves to five records each. Corn on the cob 1178: replaced four adapted air-fryer records with six real ones and added NYT oven corn. 23 cuts remain unrated. Previous: v0.11.0.36 - Batch 0.11.0.36 rates three poultry cuts, ham and pork tongue. Turkey leg 2286: its smoker leaf rebuilt on three fetched records (US, Jamaican jerk, charcoal kettle) and remains one short. Turkey burger 1926: added an Indian masala air-fryer record and rewrote the grill profile. Ground chicken 2198: added a Chinese braise and a US pan-fried patty and rewrote the braise profile. Ham 1855: rated as it stands on three full leaves. Pork tongue 2559: added a Mexican slow-cooker record and rewrote the braise profile. 28 cuts remain unrated. Previous: v0.11.0.35 - Batch 0.11.0.35 rates five poultry cuts. Duck leg confit 2662: its oven-confit leaf was rebuilt on five fetched records, and the derived pull temperatures were removed. Whole goose 2598: Chinese-American and Russian records were added, and a duplicated paragraph was removed. Goose breast 2566: two fabricated records per leaf were removed and replaced by three real oven records and two real pan-sear records; both leaves remain short. Goose leg 2382: both leaves were rebuilt on real goose-leg recipes. Goose thigh 2230: its existing eight records were rated and mislabelled German Group D labels corrected to Group B. 33 cuts remain unrated. Previous: v0.11.0.35 - Batch 0.11.0.35 rates five poultry cuts. Duck leg confit 2662: its oven-confit leaf was rebuilt on five fetched records, and the derived pull temperatures were removed. Whole goose 2598: Chinese-American and Russian records were added, and a duplicated paragraph was removed. Goose breast 2566: two fabricated records per leaf were removed and replaced by three real oven records and two real pan-sear records; both leaves remain short. Goose leg 2382: both leaves were rebuilt on real goose-leg recipes. Goose thigh 2230: its existing eight records were rated and mislabelled German Group D labels corrected to Group B. 33 cuts remain unrated. Previous: v0.11.0.34 - Five more unrated pork cuts improved and rated. Cured ham 1919: a fourth smoker record (Napoleon, Canada) and a new slow-cooker leaf on four fetched US recipes; slow_cooker registered. Fresh ham 2271: oven-roast leaf rewritten on four fetched records (Cuban, US x2, Norwegian) and a new smoker leaf on four fetched US records; smoker registered. Cheek 2271: braise leaf rewritten on four fetched records (Sichuan, Spanish, Polish, Danish) and a new slow-cooker leaf on four fetched records; both leave time/tenderness because no source publishes a core temperature. Liver_pork 1407: four fetched leaves (pan fry, pan sear, braise, oven bake). Pork_liver 1343: both existing pan leaves extended by one fetched record each and two new braise/oven-bake leaves. 38 cuts remain unrated. Previous: v0.11.0.33 - Five more unrated pork cuts improved and rated. Pork chop 863: its smoker leaf rewritten on four fetched US records (Hey Grill Hey, Smoked BBQ Source, Smoking-Meat.com, Salt Pepper Skillet) and smoker registered in methods. Pork shoulder steak 471: a fourth sous-vide record (Voresmad.dk/Karsten Tanggaard, Denmark, 54 C / 4 h); oven-broil remains a two-record short leaf. Secreto 767: a fourth record in each of four leaves - braise (cesarnieto.com, 45-60 min simmer), charcoal grill (braburagrills.com, 62-65 C), oven roast (carnescamponatura.com, 63-65 C) and sous vide (sousvide20.dk/Karsten Tanggaard, 60 C / 4 h). Ground pork 1503: a fourth pan-fry record (koket.se, Sweden), plus new grill and steam leaves on four records each; grill and steam registered in methods, the research flag left at 0. Pork sausage 1823: two new grill records (The Online Grill boerewors, The Meatwave sai ua), a fourth pan-fry record (Ostry-Sklep kielbasa) and a new oven-roast leaf on four records; oven_roast registered, the flag left at 0. 43 cuts remain unrated. Previous: v0.11.0.32 - Two rated lamb cuts got their Group A records. Lamb loin chops 2079: a fifth grill record (Bill Kim's Korean BBQ drunken chops, 350-375 F, 3 + 3 min, rest 4 min, no figure) and a fifth pan-sear record (Tiffin and Tea's Indian tandoori masala chops, 5-6 min a side, 57-60 C / 135-140 F, rest 10 min), so both leaves now cover all four groups. Lamb neck 1727: a fifth oven record (Hari Ghotra's Indian tandoori neck fillet, seared then 180 C oven 8-10 min, served pink, no figure), giving the oven leaf Group A; the slow-cooker leaf records a searched negative for Group A and stays at four records, Groups B and C. 48 cuts remain unrated. Previous: v0.11.0.31 - Five more unrated lamb cuts improved and rated. Lamb loin chops 2207: a new grill leaf on four records (American, Greek, Turkish, Danish; pulls 49-57 C), a fourth pan-sear record (Turkish Kevserin Mutfagi), and both profiles rewritten to the method's; Group A still owed. Lamb neck 1791: the slow-cooker leaf rebuilt from four real lamb-neck recipes (New Zealand, Australian, British, Moroccan), a fifth braise record (Chettinad lamb curry), and method-specific profiles on the braise and oven leaves. Lamb rib 2143: a new grill leaf on four records (Tandoori champ, Greek, Turkish Cypriot, Swedish) and the oven-roast leaf rewritten on four records; the flag stays 0 because slow-cooker and smoker were not settled. Lamb shank 1311: pressure_cooker registered with a full leaf on four records (French, American, Australian, Indian), a fifth braise record (Anglo-Indian nalli gosht), and method-specific profiles on the oven and slow-cooker leaves. Leg of lamb 2231: smoker registered with a partial leaf (one CIA record, 275 F pulled at 140 F), a fourth Greek grill record, an Indian mutton raan in the oven leaf, and its duplicate Mediterranean Dish record removed. 48 cuts remain unrated. Previous: v0.11.0.30 - Five more unrated lamb cuts improved and rated, from twenty fetched pages. Lamb burger 2143: a new pan-fry leaf on five records across all four groups (Anglo-Indian, Canadian, American, Swedish, Turkish) and two new grill records (Swedish Land, Indian Sinfully Spicy); two records publish 160 °F / 71 °C. Kofta 2231: a new oven-roast leaf on four records (Indian ×2, Middle Eastern, Turkish) with Nik Sharma's 160 °F / 70 °C, two new grill records (Russian lyulya kebab, Greek bifteki), and a pan-fry stub on one Turkish record. Mutton leg 2551: the oven-roast profile rewritten from the cut's to the method's, two Middle Eastern and Turkish records added (Amira's Pantry's 135-170 °F table), and a pressure-cooker stub. Mutton shoulder 1815: the braise profile rewritten to the method's, and a pressure-cooker stub on two Indian leads. Lamb loin roast 2655: a fourth record, D'Artagnan's 425 °F / 135 °F French persillade. 53 cuts remain unrated. Previous: v0.11.0.29 - Five more unrated cuts improved and rated, from twenty fetched pages. Venison roast 1951: a new braise leaf on four German and Swedish records (58-62 C pink against 70 C for two minutes) and the smoker stub filled with four American records whose pulls span 120-190 F. Venison steak 1759: a new charcoal-grill leaf on four North American records at 120-130 F, and a Japanese pan-sear record that holds 75 C for a minute, the cut's first Group A source. Wild boar chop 2239: two grill and two pan-sear records, including a Polish breaded cutlet (first Group D) and a farmed-versus-wild 63 C / 70 C split; the grill profile rewritten from the cut's to the grate's. Lamb chops 2175: a 500 F grill record and two pan-sear records, one Swedish, and the grill profile rewritten. Lamb cutlet 2143: rated as it stands, Group D still absent. 58 cuts remain unrated. Previous: v0.11.0.28 - Five more unrated cuts improved and rated, from eleven fetched pages. Rabbit legs 2367: a Chinese wok-then-oven stew took the braise leaf to four records and a Swedish 57 °C whole-rabbit roast took the oven-roast leaf to four, and the braise section was rewritten from the cut's to the method's. Rabbit saddle 2431: rated as it stands, both leaves four records deep and both single-group. Reindeer roast 2711: a Finnish 54 °C rump roast and a Gwich'in caribou pot roast at 250 °F took the oven-roast leaf to five and added Group B; one page was rejected for unverifiable authorship. Reindeer steak 2399: an American grill record at 130–140 °F and a Finnish tenderloin record closed both leaves at four. Venison loin 2367: a Swedish 110 °C and a Swiss 80 °C oven roast took that leaf from two to four, Groups A, B and D. 63 cuts remain unrated.
v0.11.0.25 - Five more unrated cuts improved and rated, from eleven fetched pages. Bison roast 2751: four Canadian records (Rangeland Bison, Bison Ridge via the Saskatchewan association, Taste of Canada, CBA sage rubbed) took its oven-roast leaf from two to six. Bison steak 1471: three US pan-sear records, and the leaf now shows that its 46-57 °C spread is the pull-versus-served split (Miller Bison states its own +5 °F carryover). Buffalo burger 1695: the Avec Eric water-buffalo burger, the first water-buffalo record in that cut and its fourth pan-fry source. Buffalo roast 2111: a Canadian and a British oven-roast record, which clears the distinct-tradition row that failed in October. Buffalo steak 2767: one Canadian gas-barbecue record in the grill leaf; its two leaves are still unfinished. 73 cuts remain unrated.
v0.11.0.24 - Five unrated cuts improved and rated. Scallops 2310: a new grill leaf built on four fetched Swedish/Nordic pages (Tasteline, ICA, HEBA, Big Green Egg), and the pan-sear leaf gained two fetched Swedish records plus a consensus table showing five book pulls between 44 and 54 °C. Shrimp 2630: two fetched Swedish records and a consensus in which five traditions agree on 60–62 °C. Tuna steak 2102: ICA's 31–32 °C raw-core figure, Weber's 48–52 °C and Grillfürst's 48/54/60 °C ladder added, so both leaves now state the doneness span instead of one number. Halibut fillet 1294: four measured US records at 135–140 °F closed the grill leaf's open temperature debt; a Nordic source is still missing. Bison burger 2271: four fetched pan-fry records at 130–140 °F and a grill profile rewritten from the cut's to the grate's. 78 cuts remain unrated.
v0.11.0.23 - The 26 leaves of the five cuts rated last session got the two sections they lacked: a ## Temperature consensus table built from their own records and a description of what the method does to the cut. Five cuts re-rated: hanger steak 1535, New York strip 415, picanha 1535, sirloin steak 319, skirt steak 1471. Five more unrated cuts followed: T-bone (five leaves closed, 1151), Baltic herring (rated as it stood, 566), salmon fillet (six leaves closed, 762), whole salmon (measured only, three leaves unfinished, 2878) and lobster tail (two leaves closed, 2230). 83 cuts remain unrated.
v0.11.0.22 - The owed grill leaf for beef_tenderloin_roast was written from five fetched pages, Groups B and D, flag 1.
Six more pages went into five more unrated cuts, readings 2271, 2271, 1703, 2303, 1607 and 2207. 88 cuts remained unrated.
v0.11.0.21 - Five more unrated beef cuts given a reading from nine fetched pages: tenderloin roast (two Swedish low-oven records, now Groups A-D), prime rib (first Group C record, a Turkish whole ribeye with no core temperature), sirloin roast (both gaps closed in one pass by a Japanese skewer-tested loin roast and a Swedish sirloin roast), roasting joint (Group A gap re-examined and left open with the reason written down) and filet mignon (two Swedish records in the pan-fry leaf). Readings 2687, 2815, 2591, 2687 and 479. 93 cuts remain unrated.
v0.11.0.20 - The three leaves the last batch's surveys found and did not write are in the tree: air-fryer meatloaf (six pages, 160-165 °F), boiled liver for pâté and leverpastej (five pages, 8 to 40 minutes in water under the boil) and smoked tongue (five pages, 150 °F to 208 °F). cooking_methods_researched is now 1 on meatloaf, beef_liver and beef_tongue, and their readings are 1567, 1183 and 1087. 98 cuts remain unrated.
v0.11.0.18 - Five more unrated cuts given a reading: beef shank (new pressure-cooker leaf, five fetched pages, no probe figure in any of them), ground beef (new grill leaf, four pages), meatloaf, beef liver and beef tongue, with nine older leaves given the group labels and temperature discussions they lacked. 98 cuts remain unrated.
v0.11.0.17 - Five more unrated cuts given a reading with seven fetched leaves: round roast, wild boar shoulder, sirloin tip roast, salmon steak and haddock. 103 cuts remain unrated.
v0.11.0.16 - Five more unrated cuts rated under IMPROVE_CUT_FILES.md with ten fetched leaves: langoustine, chuck roast, brisket, top round roast and rump. 108 cuts remain unrated.
v0.11.0.15 - Five more unrated cuts improved and rated under IMPROVE_CUT_FILES.md: turkey thigh (braise and smoker), pork jowl (oven roast and pan fry), roasted tomatoes (grill and pan fry), mahi mahi (air fryer and grill) and turbot (grill and sous vide). Ten leaves written from fetched pages, two of them short of the four-source gate. 113 cuts remain unrated.
v0.11.0.14 - Five chicken cuts with no reading yet improved and rated under IMPROVE_CUT_FILES.md: chicken thigh (braise and pan fry), whole chicken (air fryer and grill), chicken leg (air fryer and grill), bone-in breast (air fryer and grill) and chicken breast (oven roast and sous vide). Ten leaves written from fetched pages, the sous vide leaf at three pages. 118 cuts remain unrated.
v0.11.0.13 - Three more unrated cuts improved and rated: burbot, plaice and sole, with nine leaves behind them. Burbot gained oven bake (four Finnish and Russian pages, 180-200 C, 20-40 min by weight), braise (three sources, German, Russian and Finnish, gate open) and a smoker searched negative; plaice gained pan fry (five Swedish, Danish and German pages), grill (four pages, the only probe record pulling at 55 C and resting to 60 C) and smoker (one record, gate open); sole gained pan sear, oven bake and grill, the last with a 145 F / 63 C pull. 123 cuts remain unrated.
v0.11.0.12 - Five unrated cuts improved and rated, and the nine child leaves their `methods:` lines promised: perch, whitefish, trout, rump roast and lamb brisket. The Kåldolmar work of v0.11.0.11 is unchanged.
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

from __future__ import annotations

import logging
import os
from pathlib import Path

import voluptuous as vol
import yaml as _yaml

from homeassistant.components.frontend import (
    add_extra_js_url,
    async_register_built_in_panel,
    async_remove_panel,
    remove_extra_js_url,
)
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import ATTR_ENTITY_ID, Platform
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.exceptions import (
    ConfigEntryError,
    ConfigEntryNotReady,
    ServiceValidationError,
)
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import entity_registry as er

from .const import (
    DOMAIN,
    SERVICE_START_COOK,
    SERVICE_STOP_COOK,
    SERVICE_START_REST,
    SERVICE_COMPLETE,
    SERVICE_SET_NOTES,
    SERVICE_SET_TARGET,
    SERVICE_APPLIANCE_POWER_OFF,
    SERVICE_APPLIANCE_START,
    SERVICE_START_MULTI_APPLIANCE_COOK,
    SERVICE_START_SIMPLE_PROBE_COOK,
)
from .api import async_register_api
from .generate_frontend_data import merge_doneness_targets

_LOGGER = logging.getLogger(__name__)

PLATFORMS = [Platform.SENSOR]

_KCE_RECIPE_DIR = os.path.join(os.path.dirname(__file__), "www", "recipes")


def _parse_kce_tag_init(content: str, tag_name: str) -> dict | None:
    """Extract and YAML-parse the body of a <!-- KCE:{tag_name} ... --> comment."""
    opening = f"<!-- KCE:{tag_name}\n"
    closing = "\n-->"
    if not content.startswith(opening):
        return None
    end_idx = content.find(closing, len(opening))
    if end_idx == -1:
        return None
    try:
        return _yaml.safe_load(content[len(opening):end_idx])
    except _yaml.YAMLError:
        return None


def _get_exp_cut_data(slug: str, cooking_method: str | None = None) -> dict | None:
    """Return cut data for an EXP_TREE slug from recipe markdown files.

    Reads the cut overview file ({slug}.md) for defaults, then overlays
    any per-method overrides from the method leaf file ({slug}-{method}.md).

    Returns a dict with keys:
        name, name_long, category, meat,
        rest_time_min, rest_time_max, carryover_temp_c,
        doneness_temps: {doneness_name: {target_c, target_f, min_c, min_f,
                                         max_c, max_f, usda_safe}}
    or None if the slug is not found.
    """
    # Walk recipe dir to find {slug}.md (no hyphen in stem)
    cut_file = None
    for root, _dirs, files in os.walk(_KCE_RECIPE_DIR):
        for filename in files:
            if filename == f"{slug}.md":
                cut_file = os.path.join(root, filename)
                break
        if cut_file:
            break

    if not cut_file:
        return None

    try:
        content = open(cut_file, encoding="utf-8").read()
    except OSError:
        return None

    data = _parse_kce_tag_init(content, "CUT")
    if not data:
        return None

    # Build doneness temperature map from cut overview
    doneness_temps: dict = {}
    for d in (data.get("doneness") or []):
        if not isinstance(d, dict):
            continue
        d_name = d.get("name")
        if not d_name:
            continue
        doneness_temps[d_name] = {
            "target_c": d.get("target_c"),
            "target_f": d.get("target_f"),
            "min_c": d.get("min_c"),
            "min_f": d.get("min_f"),
            "max_c": d.get("max_c"),
            "max_f": d.get("max_f"),
            "usda_safe": bool(d.get("usda_safe", False)),
        }

    name = data.get("name") or slug.replace("_", " ").title()
    result = {
        "name": name,
        "name_long": name,
        "category": data.get("category") or "",
        "meat": data.get("meat") or "",
        "rest_time_min": data.get("rest_time_min") or 3,
        "rest_time_max": data.get("rest_time_max") or 10,
        "carryover_temp_c": data.get("carryover_temp_c") or 3,
        "doneness_temps": doneness_temps,
        "methods": list(data.get("methods") or []),
    }

    # Overlay method-specific overrides when a leaf file exists
    if cooking_method:
        method_file = None
        for root, _dirs, files in os.walk(_KCE_RECIPE_DIR):
            for filename in files:
                if filename == f"{slug}-{cooking_method}.md":
                    method_file = os.path.join(root, filename)
                    break
            if method_file:
                break

        if method_file:
            try:
                mcontent = open(method_file, encoding="utf-8").read()
                mdata = _parse_kce_tag_init(mcontent, "CUT_METHOD")
                if mdata:
                    if mdata.get("rest_time_min") is not None:
                        result["rest_time_min"] = mdata["rest_time_min"]
                    if mdata.get("rest_time_max") is not None:
                        result["rest_time_max"] = mdata["rest_time_max"]
                    if mdata.get("carryover_temp_c") is not None:
                        result["carryover_temp_c"] = mdata["carryover_temp_c"]
                    # Doneness bands: the cut file states the served target, the
                    # leaf may restate only the levels where this method differs.
                    leaf_doneness = mdata.get("doneness")
                    if leaf_doneness:
                        doneness_temps = merge_doneness_targets(
                            doneness_temps, leaf_doneness
                        )
                        result["doneness_temps"] = doneness_temps
            except OSError:
                pass

    return result

# ⚠️ VERSION — must match in ALL 3 locations on every release:
#   1. manifest.json        → "version": "..."
    #   2. HERE (__init__.py)    → __version__ = "0.11.11"
#   3. __init__.py line 4    → Last Change: v...
#   4. const.py line 4       → Last Change: v...
#   PANEL_VERSION in const.py is auto-incremented by generate_frontend_data.py.
__version__ = "0.11.11"

# Data source options
DATA_SOURCE_INTERNATIONAL = "international"
DATA_SOURCE_SWEDISH = "swedish"

# Service schema for start_cook
SERVICE_START_COOK_SCHEMA = vol.Schema(
    {
        vol.Required(ATTR_ENTITY_ID): cv.entity_ids,
        vol.Required("cut_id"): str,  # EXP_TREE slug (e.g. "ribeye_steak")
        vol.Required("doneness"): vol.In([
            "rare", "medium_rare", "medium", "medium_well", "well_done",
            "pulled", "safe", "tender", "crisp_tender", "caramelized",
            "dark_meat_optimal", "heated_through", "crispy", "charred", "done",
            # Whole-bird / specialty doneness levels
            "thigh_optimal", "thigh_rendered", "leg_rendered", "confit", "just_cooked",
            # Swedish doneness levels
            "blodig", "genomstekt", "långkokt",
        ]),
        # Method must be one of the cut's `methods:` in its KCE:CUT recipe file.
        # Validated in handle_start_cook; no hand-kept method list here.
        vol.Required("cooking_method"): cv.string,
        # Optional: data source for temperature recommendations
        vol.Optional("data_source", default=DATA_SOURCE_INTERNATIONAL): vol.In([
            DATA_SOURCE_INTERNATIONAL,
            DATA_SOURCE_SWEDISH,
        ]),
        # Optional: custom target temperature (for fine-tuning)
        vol.Optional("custom_target_temp_c"): vol.All(
            vol.Coerce(int), vol.Range(min=30, max=100)
        ),
    }
)

# Service schema for entity-targeting services (no additional params)
SERVICE_ENTITY_SCHEMA = vol.Schema(
    {
        vol.Required(ATTR_ENTITY_ID): cv.entity_ids,
    }
)

# Service schema for set_notes
SERVICE_SET_NOTES_SCHEMA = vol.Schema(
    {
        vol.Required(ATTR_ENTITY_ID): cv.entity_ids,
        vol.Required("notes"): cv.string,
    }
)

# Service schema for set_target (adjust target temp during active cook)
SERVICE_SET_TARGET_SCHEMA = vol.Schema(
    {
        vol.Required(ATTR_ENTITY_ID): cv.entity_ids,
        vol.Required("target_temp"): vol.All(vol.Coerce(int), vol.Range(min=30, max=100)),
    }
)

# Phase 4: Service schema for start_multi_appliance_cook
SERVICE_START_MULTI_APPLIANCE_COOK_SCHEMA = vol.Schema(
    {
        vol.Required("recipe_id"): vol.Any(cv.string, vol.Coerce(int)),
        vol.Optional("appliances"): vol.Schema({
            vol.Optional("oven"): cv.entity_id,
            vol.Optional("probe"): cv.entity_id,
            vol.Optional("air_fryer"): cv.entity_id,
            vol.Optional("combi"): cv.entity_id,
        }),
        vol.Optional("target_temp_c"): vol.All(vol.Coerce(int), vol.Range(min=30, max=250)),
        vol.Optional("cook_time_minutes"): vol.All(vol.Coerce(int), vol.Range(min=1, max=1440)),
    }
)

# Service schema for simple probe cook (temperature-only monitoring)
SERVICE_START_SIMPLE_PROBE_COOK_SCHEMA = vol.Schema(
    {
        vol.Required(ATTR_ENTITY_ID): cv.entity_ids,
        vol.Required("target_temp_c"): vol.All(vol.Coerce(int), vol.Range(min=30, max=100)),
        vol.Optional("session_name"): cv.string,
    }
)


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    """Initialize the integration (called before any entry setup)."""
    hass.data.setdefault(DOMAIN, {})
    _LOGGER.info("Kitchen Cooking Engine: Integration initialized")
    return True


async def async_migrate_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Migrate old config entry to new format.
    
    This function is called by Home Assistant when it detects that the
    config entry version is lower than the current integration version.
    Phase 3.1: Handles migration from v0.2 single-appliance to v0.3+ multi-appliance.
    """
    _LOGGER.info("Migrating config entry from version %s", entry.version)
    
    from .migration import async_migrate_entry as migrate_impl
    
    try:
        success = await migrate_impl(hass, entry)
        if success:
            _LOGGER.info("Config entry migration completed successfully")
        else:
            _LOGGER.error("Config entry migration failed")
        return success
    except Exception as err:
        _LOGGER.error("Error during config entry migration: %s", err)
        return False


async def _cleanup_old_entities(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Clean up old duplicate sensor entities from previous versions."""
    entity_reg = er.async_get(hass)

    # Find all entities for this integration
    entities = er.async_entries_for_config_entry(entity_reg, entry.entry_id)

    # Look for duplicate entities
    seen_unique_ids: set[str] = set()
    for entity in entities:
        if entity.unique_id in seen_unique_ids:
            _LOGGER.warning(
                "Found duplicate entity: %s (will be removed)", entity.entity_id
            )
            entity_reg.async_remove(entity.entity_id)
        else:
            seen_unique_ids.add(entity.unique_id)


async def _async_regenerate_frontend_data(hass: HomeAssistant) -> bool:
    """Regenerate the frontend JS data from backend Python files.
    
    This ensures the frontend always matches the backend data,
    eliminating discrepancies between frontend and backend.
    """
    try:
        # Import *and* run inside the executor: the generator reads
        # catalog_metadata.json at import time and reads the whole recipe tree when
        # it rebuilds the panel, so neither may happen on the event loop.
        def _regenerate() -> bool:
            from .generate_frontend_data import regenerate_panel

            return regenerate_panel()

        result = await hass.async_add_executor_job(_regenerate)
        
        if result:
            _LOGGER.info("Kitchen Cooking Engine: Frontend data regenerated from backend")
        else:
            # Degraded but usually still functional: the previously generated
            # panel keeps being served. One warning per setup, naming the likely
            # cause, instead of a bare "failed" line the Health dialog counts.
            _LOGGER.warning(
                "Kitchen Cooking Engine: frontend data could not be regenerated; "
                "serving the existing panel. www/panel-class-template.js is missing "
                "or unreadable - reinstall the integration if the panel looks stale."
            )
        
        return result
    except Exception as e:
        _LOGGER.warning(
            "Kitchen Cooking Engine: frontend data could not be regenerated: %s", e
        )
        return False



async def _async_register_panel(hass: HomeAssistant) -> None:
    """Register the sidebar panel."""
    # Only register once - check and set flag atomically
    if hass.data[DOMAIN].get("panel_registered"):
        _LOGGER.debug("Kitchen Cooking Engine: Panel already registered, skipping")
        return
    
    # Set flag immediately to prevent race conditions
    hass.data[DOMAIN]["panel_registered"] = True
    
    try:
        # Regenerate frontend data from backend before registering panel
        await _async_regenerate_frontend_data(hass)
        
        # Re-read PANEL_VERSION after regeneration (it may have been updated)
        # We need to reload the const module to get the updated value
        import importlib
        from . import const as const_module
        importlib.reload(const_module)
        panel_version = const_module.PANEL_VERSION
        
        # Get the path to the www directory
        www_path = Path(__file__).parent / "www"
        panel_js_path = www_path / "kitchen-cooking-panel.js"
        
        if not panel_js_path.exists():
            raise ConfigEntryNotReady(
                f"Panel asset is missing: {panel_js_path} does not exist and could not "
                "be regenerated. Reinstall the integration; Home Assistant will retry."
            )
        
        # Register static path to serve the panel JS. Static paths cannot
        # be unregistered in Home Assistant, so this is once per HA run
        # even across entry unload/reload; the flag is never cleared.
        if not hass.data[DOMAIN].get("static_path_registered"):
            try:
                await hass.http.async_register_static_paths([
                    StaticPathConfig(
                        url_path="/kitchen_cooking_engine_panel",
                        path=str(www_path),
                        cache_headers=False,
                    )
                ])
                hass.data[DOMAIN]["static_path_registered"] = True
            except Exception as e:
                raise ConfigEntryNotReady(
                    "Could not register the panel static path "
                    f"/kitchen_cooking_engine_panel: {e}"
                ) from e
        
        # Register the custom panel in the sidebar.
        # Cache-busting is done via ?v=panel_version on the URL.
        # The element name is a fixed stable value that matches the single
        # customElements.define() call in kitchen-cooking-panel.js.
        _LOGGER.info("Kitchen Cooking Engine: Registering panel with version %s", panel_version)
        async_register_built_in_panel(
            hass,
            component_name="custom",
            sidebar_title="Kitchen Cooking Engine",
            sidebar_icon="mdi:pot-steam",
            frontend_url_path="kitchen-cooking",
            config={
                "_panel_custom": {
                    "name": "kitchen-cooking-card",
                    "embed_iframe": False,
                    "trust_external": False,
                    "module_url": f"/kitchen_cooking_engine_panel/kitchen-cooking-panel.js?v={panel_version}",
                }
            },
            require_admin=False,
        )
        
        _LOGGER.info("Kitchen Cooking Engine: Sidebar panel registered (version %s)", panel_version)

        # Register the JS as a frontend extra module so that
        # `type: custom:kitchen-cooking-card` works in dashboards without
        # the user having to add the resource manually.
        #
        # add_extra_js_url() uses HA's built-in UrlManager
        # (hass.data["frontend_extra_module_url"]) which injects the script
        # on every frontend page load — far more reliable than writing to the
        # Lovelace resources storage, and works in both storage and YAML mode.
        resource_url = f"/kitchen_cooking_engine_panel/kitchen-cooking-panel.js?v={panel_version}"
        add_extra_js_url(hass, resource_url)
        # Remember it so unload can remove exactly what was added.
        hass.data[DOMAIN]["panel_resource_url"] = resource_url
        _LOGGER.info(
            "Kitchen Cooking Engine: Registered extra module URL: %s", resource_url
        )
    except ConfigEntryNotReady:
        # Clear the flag so the retry can register the panel again.
        hass.data[DOMAIN]["panel_registered"] = False
        raise
    except Exception as e:
        # Panel registration is not permanent misconfiguration, so the entry must
        # retry instead of sitting at a generic setup_error with no message.
        # Home Assistant backs off between attempts and the Health dialog shows
        # this cause.
        hass.data[DOMAIN]["panel_registered"] = False
        raise ConfigEntryNotReady(f"Panel registration failed: {e}") from e


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Kitchen Cooking Engine from a config entry."""
    _LOGGER.info("=" * 60)
    _LOGGER.info("Kitchen Cooking Engine: Starting integration setup")
    _LOGGER.info("=" * 60)

    hass.data.setdefault(DOMAIN, {})

    # Phase 3.1: Initialize Appliance Manager (if not already done)
    from .appliance_manager import ApplianceManager
    
    if "appliance_manager" not in hass.data[DOMAIN]:
        manager = ApplianceManager(hass)
        await manager.async_setup()
        _LOGGER.info("Appliance Manager initialized")
    else:
        manager = hass.data[DOMAIN]["appliance_manager"]
    
    # Phase 3.1: Initialize Panel Data Service (if not already done)
    from .panel_data import PanelDataService
    
    if "panel_data_service" not in hass.data[DOMAIN]:
        panel_data = PanelDataService(hass, manager)
        await panel_data.async_setup()
        hass.data[DOMAIN]["panel_data_service"] = panel_data
        _LOGGER.info("Panel Data Service initialized")
    
    # Phase 3.1: Setup appliance from this config entry
    appliance = await manager.async_setup_appliance(entry)
    if appliance is None:
        # Permanent misconfiguration: the entry names an appliance type this
        # version cannot build, so retrying cannot help. Fail with an actionable
        # message instead of loading an entry that silently has no appliance.
        appliance_type = entry.data.get("appliance_type", "meater_plus")
        raise ConfigEntryError(
            f"Unsupported appliance type '{appliance_type}'. Remove this entry and "
            "add the appliance again from the Kitchen Cooking Engine integration."
        )
    _LOGGER.info("Appliance registered: %s", appliance.name)

    # Clean up any duplicate sensor entities from old versions
    await _cleanup_old_entities(hass, entry)

    # Store the config entry data
    hass.data[DOMAIN][entry.entry_id] = {
        "config": entry.data,
    }

    # Register the sidebar panel (only once, not per config entry)
    if not hass.data[DOMAIN].get("panel_registered", False):
        await _async_register_panel(hass)

    # Register API endpoints for cooking data
    async_register_api(hass)

    # Register services
    await _async_register_services(hass)

    # Forward entry setup to platforms
    _LOGGER.info("Kitchen Cooking Engine: Setting up sensor platform...")
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    _LOGGER.info("Kitchen Cooking Engine: Integration setup complete")
    return True


# Every service this integration registers, for unload cleanup.
_REGISTERED_SERVICES = (
    SERVICE_START_COOK,
    SERVICE_STOP_COOK,
    SERVICE_START_REST,
    SERVICE_COMPLETE,
    SERVICE_SET_NOTES,
    SERVICE_SET_TARGET,
    SERVICE_APPLIANCE_POWER_OFF,
    SERVICE_APPLIANCE_START,
    SERVICE_START_MULTI_APPLIANCE_COOK,
    SERVICE_START_SIMPLE_PROBE_COOK,
)


def _async_unregister_services(hass: HomeAssistant) -> None:
    """Remove every service this integration registered."""
    for service in _REGISTERED_SERVICES:
        if hass.services.has_service(DOMAIN, service):
            hass.services.async_remove(DOMAIN, service)


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Handle removal of a config entry."""
    # Phase 3.1: Unload appliance from manager
    from .appliance_manager import get_appliance_manager

    manager = get_appliance_manager(hass)
    if manager:
        await manager.async_unload_appliance(entry.entry_id)
        _LOGGER.info("Appliance unloaded: %s", entry.title)

    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if not unload_ok:
        return unload_ok

    domain_data = hass.data.get(DOMAIN, {})
    domain_data.pop(entry.entry_id, None)

    # Shared registrations (services, panel, panel-data timer, manager)
    # belong to the integration, not one entry: only tear them down when
    # the last loaded entry unloads, so other appliances keep working.
    remaining_entries = [
        data
        for data in domain_data.values()
        if isinstance(data, dict) and "config" in data
    ]
    if remaining_entries:
        return unload_ok

    _async_unregister_services(hass)

    if domain_data.get("panel_registered"):
        async_remove_panel(hass, "kitchen-cooking")
        domain_data["panel_registered"] = False
    resource_url = domain_data.pop("panel_resource_url", None)
    if resource_url:
        remove_extra_js_url(hass, resource_url)

    panel_data = domain_data.pop("panel_data_service", None)
    if panel_data is not None:
        await panel_data.async_unload()
    domain_data.pop("appliance_manager", None)
    # api_registered / static_path_registered deliberately stay set:
    # HTTP views and static paths cannot be unregistered, and the
    # once-only guards keep a later setup from stacking duplicates.
    return unload_ok


def _get_cooking_session_entities(hass: HomeAssistant, entity_ids: list[str]) -> list:
    """Get CookingSessionSensor entities from entity IDs.
    
    Searches through stored entity references to find matching entities.
    Returns a list of CookingSessionSensor instances.
    """
    # Import here to avoid circular imports at module load time
    from .sensor import CookingSessionSensor
    
    entities = []
    for entity_id in entity_ids:
        # Verify entity exists in state machine
        state = hass.states.get(entity_id)
        if state is None:
            _LOGGER.warning("Entity %s not found in state machine", entity_id)
            continue
            
        # Search through all config entries for this domain
        for entry_id, data in hass.data.get(DOMAIN, {}).items():
            if not isinstance(data, dict) or "entities" not in data:
                continue
            for entity in data["entities"]:
                if (
                    isinstance(entity, CookingSessionSensor)
                    and hasattr(entity, "entity_id")
                    and entity.entity_id == entity_id
                ):
                    entities.append(entity)
                    break
    
    return entities



async def _async_register_services(hass: HomeAssistant) -> None:
    """Register integration services."""

    async def handle_start_cook(call: ServiceCall) -> None:
        """Handle start cook service call."""
        _LOGGER.info("Kitchen Cooking Engine: Start cook service called")
        
        # Get entity IDs from service call
        entity_ids = call.data.get(ATTR_ENTITY_ID)
        if entity_ids is None:
            raise ServiceValidationError("start_cook needs an entity_id.")
        
        # Ensure entity_ids is a list
        if isinstance(entity_ids, str):
            entity_ids = [entity_ids]
        
        cut_id = call.data.get("cut_id")
        doneness = call.data.get("doneness")
        cooking_method = call.data.get("cooking_method")
        data_source = call.data.get("data_source", DATA_SOURCE_INTERNATIONAL)
        custom_target_temp_c = call.data.get("custom_target_temp_c")

        exp_data = await hass.async_add_executor_job(
            _get_exp_cut_data, cut_id, cooking_method
        )
        if not exp_data:
            raise ServiceValidationError(
                f"Unknown cut_id '{cut_id}': it does not match a slug in the recipe library."
            )
        if cooking_method not in exp_data["methods"]:
            raise ServiceValidationError(
                f"Cooking method '{cooking_method}' is not available for '{cut_id}'. "
                f"Use one of: {', '.join(exp_data['methods'])}."
            )
        doneness_info = exp_data["doneness_temps"].get(doneness)
        if not doneness_info:
            raise ServiceValidationError(
                f"Doneness '{doneness}' is not defined for '{cut_id}'. "
                f"Use one of: {', '.join(exp_data['doneness_temps'])}."
            )

        target_temp_c = custom_target_temp_c if custom_target_temp_c else doneness_info["target_c"]
        target_temp_f = int(target_temp_c * 9 / 5 + 32) if custom_target_temp_c else doneness_info["target_f"]

        _LOGGER.info(
            "Starting cook: %s (%s) at %d°C (%d°F) using %s",
            exp_data["name_long"], doneness, target_temp_c, target_temp_f, cooking_method,
        )

        entities = _get_cooking_session_entities(hass, entity_ids)
        if not entities:
            raise ServiceValidationError(
                f"No cooking session sensor found for {entity_ids}."
            )

        for entity in entities:
            entity.start_cook(
                protein=exp_data["category"] or "unknown",
                cut=exp_data["name"],
                doneness=doneness,
                cooking_method=cooking_method,
                target_temp_c=target_temp_c,
                target_temp_f=target_temp_f,
                min_temp_c=doneness_info.get("min_c") or target_temp_c - 3,
                min_temp_f=doneness_info.get("min_f") or target_temp_f - 5,
                max_temp_c=doneness_info.get("max_c") or target_temp_c + 3,
                max_temp_f=doneness_info.get("max_f") or target_temp_f + 5,
                rest_time_min=exp_data["rest_time_min"],
                rest_time_max=exp_data["rest_time_max"],
                usda_safe=doneness_info.get("usda_safe", False),
                carryover_temp_c=exp_data["carryover_temp_c"],
                cut_display=exp_data["name_long"],
                cut_id=cut_id,
                custom_target_temp_c=custom_target_temp_c,
                data_source=data_source,
            )

    async def handle_stop_cook(call: ServiceCall) -> None:
        """Handle stop cook service call."""
        _LOGGER.info("Kitchen Cooking Engine: Stop cook service called")
        
        entity_ids = call.data.get(ATTR_ENTITY_ID)
        if entity_ids is None:
            raise ServiceValidationError("stop_cook needs an entity_id.")
        
        if isinstance(entity_ids, str):
            entity_ids = [entity_ids]
        
        entities = _get_cooking_session_entities(hass, entity_ids)
        for entity in entities:
            entity.stop_cook()

    async def handle_start_rest(call: ServiceCall) -> None:
        """Handle start rest service call."""
        _LOGGER.info("Kitchen Cooking Engine: Start rest service called")
        
        entity_ids = call.data.get(ATTR_ENTITY_ID)
        if entity_ids is None:
            raise ServiceValidationError("start_rest needs an entity_id.")
        
        if isinstance(entity_ids, str):
            entity_ids = [entity_ids]
        
        entities = _get_cooking_session_entities(hass, entity_ids)
        for entity in entities:
            entity.start_rest()

    async def handle_complete(call: ServiceCall) -> None:
        """Handle complete session service call."""
        _LOGGER.info("Kitchen Cooking Engine: Complete session service called")
        
        entity_ids = call.data.get(ATTR_ENTITY_ID)
        if entity_ids is None:
            raise ServiceValidationError("complete_session needs an entity_id.")
        
        if isinstance(entity_ids, str):
            entity_ids = [entity_ids]
        
        entities = _get_cooking_session_entities(hass, entity_ids)
        for entity in entities:
            entity.complete_session()

    async def handle_set_notes(call: ServiceCall) -> None:
        """Handle set notes service call."""
        _LOGGER.info("Kitchen Cooking Engine: Set notes service called")
        
        entity_ids = call.data.get(ATTR_ENTITY_ID)
        notes = call.data.get("notes", "")
        
        if entity_ids is None:
            raise ServiceValidationError("set_notes needs an entity_id.")
        
        if isinstance(entity_ids, str):
            entity_ids = [entity_ids]
        
        entities = _get_cooking_session_entities(hass, entity_ids)
        for entity in entities:
            entity.set_notes(notes)

    async def handle_set_target(call: ServiceCall) -> None:
        """Handle set_target service call — adjust target temp during an active cook."""
        _LOGGER.info("Kitchen Cooking Engine: Set target temperature service called")

        entity_ids = call.data.get(ATTR_ENTITY_ID)
        target_temp = call.data.get("target_temp")

        if entity_ids is None:
            raise ServiceValidationError("set_target needs an entity_id.")

        if isinstance(entity_ids, str):
            entity_ids = [entity_ids]

        entities = _get_cooking_session_entities(hass, entity_ids)
        for entity in entities:
            entity.set_target(target_temp)

    async def handle_appliance_power_off(call: ServiceCall) -> None:
        """Handle appliance power off service call."""
        _LOGGER.info("Kitchen Cooking Engine: Appliance power off service called")

        entity_ids = call.data.get(ATTR_ENTITY_ID)
        if entity_ids is None:
            raise ServiceValidationError("appliance_power_off needs an entity_id.")

        if isinstance(entity_ids, str):
            entity_ids = [entity_ids]

        entities = _get_cooking_session_entities(hass, entity_ids)
        for entity in entities:
            await entity.appliance_power_off()

    async def handle_appliance_start(call: ServiceCall) -> None:
        """Handle appliance start service call."""
        _LOGGER.info("Kitchen Cooking Engine: Appliance start service called")

        entity_ids = call.data.get(ATTR_ENTITY_ID)
        if entity_ids is None:
            raise ServiceValidationError("appliance_start needs an entity_id.")

        if isinstance(entity_ids, str):
            entity_ids = [entity_ids]

        entities = _get_cooking_session_entities(hass, entity_ids)
        for entity in entities:
            await entity.appliance_start()

    async def handle_start_multi_appliance_cook(call: ServiceCall) -> None:
        """Handle start multi-appliance cook service call.
        
        Phase 4: Coordinates cooking across multiple appliances simultaneously.
        """
        _LOGGER.info("Kitchen Cooking Engine: Start multi-appliance cook service called")
        
        from .coordinator import get_coordinator
        from .recipes.matcher import RecipeMatcher
        from .appliances.registry import get_registry
        
        coordinator = get_coordinator(hass)
        registry = get_registry(hass)
        
        recipe_id = call.data.get("recipe_id")
        appliances_map = call.data.get("appliances", {})
        target_temp_c = call.data.get("target_temp_c")
        cook_time_minutes = call.data.get("cook_time_minutes")
        
        # Look up the Ninja Combi recipe if recipe_id is provided
        recipe = None
        if recipe_id:
            try:
                from .ninja_combi_data import get_ninja_combi_recipe_by_id
                ninja_recipe = get_ninja_combi_recipe_by_id(int(recipe_id))
                if ninja_recipe:
                    recipe = {
                        "id": ninja_recipe.id,
                        "name": ninja_recipe.name,
                        "required_features": ["probe"] if ninja_recipe.use_probe else [],
                    }
                    # Use recipe's target temp if not overridden
                    if not target_temp_c and ninja_recipe.target_temp_c:
                        target_temp_c = ninja_recipe.target_temp_c
            except Exception as e:
                _LOGGER.warning("Could not load Ninja Combi recipe %s: %s", recipe_id, e)
        
        # Fallback to simple recipe dict if lookup failed
        if not recipe:
            recipe = {
                "id": recipe_id,
                "name": f"Recipe {recipe_id}",
                "required_features": list(appliances_map.keys()) if appliances_map else [],
            }
        
        # Build appliance assignments from the service call
        from .coordinator import ApplianceAssignment
        assignments = []
        
        for role, entity_id in appliances_map.items():
            # Try to find the appliance by entity
            # This is a simplified lookup - in production, would have proper entity->appliance mapping
            appliances = registry.get_all_appliances()
            for appliance in appliances:
                # For now, create assignment based on role
                # Handle both dict-like and object-like appliances
                if hasattr(appliance, 'appliance_id'):
                    appliance_id = appliance.appliance_id
                    appliance_name = appliance.name
                else:
                    appliance_id = appliance.get("id", "unknown")
                    appliance_name = appliance.get("name", "Unknown")
                
                assignments.append(ApplianceAssignment(
                    feature_role=role,
                    appliance_id=appliance_id,
                    appliance_name=appliance_name,
                    entity_id=entity_id
                ))
                break  # Use first appliance for now
        
        # Start the multi-appliance cook session
        try:
            options = {}
            if target_temp_c:
                options["target_temp_c"] = target_temp_c
            if cook_time_minutes:
                options["cook_time_minutes"] = cook_time_minutes
            
            session = await coordinator.start_multi_appliance_cook(
                recipe=recipe,
                appliance_assignments=assignments if assignments else None,
                options=options
            )
            
            _LOGGER.info(
                "Started multi-appliance cook session %s for recipe %s",
                session.session_id,
                session.recipe_name
            )
            
            # Update sensor entities with multi-appliance session info
            for assignment in session.appliance_assignments:
                if assignment.entity_id:
                    entities = _get_cooking_session_entities(hass, [assignment.entity_id])
                    for entity in entities:
                        entity._multi_cook_session_id = session.session_id
                        entity._active_appliances = [a.appliance_id for a in session.appliance_assignments]
                        entity._primary_appliance = session.primary_appliance_id
                        entity._secondary_appliances = session.secondary_appliance_ids
                        entity.async_write_ha_state()
                        
        except Exception as err:
            _LOGGER.error("Failed to start multi-appliance cook: %s", err)
            raise

    async def handle_start_simple_probe_cook(call: ServiceCall) -> None:
        """Handle start simple probe cook service call.
        
        This creates a lightweight cooking session with just a target temperature.
        Perfect for sub-processes in recipe guides or appliance-specific monitoring.
        """
        _LOGGER.info("Kitchen Cooking Engine: Start simple probe cook service called")
        
        # Get entity IDs from service call
        entity_ids = call.data.get(ATTR_ENTITY_ID)
        if entity_ids is None:
            raise ServiceValidationError("start_simple_probe_cook needs an entity_id.")
        
        # Ensure entity_ids is a list
        if isinstance(entity_ids, str):
            entity_ids = [entity_ids]
        
        target_temp_c = call.data.get("target_temp_c")
        session_name = call.data.get("session_name", "Simple Probe Cook")
        
        # Calculate target temperature in Fahrenheit
        target_temp_f = int(target_temp_c * 9 / 5 + 32)
        
        _LOGGER.info(
            "Starting simple probe cook: %s at %d°C (%d°F)",
            session_name,
            target_temp_c,
            target_temp_f,
        )
        
        # Find and update the target entities
        entities = _get_cooking_session_entities(hass, entity_ids)
        if not entities:
            raise ServiceValidationError(
                f"No cooking session sensor found for {entity_ids}. "
                "Make sure it exists and the integration is set up."
            )
            
        for entity in entities:
            # Start a simple cook with minimal info
            entity.start_cook(
                protein="Probe Cook",
                cut=session_name,
                doneness="target",
                cooking_method="probe_only",
                target_temp_c=target_temp_c,
                target_temp_f=target_temp_f,
                min_temp_c=target_temp_c - 2,  # Small tolerance
                min_temp_f=target_temp_f - 4,
                max_temp_c=target_temp_c + 2,
                max_temp_f=target_temp_f + 4,
                rest_time_min=0,
                rest_time_max=0,
                usda_safe=False,
                carryover_temp_c=0,
                cut_display=session_name,
                cut_id=0,  # No cut ID for simple sessions
            )

    # Only register if not already registered
    if not hass.services.has_service(DOMAIN, SERVICE_START_COOK):
        hass.services.async_register(
            DOMAIN,
            SERVICE_START_COOK,
            handle_start_cook,
            schema=SERVICE_START_COOK_SCHEMA,
        )
    if not hass.services.has_service(DOMAIN, SERVICE_STOP_COOK):
        hass.services.async_register(
            DOMAIN,
            SERVICE_STOP_COOK,
            handle_stop_cook,
            schema=SERVICE_ENTITY_SCHEMA,
        )
    if not hass.services.has_service(DOMAIN, SERVICE_START_REST):
        hass.services.async_register(
            DOMAIN,
            SERVICE_START_REST,
            handle_start_rest,
            schema=SERVICE_ENTITY_SCHEMA,
        )
    if not hass.services.has_service(DOMAIN, SERVICE_COMPLETE):
        hass.services.async_register(
            DOMAIN,
            SERVICE_COMPLETE,
            handle_complete,
            schema=SERVICE_ENTITY_SCHEMA,
        )
    if not hass.services.has_service(DOMAIN, SERVICE_SET_NOTES):
        hass.services.async_register(
            DOMAIN,
            SERVICE_SET_NOTES,
            handle_set_notes,
            schema=SERVICE_SET_NOTES_SCHEMA,
        )
    if not hass.services.has_service(DOMAIN, SERVICE_SET_TARGET):
        hass.services.async_register(
            DOMAIN,
            SERVICE_SET_TARGET,
            handle_set_target,
            schema=SERVICE_SET_TARGET_SCHEMA,
        )
    if not hass.services.has_service(DOMAIN, SERVICE_APPLIANCE_POWER_OFF):
        hass.services.async_register(
            DOMAIN,
            SERVICE_APPLIANCE_POWER_OFF,
            handle_appliance_power_off,
            schema=SERVICE_ENTITY_SCHEMA,
        )
    if not hass.services.has_service(DOMAIN, SERVICE_APPLIANCE_START):
        hass.services.async_register(
            DOMAIN,
            SERVICE_APPLIANCE_START,
            handle_appliance_start,
            schema=SERVICE_ENTITY_SCHEMA,
        )
    # Phase 4: Register multi-appliance cook service
    if not hass.services.has_service(DOMAIN, SERVICE_START_MULTI_APPLIANCE_COOK):
        hass.services.async_register(
            DOMAIN,
            SERVICE_START_MULTI_APPLIANCE_COOK,
            handle_start_multi_appliance_cook,
            schema=SERVICE_START_MULTI_APPLIANCE_COOK_SCHEMA,
        )
    # Register simple probe cook service
    if not hass.services.has_service(DOMAIN, SERVICE_START_SIMPLE_PROBE_COOK):
        hass.services.async_register(
            DOMAIN,
            SERVICE_START_SIMPLE_PROBE_COOK,
            handle_start_simple_probe_cook,
            schema=SERVICE_START_SIMPLE_PROBE_COOK_SCHEMA,
        )
