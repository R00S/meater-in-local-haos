"""
AI Recipe Builder Static Data

NOTE FOR AGENTS / MAINTAINERS: this is the current source for AI ingredients and
cooking styles only. Cut, method and recipe data are NOT here: they live in
www/recipes/**/*.md. Do NOT add cut or temperature data to this file.

This file contains the static data for the AI Recipe Builder that can be
imported during frontend generation without requiring Home Assistant.
"""

# Cooking styles for AI recipe generation
COOKING_STYLES = [
    {"id": "quick_and_easy",  "name": "Quick And Easy",   "name_sv": "Snabbt och enkelt", "name_da": "Hurtigt og nemt"},
    {"id": "comfort_food",    "name": "Comfort Food",     "name_sv": "Husmanskost",       "name_da": "Hyggemad"},
    {"id": "family_friendly", "name": "Family Friendly",  "name_sv": "Familjevänligt",    "name_da": "Familievenligt"},
    {"id": "healthy",         "name": "Healthy",          "name_sv": "Hälsosamt",         "name_da": "Sundt"},
    {"id": "gourmet",         "name": "Gourmet",          "name_sv": "Gourmet",           "name_da": "Gourmet"},
    {"id": "meal_prep",       "name": "Meal Prep",        "name_sv": "Förberedd mat",     "name_da": "Forberedte måltider"},
    {"id": "one_pot",         "name": "One Pot",          "name_sv": "Engrytarätt",       "name_da": "Alt i én gryde"},
    {"id": "slow_cook",       "name": "Slow Cook",        "name_sv": "Långkok",           "name_da": "Langtidstilberedning"},
    {"id": "barbeque",        "name": "Barbeque",         "name_sv": "Grillat",           "name_da": "Grillmad"},
    {"id": "baking",          "name": "Baking",           "name_sv": "Bakning",           "name_da": "Bagning"},
    {"id": "low_carb",        "name": "Low Carb",         "name_sv": "Lågkolhydrat",      "name_da": "Kulhydratfattigt"},
    {"id": "high_protein",    "name": "High Protein",     "name_sv": "Proteinrikt",       "name_da": "Proteinrigt"},
    {"id": "vegetarian",      "name": "Vegetarian",       "name_sv": "Vegetariskt",       "name_da": "Vegetarisk"},
    {"id": "vegan",           "name": "Vegan",            "name_sv": "Veganskt",          "name_da": "Vegansk"},
]

# Common ingredients grouped by category (default when no cuisine selected).
#
# Each item carries a ``common`` flag:
#   common=True  → shown in the default (compact) view
#   common=False → revealed only when the user taps "More" in that category
#
# The base view per category shows all common=True items.  The extended view
# shows everything.  Keep the common=True subset at roughly 8–12 per category
# so the picker stays compact by default.
COMMON_INGREDIENTS = {
    "proteins": [
        # Base set — shown by default
        {"id": "chicken_breast",  "name": "Chicken Breast",        "featured": True, "name_sv": "Kycklingbröst"},
        {"id": "chicken_thigh",   "name": "Chicken Thighs",        "featured": True, "name_sv": "Kycklinglår"},
        {"id": "ground_beef",     "name": "Ground Beef",           "featured": True, "name_sv": "Nötfärs"},
        {"id": "steak",           "name": "Steak (Beef)",          "featured": True, "name_sv": "Biff"},
        {"id": "pork_chop",       "name": "Pork Chops",            "featured": True, "name_sv": "Fläskkotlett"},
        {"id": "salmon",          "name": "Salmon",                "featured": True, "name_sv": "Lax"},
        {"id": "shrimp",          "name": "Shrimp",                "featured": True, "name_sv": "Räkor"},
        {"id": "tofu",            "name": "Tofu",                  "featured": True, "name_sv": "Tofu"},
        {"id": "eggs",            "name": "Eggs",                  "featured": True, "name_sv": "Ägg"},
        # Extended set — visible after "More"
        {"id": "cod",             "name": "Cod",                   "featured": False, "name_sv": "Torsk"},
        {"id": "tuna",            "name": "Tuna",                  "featured": False, "name_sv": "Tonfisk"},
        {"id": "lamb",            "name": "Lamb",                  "featured": False, "name_sv": "Lammkött"},
        {"id": "duck",            "name": "Duck",                  "featured": False, "name_sv": "Anka"},
        {"id": "turkey",          "name": "Turkey",                "featured": False, "name_sv": "Kalkon"},
        {"id": "pork_belly",      "name": "Pork Belly",            "featured": False, "name_sv": "Sidfläsk"},
        {"id": "bacon",           "name": "Bacon",                 "featured": False, "name_sv": "Bacon"},
        {"id": "sausage",         "name": "Sausage",               "featured": False, "name_sv": "Korv"},
        {"id": "mussels",         "name": "Mussels",               "featured": False, "name_sv": "Musslor"},
        {"id": "crab",            "name": "Crab",                  "featured": False, "name_sv": "Krabba"},
        {"id": "herring",         "name": "Herring",               "featured": False, "name_sv": "Sill"},
        {"id": "paneer",          "name": "Paneer",                "featured": False, "name_sv": "Paneer"},
        {"id": "tempeh",          "name": "Tempeh",                "featured": False, "name_sv": "Tempeh"},
        {"id": "anchovies",       "name": "Anchovies",             "featured": False, "name_sv": "Indisk ansjovis"},
    ],
    "vegetables": [
        # Base set — shown by default
        {"id": "broccoli",        "name": "Broccoli",              "featured": True, "name_sv": "Broccoli"},
        {"id": "carrots",         "name": "Carrots",               "featured": True, "name_sv": "Morötter"},
        {"id": "bell_peppers",    "name": "Bell Peppers",          "featured": True, "name_sv": "Paprika"},
        {"id": "onions",          "name": "Onions",                "featured": True, "name_sv": "Lök"},
        {"id": "garlic",          "name": "Garlic",                "featured": True, "name_sv": "Vitlök"},
        {"id": "tomatoes",        "name": "Tomatoes",              "featured": True, "name_sv": "Tomater"},
        {"id": "spinach",         "name": "Spinach",               "featured": True, "name_sv": "Spenat"},
        {"id": "potatoes",        "name": "Potatoes",              "featured": True, "name_sv": "Potatis"},
        {"id": "sweet_potatoes",  "name": "Sweet Potatoes",        "featured": True, "name_sv": "Sötpotatis"},
        {"id": "zucchini",        "name": "Zucchini",              "featured": True, "name_sv": "Zucchini"},
        {"id": "cauliflower",     "name": "Cauliflower",           "featured": True, "name_sv": "Blomkål"},
        {"id": "green_beans",     "name": "Green Beans",           "featured": True, "name_sv": "Gröna bönor"},
        # Extended set — visible after "More"
        {"id": "mushrooms",       "name": "Mushrooms",             "featured": False, "name_sv": "Svamp"},
        {"id": "eggplant",        "name": "Eggplant / Aubergine",  "featured": False, "name_sv": "Aubergine"},
        {"id": "celery",          "name": "Celery",                "featured": False, "name_sv": "Selleri (sedano)"},
        {"id": "leeks",           "name": "Leeks",                 "featured": False, "name_sv": "Purjolök"},
        {"id": "cabbage",         "name": "Cabbage",               "featured": False, "name_sv": "Kål"},
        {"id": "peas",            "name": "Peas",                  "featured": False, "name_sv": "Ärtor"},
        {"id": "corn",            "name": "Corn",                  "featured": False, "name_sv": "Majs (jagung)"},
        {"id": "cucumber",        "name": "Cucumber",              "featured": False, "name_sv": "Gurka"},
        {"id": "avocado",         "name": "Avocado",               "featured": False, "name_sv": "Avokado (avocado)"},
        {"id": "beets",           "name": "Beets",                 "featured": False, "name_sv": "Rödbetor"},
        {"id": "artichokes",      "name": "Artichokes",            "featured": False, "name_sv": "Kronärtskocka"},
        {"id": "pumpkin",         "name": "Pumpkin / Squash",      "featured": False, "name_sv": "Pumpa"},
        {"id": "fennel",          "name": "Fennel",                "featured": False, "name_sv": "Fänkål (finocchio)"},
        {"id": "okra",            "name": "Okra",                  "featured": False, "name_sv": "Okra"},
        {"id": "parsnips",        "name": "Parsnips",              "featured": False, "name_sv": "Palsternacka"},
        {"id": "turnips",         "name": "Turnips",               "featured": False, "name_sv": "Rovor"},
    ],
    "grains": [
        # Base set — shown by default
        {"id": "rice",            "name": "Rice",                  "featured": True, "name_sv": "Ris"},
        {"id": "pasta",           "name": "Pasta",                 "featured": True, "name_sv": "Pasta"},
        {"id": "quinoa",          "name": "Quinoa",                "featured": True, "name_sv": "Quinoa"},
        {"id": "bread",           "name": "Bread",                 "featured": True, "name_sv": "Bröd"},
        {"id": "tortillas",       "name": "Tortillas",             "featured": True, "name_sv": "Tortillas"},
        # Extended set — visible after "More"
        {"id": "lentils",         "name": "Lentils",               "featured": False, "name_sv": "Linser"},
        {"id": "chickpeas",       "name": "Chickpeas",             "featured": False, "name_sv": "Kikärtor"},
        {"id": "black_beans",     "name": "Black Beans",           "featured": False, "name_sv": "Svarta bönor"},
        {"id": "kidney_beans",    "name": "Kidney Beans",          "featured": False, "name_sv": "Röda kidneybönor"},
        {"id": "oats",            "name": "Oats",                  "featured": False, "name_sv": "Havre"},
        {"id": "barley",          "name": "Barley",                "featured": False, "name_sv": "Korn"},
        {"id": "couscous",        "name": "Couscous",              "featured": False, "name_sv": "Couscous"},
        {"id": "polenta",         "name": "Polenta / Cornmeal",    "featured": False, "name_sv": "Polenta"},
        {"id": "noodles",         "name": "Noodles",               "featured": False, "name_sv": "Nudlar"},
        {"id": "pita",            "name": "Pita Bread",            "featured": False, "name_sv": "Pitabröd"},
        {"id": "flour",           "name": "Flour",                 "featured": False, "name_sv": "Mjöl"},
    ],
    "dairy": [
        # This category maps to the "Dairy, Oils & Sauces" label (see CATEGORY_LABELS["d"]).
        # It intentionally includes non-dairy pantry staples (oils, sauces, condiments) because
        # the UI renders it under the broader "🫙 Dairy, Oils & Sauces" heading.
        # Base set — shown by default
        {"id": "cheese",          "name": "Cheese",                "featured": True, "name_sv": "Ost"},
        {"id": "milk",            "name": "Milk",                  "featured": True, "name_sv": "Mjölk"},
        {"id": "butter",          "name": "Butter",                "featured": True, "name_sv": "Smör"},
        {"id": "cream",           "name": "Cream",                 "featured": True, "name_sv": "Grädde"},
        {"id": "yogurt",          "name": "Yogurt",                "featured": True, "name_sv": "Yoghurt"},
        # Extended set — visible after "More"
        {"id": "sour_cream",      "name": "Sour Cream",            "featured": False, "name_sv": "Gräddfil"},
        {"id": "cream_cheese",    "name": "Cream Cheese",          "featured": False, "name_sv": "Färskost"},
        {"id": "parmesan",        "name": "Parmesan",              "featured": False, "name_sv": "Parmesanost"},
        {"id": "feta",            "name": "Feta",                  "featured": False, "name_sv": "Fetaost"},
        {"id": "mozzarella",      "name": "Mozzarella",            "featured": False, "name_sv": "Mozzarella"},
        {"id": "cheddar",         "name": "Cheddar",               "featured": False, "name_sv": "Cheddarost"},
        {"id": "coconut_milk",    "name": "Coconut Milk",          "featured": False, "name_sv": "Kokosmjölk"},
        {"id": "olive_oil",       "name": "Olive Oil",             "featured": False, "name_sv": "Olivolja"},
        {"id": "soy_sauce",       "name": "Soy Sauce",             "featured": False, "name_sv": "Sojasås"},
        {"id": "tomato_paste",    "name": "Tomato Paste",          "featured": False, "name_sv": "Tomatpuré"},
        {"id": "mustard",         "name": "Mustard",               "featured": False, "name_sv": "Senap"},
        {"id": "honey",           "name": "Honey",                 "featured": False, "name_sv": "Honung"},
    ],
    "spices": [
        # Base set — shown by default
        {"id": "cumin",           "name": "Cumin",                 "featured": True, "name_sv": "Spiskummin"},
        {"id": "paprika",         "name": "Paprika",               "featured": True, "name_sv": "Paprika"},
        {"id": "cinnamon",        "name": "Cinnamon",              "featured": True, "name_sv": "Kanel"},
        {"id": "turmeric",        "name": "Turmeric",              "featured": True, "name_sv": "Gurkmeja"},
        {"id": "coriander",       "name": "Coriander",             "featured": True, "name_sv": "Koriander (malen)"},
        {"id": "chili_powder",    "name": "Chili Powder",          "featured": True, "name_sv": "Torkad chili / chilipulver"},
        {"id": "garam_masala",    "name": "Garam Masala",          "featured": True, "name_sv": "Garam masala"},
        {"id": "oregano",         "name": "Oregano",               "featured": True, "name_sv": "Oregano (origano)"},
        # Extended set — visible after "More"
        {"id": "thyme",           "name": "Thyme",                 "featured": False, "name_sv": "Timjan"},
        {"id": "rosemary",        "name": "Rosemary",              "featured": False, "name_sv": "Rosmarin"},
        {"id": "basil",           "name": "Basil",                 "featured": False, "name_sv": "Basilika (basilico)"},
        {"id": "mint",            "name": "Mint",                  "featured": False, "name_sv": "Mynta"},
        {"id": "dill",            "name": "Dill",                  "featured": False, "name_sv": "Dill"},
        {"id": "parsley",         "name": "Parsley",               "featured": False, "name_sv": "Persilja"},
        {"id": "cilantro",        "name": "Cilantro",              "featured": False, "name_sv": "Koriander"},
        {"id": "star_anise",      "name": "Star Anise",            "featured": False, "name_sv": "Stjärnanis"},
        {"id": "cardamom",        "name": "Cardamom",              "featured": False, "name_sv": "Kardemumma"},
        {"id": "saffron",         "name": "Saffron",               "featured": False, "name_sv": "Saffran"},
        {"id": "five_spice",      "name": "Five Spice",            "featured": False, "name_sv": "Fem-kryddpulver"},
        {"id": "ras_el_hanout",   "name": "Ras el Hanout",         "featured": False, "name_sv": "Ras el hanout"},
        {"id": "sumac",           "name": "Sumac",                 "featured": False, "name_sv": "Sumak"},
        {"id": "berbere",         "name": "Berbere",               "featured": False, "name_sv": "Berbere-krydda"},
        {"id": "sesame_seeds",    "name": "Sesame Seeds",          "featured": False, "name_sv": "Sesamfrön"},
        {"id": "peanuts",         "name": "Peanuts",               "featured": False, "name_sv": "Jordnötter"},
        {"id": "almonds",         "name": "Almonds",               "featured": False, "name_sv": "Mandlar"},
        {"id": "walnuts",         "name": "Walnuts",               "featured": False, "name_sv": "Valnötter"},
        {"id": "pine_nuts",       "name": "Pine Nuts",             "featured": False, "name_sv": "Pinjenötter (pinoli)"},
    ],
}

# ---------------------------------------------------------------------------
# Assumed staples — these are assumed to be available in every kitchen.
# They are NOT shown in the ingredient picker but are mentioned in the AI
# prompt so the AI knows it can use them.
# ---------------------------------------------------------------------------
ASSUMED_STAPLES = [
    "Cooking oil", "Butter", "Salt", "Black pepper", "Sugar", "Vinegar",
]

# Swedish versions of assumed staples (shown in UI when language=sv)
ASSUMED_STAPLES_SV = [
    "Matolja", "Smör", "Salt", "Svartpeppar", "Socker", "Vinäger",
]

# Category display labels (used by frontend for section headers)
CATEGORY_LABELS = {
    "p": "🥩 Proteins",
    "v": "🥬 Produce",
    "g": "🌾 Grains & Starches",
    "d": "🫙 Dairy, Oils & Sauces",
    "s": "🌶️ Spices, Nuts & Seasonings",
}

# Swedish category display labels
CATEGORY_LABELS_SV = {
    "p": "🥩 Proteiner",
    "v": "🥬 Grönsaker & Frukt",
    "g": "🌾 Spannmål & Stärkelse",
    "d": "🫙 Mejeriprodukter, Oljor & Såser",
    "s": "🌶️ Kryddor, Nötter & Smaksättare",
}

# Danish category display labels
CATEGORY_LABELS_DA = {
    "p": "🥩 Proteiner",
    "v": "🥬 Grøntsager og frugt",
    "g": "🌾 Kornprodukter og stivelse",
    "d": "🫙 Mejeriprodukter, olier og saucer",
    "s": "🌶️ Krydderier, nødder og smagsgivere",
}

# Category display order
CATEGORY_ORDER = ["p", "v", "g", "d", "s"]

# ---------------------------------------------------------------------------
# Cuisine-specific ingredients
#
# Keys can be either a region ID or an individual cuisine ID.
# Lookup order: individual cuisine ID -> parent region ID -> COMMON_INGREDIENTS
#
# Staples (oil, butter, salt, pepper, sugar, vinegar) are assumed available
# and NOT listed — freeing slots for more distinctive ingredients & proteins.
# ---------------------------------------------------------------------------

def _ing(id_str, name):
    """Common ingredient — shown by default in this cuisine's ingredient panel."""
    return {"id": id_str, "name": name, "featured": True}

def _inge(id_str, name):
    """Extended ingredient — hidden behind 'More' in this cuisine's ingredient panel.
    The same ingredient can be _ing() in one cuisine and _inge() in another."""
    return {"id": id_str, "name": name, "featured": False}

# ---------------------------------------------------------------------------
# Protein subcategory mapping — maps ingredient ID → dropdown subcategory.
#
# Used by the frontend to:
#   1. Highlight protein dropdown buttons (Beef/Pork/Poultry/Fish/Lamb/Game)
#      when any ingredient in that subcategory is common for the selected cuisine.
#   2. Highlight individual cuts inside a dropdown that match common cuisine proteins.
#
# GENERIC_PROTEIN_IDS: bare category names that duplicate the dropdown button
# labels — these are filtered from the badge list (the button IS the badge).
# All other specific IDs (salmon, chicken_thigh, pork_belly …) remain as badges
# AND additionally highlight the relevant button.
# ---------------------------------------------------------------------------
PROTEIN_TO_SUBCAT = {
    # Beef
    "beef": "beef", "ground_beef": "beef", "steak": "beef", "veal": "beef",
    "brisket": "beef", "chuck_roast": "beef", "short_ribs": "beef",
    "beef_tongue": "beef", "beef_liver": "beef",
    # Pork
    "pork": "pork", "pork_chop": "pork", "pork_belly": "pork",
    "bacon": "pork", "sausage": "pork", "ham_hocks": "pork",
    "lardons": "pork", "chorizo": "pork", "prosciutto": "pork",
    "andouille": "pork", "pancetta": "pork", "jamon": "pork",
    "meatball_mix": "pork", "chourico": "pork", "boerewors": "pork",
    # Poultry
    "chicken": "poultry", "chicken_breast": "poultry", "chicken_thigh": "poultry",
    "turkey": "poultry", "duck": "poultry", "goose": "poultry",
    # Fish & seafood
    "fish": "fish", "salmon": "fish", "cod": "fish", "tuna": "fish",
    "herring": "fish", "trout": "fish", "mackerel": "fish", "sardines": "fish",
    "catfish": "fish", "anchovies": "fish", "mussels": "fish",
    "crab": "fish", "shrimp": "fish", "lobster": "fish", "prawns": "fish",
    "clams": "fish", "octopus": "fish", "canned_tuna": "fish",
    "dried_shrimp": "fish", "saltfish": "fish", "stockfish": "fish",
    "crawfish": "fish", "crayfish": "fish",
    # Lamb / Goat
    "lamb": "lamb", "lamb_shank": "lamb", "goat": "lamb",
    # Game
    "venison": "game", "rabbit": "game", "kangaroo": "game", "reindeer": "game",
}

# Ingredient IDs that duplicate dropdown button labels — filtered from badge list.
GENERIC_PROTEIN_IDS = {
    "beef", "chicken", "pork", "fish", "lamb",
    "turkey", "duck", "goat", "veal", "venison", "rabbit",
}

# Cuisine-specific ingredient data has moved to www/cuisines/*.md (KCE:CUISINE files).
# This dict is kept only for backward compatibility; the generator reads the markdown files.
CUISINE_INGREDIENTS = {}
