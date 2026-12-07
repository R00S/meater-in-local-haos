"""
AI-Powered Recipe Builder for Kitchen Cooking Engine.

Last Updated: 14 Jan 2026, 03:27 UTC
Last Change: Initial implementation of AI recipe generation

This module provides AI-powered recipe generation using OpenAI integration.
Instead of a static recipe database, it generates custom recipes on-the-fly
based on user's ingredients, cooking style, and available appliances.

Usage:
    builder = AIRecipeBuilder(hass)
    suggestions = await builder.generate_recipe_suggestions(
        ingredients=["chicken breast", "broccoli", "rice"],
        cooking_style="quick_and_easy",
        appliances=["ninja_combi", "meater_probe"]
    )
"""

from __future__ import annotations

import asyncio
import logging
import random
import re
import time
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, List, Optional, Set, Dict, Any

from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.components import conversation

from .ai_cut_catalogue import catalogue_cuts, surface_problems, technique_directive
from .ai_cut_context import allowed_method, cut_context_directive, cut_target_band, normalize_cut_context
from .ai_method_digest import method_digest_directive
from .ai_appliance_context import (
    appliance_display_name,
    compulsory_appliance_rule,
    equipment_block,
    machine_prose_problems,
    parallel_appliances_rule,
    phase_problems,
    primary_appliance_rule,
    repair_directive,
)
from .ai_ingredient_labels import (
    absent_labels,
    ingredient_label_directive,
    locked_labels,
    restore_labels,
)
from .ai_prompt_context import cuisine_focus_lines, ingredient_note_lines
from .ai_prompt_context import cuisine_focus_lines
from .temperature_units import celsius_to_fahrenheit
from .recipes.models import (
    UnifiedRecipe,
    CookingPhase,
    RecipeDifficulty,
    DietaryTag,
    CuisineType,
    MealType,
)
from .appliances.registry import get_registry
from .const import DOMAIN, SUPPORTED_LANGUAGES
from .measurements import MEASUREMENT_SYSTEMS

_LOGGER = logging.getLogger(__name__)


class CookingStyle(Enum):
    """Cooking style preferences for AI recipe generation."""
    
    QUICK_AND_EASY = "quick_and_easy"
    GOURMET = "gourmet"
    HEALTHY = "healthy"
    COMFORT_FOOD = "comfort_food"
    FAMILY_FRIENDLY = "family_friendly"
    MEAL_PREP = "meal_prep"
    ONE_POT = "one_pot"
    LOW_CARB = "low_carb"
    HIGH_PROTEIN = "high_protein"
    VEGETARIAN = "vegetarian"
    VEGAN = "vegan"
    SLOW_COOK = "slow_cook"
    BARBEQUE = "barbeque"
    BAKING = "baking"


class IngredientCategory(Enum):
    """Categories for ingredient selection."""
    
    PROTEINS = "proteins"
    VEGETABLES = "vegetables"
    GRAINS = "grains"
    DAIRY = "dairy"
    SPICES = "spices"
    OTHER = "other"


# Maximum ratio of *extra* ingredients the AI may add, relative to the number
# of user-selected ingredients, keyed by CookingStyle value.
# A ratio of 0.50 means: if the user selected 4 ingredients, the AI may add
# at most 2 more (= 4 × 0.50).  These are *ceilings*, not targets.
# The complexity slider (1–5) adjusts them further via _get_ingredient_ceiling().
_INGREDIENT_CEILING_BY_STYLE: Dict[str, float] = {
    "quick_and_easy":   0.50,   # keep it short — at most 50% extra
    "comfort_food":     0.50,   # familiar, simple ingredient lists
    "family_friendly":  0.75,   # a little more variety allowed
    "one_pot":          0.75,   # limited by the single-vessel constraint
    "healthy":          0.75,   # focused ingredient list
    "low_carb":         0.75,   # focused on protein/veg, not elaborate
    "high_protein":     0.75,   # protein-first, moderate supporting cast
    "vegetarian":       1.00,   # plant-based often needs broader pantry
    "vegan":            1.00,   # same rationale as vegetarian
    "slow_cook":        1.00,   # low-and-slow benefits from a full pantry
    "barbeque":         1.25,   # rubs, brines, sauces add ingredient depth
    "baking":           1.25,   # leavening, fats, dairy, flavourings add up
    "meal_prep":        1.50,   # batch cooking justifies more ingredients
    "gourmet":          2.00,   # complex dishes may need twice as many items
}
# Fallback when style is not recognised
_INGREDIENT_CEILING_DEFAULT: float = 1.00


@dataclass
class Ingredient:
    """An ingredient that can be selected for recipe generation."""
    
    id: str
    name: str
    category: IngredientCategory
    common: bool = True  # Common ingredients appear first in UI


@dataclass
class AIRecipeSuggestion:
    """A recipe suggestion from AI (summary only)."""
    
    id: str  # Temporary ID for this session
    name: str
    description: str
    cook_time_minutes: int
    difficulty: str
    main_ingredients: List[str]
    cuisine_type: Optional[str] = None
    required_appliances: List[str] = field(default_factory=list)
    recipe_origin: str = "original"  # "known" for classic recipes, "original" for AI-created


@dataclass
class AIRecipeDetail:
    """Detailed recipe from AI with full instructions."""
    
    suggestion: AIRecipeSuggestion
    ingredients: List[str]
    instructions: List[str]
    tips: List[str]
    phases: List[CookingPhase] = field(default_factory=list)
    step_ingredients: List[List[str]] = field(default_factory=list)
    use_probe: bool = False
    target_temp_c: Optional[int] = None
    target_temp_f: Optional[int] = None
    doneness: Optional[str] = None
    cooking_method: Optional[str] = None
    cut_slug: Optional[str] = None
    servings: int = 4
    prep_time_minutes: int = 0


class AIRecipeBuilder:
    """AI-powered recipe builder using OpenAI integration."""
    
    def __init__(self, hass: HomeAssistant):
        """Initialize the AI recipe builder.
        
        Args:
            hass: Home Assistant instance
        """
        self.hass = hass
        self._session_recipes: Dict[str, AIRecipeDetail] = {}
        self._recipe_counter = 0

    def _set_status(self, message: str) -> None:
        """Write the current generation step message to hass.data for frontend polling.

        The frontend polls ``GET /api/kitchen_cooking_engine/ai_recipes/status``
        every second and displays whatever message is stored here.  This is the
        ONLY source of status messages — the frontend never guesses.
        """
        if DOMAIN not in self.hass.data:
            self.hass.data[DOMAIN] = {}
        self.hass.data[DOMAIN]["ai_generation_status"] = message
    
    async def check_openai_available(self) -> bool:
        """Check if OpenAI conversation integration is available.
        
        Returns:
            True if OpenAI is configured and available
        """
        try:
            # Check if conversation component is loaded
            if "conversation" not in self.hass.data:
                _LOGGER.debug("Conversation component not in hass.data")
                return False
            
            # Check if there's a conversation agent configured
            # The conversation component manages agents including OpenAI
            try:
                agents = await self.hass.async_add_executor_job(
                    conversation.async_get_conversation_agent, self.hass, None
                )
                # If we get an agent, conversation is available
                if agents:
                    _LOGGER.debug("Conversation agent found, OpenAI should be available")
                    return True
            except AttributeError:
                # async_get_conversation_agent might not exist in older HA versions
                # Just check if conversation domain exists
                _LOGGER.debug("Using fallback check - conversation domain exists")
                return True
            
            return False
            
        except Exception as ex:
            _LOGGER.warning("OpenAI conversation check failed: %s", ex)
            # Return True anyway to let user try - they'll get error if it doesn't work
            return True

    @staticmethod
    def _get_ingredient_ceiling(
        user_ingredient_count: int,
        cooking_style: str,
        complexity: int,
    ) -> int:
        """Return the maximum number of *extra* ingredients the AI may add.

        The ceiling is derived from the cooking-style base ratio (see
        ``_INGREDIENT_CEILING_BY_STYLE``) adjusted by the complexity slider:

        - complexity 1 → 60 % of the base ceiling  (very simple)
        - complexity 2 → 80 %
        - complexity 3 → 100 % (baseline, no adjustment)
        - complexity 4 → 120 %
        - complexity 5 → 140 %  (chef level)

        Unrecognised cooking styles fall back to ``_INGREDIENT_CEILING_DEFAULT``
        (1.0). Complexity values outside [1, 5] are clamped silently.

        The returned value is always at least 1 so the AI is never forced to
        use *only* the user's ingredients.
        """
        base_ratio = _INGREDIENT_CEILING_BY_STYLE.get(
            cooking_style, _INGREDIENT_CEILING_DEFAULT
        )
        # ±20 % per step away from complexity 3, clamped to [1, 5]
        clamped = max(1, min(5, complexity))
        complexity_multiplier = 1.0 + (clamped - 3) * 0.20
        max_extra = round(user_ingredient_count * base_ratio * complexity_multiplier)
        return max(1, max_extra)

    async def generate_recipe_suggestions(
        self,
        ingredients: List[str],
        cooking_style: str,
        appliance_ids: Optional[List[str]] = None,
        main_appliance_id: Optional[str] = None,
        dietary_restrictions: Optional[List[str]] = None,
        servings: int = 4,
        max_time_minutes: Optional[int] = None,
        complexity: int = 3,
        cuisines: Optional[List[str]] = None,
        language: str = "en",
        measurement_system: str = "us",
        compulsory_ingredients: Optional[List[str]] = None,
        cooking_mode: str = "A",
        shelf_items: Optional[List[str]] = None,
        cuisine_context: Optional[List[Dict[str, Any]]] = None,
        dish_seed: Optional[str] = None,
        ingredient_notes: Optional[List[Dict[str, Any]]] = None,
        cut_context: Optional[Dict[str, Any]] = None,
        compulsory_appliance_ids: Optional[List[str]] = None,
    ) -> List[AIRecipeSuggestion]:
        """Generate 4 recipe suggestions from AI.
        
        Args:
            ingredients: List of ingredient names
            cooking_style: Cooking style preference (from CookingStyle enum)
            appliance_ids: Optional list of available appliance IDs
            main_appliance_id: Optional ID of the primary/selected appliance
            dietary_restrictions: Optional dietary restrictions
            servings: Number of servings
            max_time_minutes: Optional maximum cooking time
            complexity: Recipe complexity 1-5 (1=very simple, 5=chef level)
            cuisines: Optional list of cuisine/region IDs for fusion cooking
            language: UI language code ('en', 'sv', 'da')
            measurement_system: Measurement system ('se', 'dk', 'uk', 'us')
            compulsory_ingredients: Ingredients that MUST appear in every recipe
            cooking_mode: 'A' (ignore shelf), 'B' (cook now — shelf only),
                          'C' (cook later — add shopping list step)
            shelf_items: Items currently on the user's shelf (used for modes B & C)
            cuisine_context: The selected cuisines' own description and signature
                rows, sent by the panel from the cuisine files (C1)
        
        Returns:
            List of 4 recipe suggestions
        """
        # Get appliance info
        appliance_info = await self._get_appliance_info(appliance_ids)
        
        # The catalogue's own technique for every cut the cook named, not only
        # the protein: a side dish has a cut file of its own, and that file is
        # what says how it is cooked.
        named_cuts = catalogue_cuts(
            ingredients, normalize_cut_context(cut_context), language
        )

        # Build the prompt for AI
        prompt = self._build_suggestion_prompt(
            ingredients=ingredients,
            cooking_style=cooking_style,
            appliance_info=appliance_info,
            main_appliance_id=main_appliance_id,
            dietary_restrictions=dietary_restrictions,
            servings=servings,
            max_time_minutes=max_time_minutes,
            complexity=complexity,
            cuisines=cuisines,
            language=language,
            measurement_system=measurement_system,
            compulsory_ingredients=compulsory_ingredients or [],
            cooking_mode=cooking_mode,
            shelf_items=shelf_items or [],
            cuisine_context=cuisine_context,
            dish_seed=dish_seed,
            ingredient_notes=ingredient_notes,
            cut_context=normalize_cut_context(cut_context),
            compulsory_appliance_ids=compulsory_appliance_ids or [],
            named_cuts=named_cuts,
        )
        
        # Call OpenAI via conversation integration
        try:
            self._set_status("")  # clear any stale status from a previous call
            parsed_suggestions: Dict[str, Any] = {}

            def _accepts(text: str) -> bool:
                """A reachable agent that sends [] has not answered the question."""
                try:
                    parsed_suggestions["value"] = self._parse_suggestions(text)
                except Exception as parse_error:
                    _LOGGER.warning(
                        "AI answered without usable suggestions: %s", parse_error
                    )
                    return False
                return bool(parsed_suggestions["value"])

            response = await self._call_openai(prompt, language, validator=_accepts)
            self._set_status("✅ Response received — parsing recipes...")
            suggestions = parsed_suggestions.get("value")
            if suggestions is None:
                suggestions = self._parse_suggestions(response)
            # A whole entry that is one of the cook's labels gets the cook's own
            # spelling back ("potatis" -> "Potatis"); nothing else is rewritten.
            labels = locked_labels(ingredients)
            for suggestion in suggestions:
                suggestion.main_ingredients = restore_labels(
                    suggestion.main_ingredients, labels
                )
            
            if not suggestions:
                _LOGGER.warning("No suggestions parsed from AI response")
                return self._get_fallback_suggestions(ingredients, language)
            
            return suggestions
            
        except Exception as ex:
            _LOGGER.error("Failed to generate recipe suggestions: %s", ex, exc_info=True)
            # Pass the original error message through unchanged — it is already
            # user-friendly (e.g. "All AI agents overloaded…" or a communication
            # error).  Wrapping with "check your OpenAI configuration" is both
            # misleading for non-OpenAI backends and unhelpful for transient errors.
            raise RuntimeError(str(ex)) from ex
    
    async def get_recipe_detail(
        self,
        suggestion_id: str,
        suggestion: AIRecipeSuggestion,
        appliance_ids: Optional[List[str]] = None,
        main_appliance_id: Optional[str] = None,
        cooking_style: str = "quick_and_easy",
        complexity: int = 3,
        user_ingredients: Optional[List[str]] = None,
        servings: int = 4,
        language: str = "en",
        measurement_system: str = "us",
        cut_context: Optional[Dict[str, Any]] = None,
        compulsory_appliance_ids: Optional[List[str]] = None,
    ) -> Optional[AIRecipeDetail]:
        """Get detailed recipe for a suggestion.
        
        Args:
            suggestion_id: ID of the suggestion to expand
            suggestion: The suggestion object with recipe summary
            appliance_ids: Optional list of available appliance IDs
            main_appliance_id: Optional ID of the primary/selected appliance
            cooking_style: Original cooking style used for suggestions
            complexity: Recipe complexity 1-5 (used for ingredient ceiling)
            user_ingredients: Original user-selected ingredients (for ceiling)
            servings: Number of servings requested by the user
            language: UI language code ('en', 'sv', 'da')
            measurement_system: Measurement system ('se', 'dk', 'uk', 'us')
            cut_context: The selected cut's own slice (A1/A5/A7)
        
        Returns:
            Detailed recipe with instructions
        """
        # Check if we already generated this detail
        if suggestion_id in self._session_recipes:
            return self._session_recipes[suggestion_id]
        
        # Get appliance info
        appliance_info = await self._get_appliance_info(appliance_ids)
        labels = locked_labels(user_ingredients or suggestion.main_ingredients)
        named_cuts = catalogue_cuts(
            labels, normalize_cut_context(cut_context), language
        )
        
        # Build prompt for detailed recipe
        prompt = self._build_detail_prompt(
            suggestion,
            appliance_info,
            main_appliance_id=main_appliance_id,
            cooking_style=cooking_style,
            complexity=complexity,
            user_ingredients=user_ingredients or suggestion.main_ingredients,
            servings=servings,
            language=language,
            measurement_system=measurement_system,
            cut_context=normalize_cut_context(cut_context),
            compulsory_appliance_ids=compulsory_appliance_ids or [],
            named_cuts=named_cuts,
        )
        
        # Call OpenAI
        try:
            self._set_status("")  # clear any stale status from a previous call
            parsed_detail: Dict[str, Any] = {}

            def _accepts_detail(text: str) -> bool:
                """A truncated or malformed recipe is not a recipe; ask the backup."""
                try:
                    parsed_detail["value"] = self._parse_recipe_detail(
                        text, suggestion, normalize_cut_context(cut_context)
                    )
                except Exception as parse_error:
                    _LOGGER.warning(
                        "AI answered without a usable recipe detail: %s", parse_error
                    )
                    return False
                return True

            response = await self._call_openai(prompt, language, validator=_accepts_detail)
            self._set_status("✅ Recipe details received — processing...")
            detail = parsed_detail.get("value")
            if detail is None:
                detail = self._parse_recipe_detail(
                    response, suggestion, normalize_cut_context(cut_context)
                )
            detail = self._settle_labels(detail, labels)
            problems = self._recipe_problems(
                detail,
                appliance_info,
                main_appliance_id,
                labels,
                suggestion.cook_time_minutes,
                named_cuts,
            )
            if problems:
                # One corrective round, not a loop: the answer is measured against
                # the appliances and the labels the request actually carried.
                _LOGGER.warning(
                    "AI recipe did not fit the request (%s); asking once more",
                    "; ".join(problems),
                )
                repaired = await self._call_openai(
                    prompt + repair_directive(problems), language
                )
                candidate = self._parse_recipe_detail(
                    repaired, suggestion, normalize_cut_context(cut_context)
                )
                candidate = self._settle_labels(candidate, labels)
                remaining = self._recipe_problems(
                    candidate,
                    appliance_info,
                    main_appliance_id,
                    labels,
                    suggestion.cook_time_minutes,
                    named_cuts,
                )
                if len(remaining) <= len(problems):
                    detail = candidate
                    problems = remaining
                if problems:
                    _LOGGER.warning(
                        "AI recipe still does not fit the request: %s",
                        "; ".join(problems),
                    )
            
            # Cache the detail
            self._session_recipes[suggestion_id] = detail
            return detail
            
        except Exception as ex:
            _LOGGER.error("Failed to get recipe detail: %s", ex, exc_info=True)
            raise RuntimeError(f"Failed to get recipe detail: {str(ex)}")

    
    def convert_to_unified_recipe(
        self,
        detail: AIRecipeDetail,
    ) -> UnifiedRecipe:
        """Convert AI recipe detail to UnifiedRecipe format.
        
        Args:
            detail: AI recipe detail
        
        Returns:
            UnifiedRecipe that can be used with appliance system
        """
        # Generate a unique recipe ID
        self._recipe_counter += 1
        recipe_id = 9000 + self._recipe_counter  # AI recipes start at 9000
        
        # Extract features from appliances
        required_features = set()
        for appliance in detail.suggestion.required_appliances:
            # Map appliance names to features
            if "oven" in appliance.lower() or "combi" in appliance.lower():
                required_features.add("oven")
            if "air" in appliance.lower() and "fry" in appliance.lower():
                required_features.add("air_fry")
            if "probe" in appliance.lower() or "meater" in appliance.lower():
                required_features.add("temperature_probe")
        
        # Parse difficulty
        difficulty_map = {
            "easy": RecipeDifficulty.EASY,
            "medium": RecipeDifficulty.MEDIUM,
            "hard": RecipeDifficulty.HARD,
        }
        difficulty = difficulty_map.get(
            detail.suggestion.difficulty.lower(),
            RecipeDifficulty.MEDIUM
        )
        
        # Create unified recipe
        recipe = UnifiedRecipe(
            id=recipe_id,
            name=detail.suggestion.name,
            description=detail.suggestion.description,
            required_features=required_features,
            optional_features=set(),
            suggested_appliances=detail.suggestion.required_appliances,
            alternative_appliances=[],
            phases=detail.phases,
            use_probe=detail.use_probe,
            target_temp_c=detail.target_temp_c,
            target_temp_f=detail.target_temp_f,
            ingredients=detail.ingredients,
            instructions=detail.instructions,
            tips=detail.tips,
            prep_time_minutes=detail.prep_time_minutes,
            cook_time_minutes=detail.suggestion.cook_time_minutes,
            servings=detail.servings,
            difficulty=difficulty,
            custom_tags={"ai_generated", "custom"},
        )
        
        return recipe
    
    async def _get_appliance_info(
        self,
        appliance_ids: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Get information about available appliances.
        
        Args:
            appliance_ids: Optional list of appliance IDs to include
        
        Returns:
            Dictionary with appliance information
        """
        registry = get_registry(self.hass)
        
        if not appliance_ids:
            # Get all appliances
            appliances = registry.get_all_appliances()
        else:
            # Get specific appliances
            appliances = [
                registry.get_appliance(aid)
                for aid in appliance_ids
                if registry.get_appliance(aid)
            ]
        
        # Extract appliance info
        info = {
            "appliances": [],
            "features": set(),
        }
        
        for appliance in appliances:
            # Build feature details including modification notes
            feature_details = {}
            for fname, feature in appliance.features.items():
                ftype = appliance.get_feature_type(fname)
                fnotes = appliance.get_feature_notes(fname)
                # The mode's own data goes with it: the model cannot keep a phase
                # inside a mode whose range it has never been told.
                detail = {
                    "type": ftype.value if ftype else "standard",
                    "display_name": getattr(feature, "display_name", fname) or fname,
                    "description": getattr(feature, "description", "") or "",
                    "supports_probe": bool(getattr(feature, "supports_probe", False)),
                }
                span = getattr(feature, "temperature_range_c", None)
                if isinstance(span, (list, tuple)) and len(span) == 2:
                    detail["temperature_range_c"] = [int(span[0]), int(span[1])]
                if fnotes:
                    detail["notes"] = fnotes
                feature_details[fname] = detail
            
            entry = {
                "appliance_id": appliance.appliance_id,
                "name": appliance.name,
                "brand": appliance.brand,
                "model": appliance.model,
                "features": list(appliance.features.keys()),
                "feature_details": feature_details,
            }
            # An entry without brand and model still has a name; the prompt uses it.
            entry["display_name"] = appliance_display_name(entry)
            info["appliances"].append(entry)
            info["features"].update(appliance.features.keys())
        
        return info
    
    def _build_suggestion_prompt(
        self,
        ingredients: List[str],
        cooking_style: str,
        appliance_info: Dict[str, Any],
        dietary_restrictions: Optional[List[str]],
        servings: int,
        max_time_minutes: Optional[int],
        complexity: int = 3,
        cuisines: Optional[List[str]] = None,
        main_appliance_id: Optional[str] = None,
        language: str = "en",
        measurement_system: str = "us",
        compulsory_ingredients: Optional[List[str]] = None,
        cooking_mode: str = "A",
        shelf_items: Optional[List[str]] = None,
        cuisine_context: Optional[List[Dict[str, Any]]] = None,
        dish_seed: Optional[str] = None,
        ingredient_notes: Optional[List[Dict[str, Any]]] = None,
        cut_context: Optional[Dict[str, Any]] = None,
        compulsory_appliance_ids: Optional[List[str]] = None,
        named_cuts: Optional[List[Dict[str, Any]]] = None,
    ) -> str:
        """Build prompt for recipe suggestions.
        
        Args:
            ingredients: Selected ingredients
            cooking_style: Cooking style
            appliance_info: Available appliances and features
            dietary_restrictions: Dietary restrictions
            servings: Number of servings
            max_time_minutes: Maximum cooking time
            complexity: Recipe complexity 1-5
            cuisines: Optional cuisine/region preferences
            language: UI language code ('en', 'sv', 'da')
            measurement_system: Measurement system ('se', 'dk', 'uk', 'us')
        
        Returns:
            Formatted prompt for OpenAI
        """
        appliance_list = (
            equipment_block(appliance_info, main_appliance_id)
            or "standard kitchen equipment"
        )
        
        feature_list = ", ".join(sorted(appliance_info["features"]))
        
        # Build modification notes section for AI context
        mod_notes_lines = []
        for a in appliance_info.get("appliances", []):
            for fname, detail in a.get("feature_details", {}).items():
                if detail.get("notes"):
                    mod_notes_lines.append(f"- {a['name']} {fname}: {detail['notes']}")
        modification_notes = ""
        if mod_notes_lines:
            modification_notes = (
                "\n\nAppliance modification notes (adapt recipes accordingly):\n"
                + "\n".join(mod_notes_lines)
            )

        # The appliance rules. No pseudo-ingredient goes into the food list: an
        # appliance is equipment, and a made-up "use X programs" item pushed the
        # cook's own ingredients aside — it read as a foreign-language ingredient in
        # a Swedish request and forced every component into the primary (a roast
        # potato ended up in a pressure cooker with a combi oven on the counter).
        if main_appliance_id and appliance_info and appliance_info.get("appliances"):
            if not any(
                a.get("appliance_id") == main_appliance_id
                for a in appliance_info["appliances"]
            ):
                _LOGGER.warning(
                    "main_appliance_id '%s' not found in appliance_info; "
                    "skipping primary appliance directive",
                    main_appliance_id,
                )
        primary_appliance_directive = primary_appliance_rule(
            appliance_info, main_appliance_id
        ) + parallel_appliances_rule(appliance_info) + compulsory_appliance_rule(
            appliance_info, compulsory_appliance_ids
        )
        
        restrictions = (
            f"\nDietary restrictions: {', '.join(dietary_restrictions)}"
            if dietary_restrictions else ""
        )
        
        time_constraint = (
            f"\nMaximum cooking time: {max_time_minutes} minutes"
            if max_time_minutes else ""
        )

        complexity_labels = {
            1: "very simple (few steps, basic techniques, beginner-friendly)",
            2: "simple (straightforward, minimal prep)",
            3: "medium (moderate steps, some technique required)",
            4: "complex (multi-step, advanced techniques)",
            5: "chef level (restaurant-quality, advanced skills required)",
        }
        complexity_desc = complexity_labels.get(complexity, complexity_labels[3])

        # --- Ingredient ceiling rule ---
        max_extra = self._get_ingredient_ceiling(
            user_ingredient_count=len(ingredients),
            cooking_style=cooking_style,
            complexity=complexity,
        )
        ingredient_ceiling_rule = (
            f"\nCRITICAL RULE — INGREDIENT LIMIT:\n"
            f"The user selected {len(ingredients)} ingredient(s). You may add at most "
            f"{max_extra} additional ingredient(s) beyond those listed above (excluding "
            f"basic staples: oil, butter, salt, black pepper, sugar, vinegar). "
            f"This is a hard ceiling — do NOT exceed it. This limit reflects the "
            f"'{cooking_style.replace('_', ' ')}' cooking style at complexity {complexity}."
        )

        # --- Cooking-time honesty rule ---
        cooking_time_honesty_rule = (
            "\nCRITICAL RULE — HONEST COOKING TIME:\n"
            "The cook_time_minutes value MUST include every minute the cook must spend "
            "from start to finish — including pre-soaking, dry-brining, marinating, "
            "tempering, resting, and any other prep the cook must perform. "
            "Do NOT assume any ingredient has been pre-prepared in advance UNLESS the "
            "user explicitly listed it in its pre-prepped form (e.g. 'pre-soaked rice "
            "noodles' means no soaking time; 'rice noodles' means soaking time IS "
            "included). Never hide prep time by assuming it was already done."
        )

        cuisine_hint = ""
        if cuisines and len(cuisines) > 0:
            cuisine_names = [c.replace('_', ' ').title() for c in cuisines]
            if len(cuisine_names) == 1:
                cuisine_hint = f"\nCuisine focus: {cuisine_names[0]} — IMPORTANT: use authentic local {cuisine_names[0]} cooking traditions as practiced in the cuisine's countries of origin, NOT Americanized/Westernized adaptations. Suggest dishes that locals would recognize and cook at home."
            else:
                cuisine_hint = f"\nCuisine fusion: combine elements from {', '.join(cuisine_names)} — blend authentic local traditions from each cuisine. Each cuisine's contribution should reflect how it is cooked in its home country, not Westernized versions."
        
        # --- C1: the cuisine files' description and signature rows ---
        cuisine_context_directive = ""
        cuisine_context_lines = cuisine_focus_lines(cuisine_context)
        if cuisine_context_lines:
            cuisine_context_directive = (
                "\nCUISINE CONTEXT (from the cuisine files — use its terminology and\n"
                "signature ingredients; do NOT quote it as a block):\n"
                + "\n".join(cuisine_context_lines)
            )

        # C2: what the cuisine rows say about the picked ingredients. Context
        # only — the notes never override compulsory ingredients.
        ingredient_notes_directive = ""
        note_lines = ingredient_note_lines(ingredient_notes)
        if note_lines:
            ingredient_notes_directive = (
                "\nINGREDIENT NOTES (from the cuisine files — background, not rules):\n"
                + "\n".join(note_lines)
            )

        # C3: a named dish is a seed, not a requirement — it steers the
        # suggestion towards something recognisable without overriding the
        # compulsory ingredients or a dietary restriction.
        dish_seed_directive = ""
        if dish_seed:
            seed = " ".join(str(dish_seed).split())[:120]
            dish_seed_directive = (
                f"\nDISH SEED: the user wants to cook: {seed}. Follow that dish's own "
                "character in the name and the ingredients. It is a hint, not a rule — "
                "compulsory ingredients and dietary restrictions still win."
            )
        
        # --- Phase 8a: Compulsory ingredients directive ---
        compulsory_directive = ""
        if compulsory_ingredients:
            compulsory_directive = (
                f"\nCRITICAL RULE — COMPULSORY INGREDIENTS:\n"
                f"The recipe MUST use ALL of the following ingredients: "
                f"{', '.join(compulsory_ingredients)}. "
                f"Every single one of these ingredients MUST appear in every suggested recipe. "
                f"This is a hard requirement — do NOT omit any of them. "
                f"Write each one's name in the recipe language even when the list gives "
                f"it in another language; never echo a foreign label into the recipe "
                f"text or into the dish name."
            )

        # --- Phase 8c: Cooking mode directives ---
        mode_directive = ""
        effective_shelf = list(shelf_items or [])
        if cooking_mode == "B" and effective_shelf:
            # Case-insensitive deduplication for the combined pool
            seen_lower: Set[str] = set()
            combined: List[str] = []
            for ing in list(ingredients) + effective_shelf:
                key = ing.lower()
                if key not in seen_lower:
                    seen_lower.add(key)
                    combined.append(ing)
            mode_directive = (
                f"\nCRITICAL RULE — COOK NOW (Mode B):\n"
                f"Use ONLY the following ingredients and the user's available shelf items. "
                f"Do NOT include any ingredient the user doesn't have. "
                f"Combined available ingredient pool: {', '.join(combined)}."
            )
        elif cooking_mode == "C" and effective_shelf:
            mode_directive = (
                f"\nCOOK LATER (Mode C):\n"
                f"The user has these items on their shelf: {', '.join(effective_shelf)}. "
                f"You MAY suggest recipes that need additional ingredients. "
                f"For each recipe, note which of the main_ingredients are NOT currently "
                f"available on the shelf — the app will generate a shopping list automatically."
            )

        # Phase 7: Language and measurement system directives for AI
        language_directive = self._build_language_directive(language, measurement_system)

        # The cook's own labels, locked: the model may not translate them into
        # another language or swap one spice for another.
        ingredient_labels = ingredient_label_directive(ingredients, language)

        # A1/A5/A7: the cut's own slice pins the suggestions to the cut — the
        # cut's name in the user's language, the probe band its file owns and
        # only the cooking methods its own recipe files publish. The detail
        # prompt has carried this since v0.10.6.3; the suggestion list did not,
        # so four generic dishes could answer a request that named one cut.
        cut_directive = cut_context_directive(cut_context, language)
        cut_directive += technique_directive(named_cuts)

        prompt = f"""You are a professional chef creating recipes for a home kitchen.
{primary_appliance_directive}{language_directive}{cut_directive}{compulsory_directive}{mode_directive}
Available ingredients: {', '.join(ingredients)}{ingredient_labels}
Also assume basic staples are available: cooking oil, butter, salt, black pepper, sugar, vinegar.
Cooking style: {cooking_style.replace('_', ' ')}
Servings: {servings}
Complexity level: {complexity_desc}{cuisine_hint}{cuisine_context_directive}{dish_seed_directive}{ingredient_notes_directive}{restrictions}{time_constraint}
{ingredient_ceiling_rule}
{cooking_time_honesty_rule}
Available kitchen equipment:
{appliance_list}

Available cooking features:
{feature_list}{modification_notes}

CRITICAL RULE — AUTHENTIC LOCAL COOKING:
When a cuisine is specified, you MUST suggest recipes that follow the authentic local
cooking traditions of that cuisine's home country. Do NOT suggest Americanized or
Westernized adaptations. For example:
- Indian: suggest dishes like Dal Makhani, Chole, Sambar, Aviyal — NOT "Chicken Tikka Masala"
  (a British invention). Use traditional souring agents (tamarind, amchur, kokum) not tomato
  in every dish. Tomato-based gravies are a modern/colonial addition.
- Chinese: suggest dishes like Mapo Tofu, Kung Pao Chicken, Red-Braised Pork (Hong Shao Rou)
  — NOT "General Tso's Chicken" or "Orange Chicken" (American-Chinese inventions).
- Middle Eastern: suggest dishes like Musakhan, Makloubeh, Mansaf, Kousa Mahshi
  — NOT simplified "falafel wraps" or dishes heavy on tomato sauce.
- Thai: suggest dishes like Gaeng Som, Larb, Khao Soi — NOT just Pad Thai and Green Curry.
If the user wants fusion (e.g., Indian + American), both cuisines will be listed above
and you should then blend them. A single cuisine means: cook it the local way.

Please suggest 4 quite different recipes using these ingredients. For each recipe, provide:
1. Recipe name - IMPORTANT naming rules:
   - Prefer well-known, real dish names that people can find online (e.g. "Dal Makhani", "Mapo Tofu", "Bibimbap", "Shakshuka", "Musakhan").
   - Only use a creative/poetic name if the dish is a well-known classic (e.g. "Coq au Vin" is fine, but don't invent names like "Midnight Sun Grilled Salmon").
   - For original/invented recipes, use a simple descriptive name based on the main ingredients and cooking method (e.g. "Pan-Seared Salmon with Dill Cream Sauce").
2. Brief description (1-2 sentences)
3. Total cooking time in minutes (MUST include all prep: soaking, marinating, dry-brining, etc.)
4. Difficulty level (easy, medium, or hard)
5. Main ingredients used from the list
6. Required appliances/equipment
7. Cuisine type (if applicable)
8. Whether this is a known/classic recipe or an AI-created original ("known" or "original")

Try to include at least 2 well-known classic recipes that people can search for online, and mark the rest as originals.
If you have web search tools available, use them to find and verify real recipe sources.

CRITICAL RULE — MACHINE VALUES:
Keep schema-controlled values as stable English IDs regardless of recipe language:
- "difficulty" MUST be one of "easy", "medium", or "hard".
- "recipe_origin" MUST be "known" or "original".
- "cuisine_type", "required_appliances", and appliance IDs MUST use canonical IDs.
Only human-facing values such as name, description and the names of ingredients you
add yourself are written in the recipe language. "main_ingredients" copies the cook's
own labels exactly as the rule above requires — it never translates them.

Format your response as a JSON array with exactly 4 recipes:
[
  {{
    "name": "Recipe Name",
    "description": "Brief description",
    "cook_time_minutes": 45,
    "difficulty": "medium",
    "main_ingredients": ["ingredient1", "ingredient2"],
    "required_appliances": ["oven", "probe"],
    "cuisine_type": "italian",
    "recipe_origin": "known"
  }},
  ...
]

IMPORTANT: Respond ONLY with the JSON array above. Do not include any explanatory text,
preamble, commentary, or markdown formatting outside the JSON. The very first character
of your response must be '[' and the very last must be ']'.

Make the recipes diverse in cooking methods, flavors, and cuisines.
"""
        return prompt
    
    def _build_detail_prompt(
        self,
        suggestion: AIRecipeSuggestion,
        appliance_info: Dict[str, Any],
        main_appliance_id: Optional[str] = None,
        cooking_style: str = "quick_and_easy",
        complexity: int = 3,
        user_ingredients: Optional[List[str]] = None,
        servings: int = 4,
        language: str = "en",
        measurement_system: str = "us",
        cut_context: Optional[Dict[str, Any]] = None,
        compulsory_appliance_ids: Optional[List[str]] = None,
        named_cuts: Optional[List[Dict[str, Any]]] = None,
    ) -> str:
        """Build prompt for detailed recipe.
        
        Args:
            suggestion: The recipe suggestion to expand
            appliance_info: Available appliances
            main_appliance_id: Optional ID of the primary/selected appliance
            cooking_style: Original cooking style (for ingredient ceiling)
            complexity: Recipe complexity 1-5 (for ingredient ceiling)
            user_ingredients: Original user-selected ingredients (for ceiling)
            servings: Number of servings requested by the user
            language: UI language code ('en', 'sv', 'da')
            measurement_system: Measurement system ('se', 'dk', 'uk', 'us')
        
        Returns:
            Formatted prompt for detailed recipe
        """
        appliance_list = (
            equipment_block(appliance_info, main_appliance_id)
            or "standard kitchen equipment"
        )
        
        # Build modification notes section for AI context
        mod_notes_lines = []
        for a in appliance_info.get("appliances", []):
            for fname, detail in a.get("feature_details", {}).items():
                if detail.get("notes"):
                    mod_notes_lines.append(f"- {a['name']} {fname}: {detail['notes']}")
        modification_notes = ""
        if mod_notes_lines:
            modification_notes = (
                "\n\nAppliance modification notes (adapt recipes accordingly):\n"
                + "\n".join(mod_notes_lines)
            )
        
        # Resolve user ingredients once so the same list is used throughout
        resolved_ingredients = user_ingredients if user_ingredients else suggestion.main_ingredients
        max_extra = self._get_ingredient_ceiling(
            len(resolved_ingredients), cooking_style, complexity
        )

        # Build primary appliance directive (same logic as _build_suggestion_prompt)
        primary_appliance_directive = primary_appliance_rule(
            appliance_info, main_appliance_id
        ) + parallel_appliances_rule(appliance_info) + compulsory_appliance_rule(
            appliance_info, compulsory_appliance_ids
        )

        # Phase 7: Language and measurement system directives for AI
        language_directive = self._build_language_directive(language, measurement_system)

        cut_directive = cut_context_directive(cut_context, language)
        if cut_directive:
            cut_directive += method_digest_directive(cut_context)
        cut_directive += technique_directive(named_cuts)
        # The cook's labels are locked here too: the suggestion's words are already
        # the cook's, and translating them a second time is how "kryddpeppar" came
        # back as "allkrydda".
        ingredient_labels = ingredient_label_directive(resolved_ingredients, language)
        prompt = f"""You are a professional chef. Please provide the complete, detailed recipe for:
{primary_appliance_directive}{language_directive}{cut_directive}{ingredient_labels}
Recipe Name: {suggestion.name}
Description: {suggestion.description}
Main Ingredients: {', '.join(suggestion.main_ingredients)}
Cooking Time: {suggestion.cook_time_minutes} minutes
Difficulty: {suggestion.difficulty}
Cuisine Type: {suggestion.cuisine_type or 'Any'}
Required Appliances: {', '.join(suggestion.required_appliances)}
Cooking Style: {cooking_style.replace('_', ' ')}

Available kitchen equipment:
{appliance_list}{modification_notes}

CRITICAL RULE — INGREDIENT LIMIT:
The user originally selected {len(resolved_ingredients)} ingredient(s): {', '.join(resolved_ingredients)}.
You may add at most {max_extra} additional ingredient(s) beyond those (excluding basic staples: oil, butter, salt, black pepper, sugar, vinegar).
This is a hard ceiling — do NOT exceed it.

CRITICAL RULE — HONEST COOKING TIME:
The total cook time already stated ({suggestion.cook_time_minutes} minutes) MUST be accurate from start to finish — including
pre-soaking, dry-brining, marinating, tempering, resting, and any other prep the cook must perform.
Do NOT assume any ingredient has been pre-prepared in advance UNLESS it was explicitly listed
in its pre-prepped form by the user (e.g. 'pre-soaked rice noodles' means no soaking time needed;
'rice noodles' means soaking time IS included). Never hide prep time by assuming it was already done.
Reflect any such steps explicitly in the instructions and phases.

AUTHENTIC COOKING:
If this recipe belongs to a specific cuisine, cook it the way that cuisine's own
kitchen does — its fats, its acids, its aromatics and its serving pattern — not an
Americanized version of it.

HOW A COOK WRITES THIS RECIPE:
- The dish comes first, the appliances second. Every step is an action a cook takes
  (bryn, sjud, rosta, vänd, sila), with the temperature, and the appliance in
  everyday words (ugnen, stekpannan, airfryern, grytan).
- Every step that gives a time also says how you know it is done: what you see,
  hear or smell ("tills ytan är djupt mahognybrun och släpper från botten"), and
  the internal temperature when the cut has one. A clock alone is not a step.
- Say why, once, in the step or in "tips": what the step does for the dish
  ("saltet drar ut vätska så ytan kan brynas"). A step nobody can learn from is a
  step the cook cannot repair when it goes wrong.
- The plate needs a fat, an acid and two textures. The acid is one this cuisine
  actually uses, it is in the ingredient list and it is used in a step. Seasoning
  (salt, pepper) is on the list when a step uses it.
- No ingredient without a job, and no component invented so that an appliance gets
  used: a dish that needs one appliance uses one.

Please provide the full detailed recipe with:
1. Complete ingredient list with precise measurements (for {servings} servings)
2. Detailed step-by-step cooking instructions (numbered, including any pre-soak/marinate/dry-brine steps)
3. For EACH instruction step, list which ingredients from the full ingredient list are used in that step
4. Cooking phases with specific temperatures and times
5. Helpful tips and tricks for best results
6. Temperature probe usage if meat/protein is involved

Format your response as JSON:
{{
  "ingredients": [{self._get_example_ingredients(language, measurement_system)}],
  "instructions": [{self._get_example_instructions(language, measurement_system)}],
  "step_ingredients": [{self._get_example_step_ingredients(language, measurement_system)}],
  "tips": [{self._get_example_tips(language)}],
  "phases": [
    {{
      "appliance_id": "the id of the appliance that runs this phase",
      "mode": "that appliance's own mode id",
      "temperature_c": 200,
      "temperature_f": 392,
      "duration_minutes": 25,
      "description": "{self._get_example_phase_description(language)}"
    }}
  ],
  "use_probe": true,
  "method": "one of the cut's own method ids",
  "target_temp_c": 74,
  "target_temp_f": 165,
  "prep_time_minutes": 15,
  "servings": {servings}
}}

IMPORTANT: Respond ONLY with the JSON object above. Do not include any explanatory text,
preamble, commentary, or markdown formatting outside the JSON. The very first character
of your response must be '{{' and the very last must be '}}'.

CRITICAL RULE — STEP INGREDIENTS:
The "step_ingredients" array MUST have exactly the same number of elements as the "instructions" array.
Each element is a list of the ingredient names (matching entries in the "ingredients" list) that are
used or needed in that step. This lets the app highlight which ingredients to grab for each step.
If a step uses no ingredients (e.g. "Let rest for 5 minutes"), use an empty list [].

CRITICAL RULE — MACHINE VALUES:
Keep phase "mode" values and appliance identifiers as canonical English IDs. Keep all numeric
temperature fields numeric. Translate only human-facing strings, including phase descriptions.
"""
        return prompt

    # ------------------------------------------------------------------
    # Phase 7: Language and measurement helpers for AI prompts
    # ------------------------------------------------------------------

    @staticmethod
    def _build_language_directive(language: str, measurement_system: str) -> str:
        """Build the language/measurement directive to inject into AI prompts."""
        if language not in SUPPORTED_LANGUAGES:
            raise ValueError(f"Unsupported recipe language: {language}")

        # Language directive — ALWAYS explicit to prevent the AI from
        # writing in the cuisine's language instead of the user's language.
        language_directives = {
            "sv": (
                "\nCRITICAL RULE — LANGUAGE:\n"
                "Write the ENTIRE recipe in Swedish (svenska). All text — recipe name, "
                "description, ingredients, instructions, tips — MUST be in Swedish. "
                "Use natural Swedish culinary vocabulary. "
                "Even if the cuisine is Danish, Finnish, French, etc., the recipe text "
                "MUST still be written in Swedish — only use the original language for "
                "the dish name if it is a well-known proper noun."
            ),
            "da": (
                "\nCRITICAL RULE — LANGUAGE:\n"
                "Write the ENTIRE recipe in Danish (dansk). All human-facing text — recipe name, "
                "description, ingredients, instructions, phase descriptions, and tips — MUST be in Danish. "
                "Use natural Danish culinary vocabulary. "
                "Even if the cuisine is Swedish, Finnish, French, etc., the recipe text "
                "MUST still be written in Danish — only use the original language for "
                "the dish name if it is a well-known proper noun."
            ),
            "en": (
                "\nCRITICAL RULE — LANGUAGE:\n"
                "Write the ENTIRE recipe in English. All text — recipe name, "
                "description, ingredients, instructions, tips — MUST be in English. "
                "Even if the cuisine is Danish, Swedish, French, Japanese, etc., the recipe "
                "text MUST still be written in English — only use the original language for "
                "the dish name if it is a well-known proper noun."
            ),
        }
        parts = [language_directives[language]]

        # Measurement directive
        if measurement_system == "se":
            parts.append(
                "\nCRITICAL RULE — MEASUREMENTS:\n"
                "Use Swedish measurement units ONLY. "
                "Volume: krm (1 ml), tsk (5 ml), msk (15 ml), cl, dl, l. "
                "Mass: g, hg (100 g), kg. "
                "NEVER use cups, tablespoons, teaspoons, oz, lb, or fl oz. "
                "Prefer dl over cl when ≥ 0,5 dl. Use hg for amounts ≥ 100 g. "
                "Use kg for amounts ≥ 500 g. Temperatures in °C only. "
                "Use comma as decimal separator (e.g. 0,5 dl NOT 0.5 dl; 1,5 hg NOT 1.5 hg)."
            )
        elif measurement_system == "dk":
            parts.append(
                "\nCRITICAL RULE — MEASUREMENTS:\n"
                "Use Danish recipe measurements ONLY. "
                "Volume: ml, tsk (5 ml), spsk (15 ml), cl, dl, l. "
                "Mass: g, kg. "
                "NEVER use cups, tablespoons, teaspoons, msk, krm, hg, oz, lb, or fl oz. "
                "Prefer dl for amounts of at least 0,5 dl and use kg for amounts of at least 1 kg. "
                "Temperatures in °C only. "
                "Use comma as decimal separator (e.g. 0,5 dl NOT 0.5 dl). "
                "A knsp (knife-tip amount) is qualitative; preserve it as text and never assign it a numeric volume."
            )
        elif measurement_system == "uk":
            parts.append(
                "\nCRITICAL RULE — MEASUREMENTS:\n"
                "Use UK metric units. Volume: tsp, tbsp, ml, dl, l. "
                "Mass: g, kg. NEVER use cups, oz, lb, or fl oz. "
                "Temperatures in °C only."
            )
        # else: US is the default (cups, oz, lb, °F) — no directive needed

        return "".join(parts)

    @staticmethod
    def _get_example_ingredients(language: str, measurement_system: str) -> str:
        """Return example ingredient strings for the JSON format hint."""
        terms = {
            "en": ("chicken breast, diced", "rice", "olive oil", "cream"),
            "sv": ("kycklingbröst, tärnad", "ris", "olivolja", "grädde"),
            "da": ("kyllingebryst i tern", "ris", "olivenolie", "fløde"),
        }
        chicken, rice, oil, cream = terms.get(language, terms["en"])
        if measurement_system == "se":
            return f'"5 dl {rice}", "400 g {chicken}", "2 msk {oil}", "0,5 dl {cream}"'
        if measurement_system == "dk":
            return f'"4 dl {rice}", "400 g {chicken}", "2 spsk {oil}", "0,5 dl {cream}"'
        if measurement_system == "uk":
            return f'"300 g {chicken}", "400 ml {rice}", "2 tbsp {oil}"'
        return f'"1 lb {chicken}", "2 cups {rice}", "2 tbsp {oil}"'

    @staticmethod
    def _get_example_instructions(language: str, measurement_system: str) -> str:
        """Return example instruction strings for the JSON format hint."""
        system = MEASUREMENT_SYSTEMS.get(measurement_system)
        temperature = "400°F (200°C)" if system and system.temp_unit == "F" else "200°C"
        if language == "sv":
            return f'"Steg 1: Värm ugnen till {temperature}", "Steg 2: Krydda kycklingen med salt och peppar"'
        if language == "da":
            return f'"Trin 1: Forvarm ovnen til {temperature}", "Trin 2: Krydr kyllingen med salt og peber"'
        return f'"Step 1: Preheat oven to {temperature}", "Step 2: Season chicken with salt and pepper"'

    @staticmethod
    def _get_example_tips(language: str) -> str:
        """Return example tip strings for the JSON format hint."""
        if language == "sv":
            return '"Tips 1: Låt köttet vila 5 minuter innan servering", "Tips 2: Använd färska örter"'
        if language == "da":
            return '"Tip 1: Lad kødet hvile i 5 minutter før servering", "Tip 2: Brug friske krydderurter"'
        return '"Tip 1: Let meat rest 5 minutes before serving", "Tip 2: Use fresh herbs for best flavor"'

    @staticmethod
    def _get_example_step_ingredients(language: str, measurement_system: str) -> str:
        """Return example step_ingredients arrays for the JSON format hint."""
        if language == "sv":
            return '["olivolja"], ["kycklingbröst, tärnad", "salt", "peppar"]'
        if language == "da":
            return '["olivenolie"], ["kyllingebryst i tern", "salt", "peber"]'
        return '["olive oil"], ["chicken breast, diced", "salt", "pepper"]'

    @staticmethod
    def _get_example_phase_description(language: str) -> str:
        """Return a localized phase-description example."""
        return {
            "en": "Roast chicken until golden",
            "sv": "Stek kycklingen tills den är gyllene",
            "da": "Steg kyllingen, til den er gylden",
        }.get(language, "Roast chicken until golden")

    # Keywords that identify a transient / overload error from the AI service.
    # Checked both against exception messages and response text.
    # Both "rate limit" and "rate_limit" are included because different providers
    # use different formats (e.g. OpenAI uses spaces, Google uses underscores).
    _TRANSIENT_ERROR_INDICATORS: tuple = (
        "503",
        "429",
        "522",
        "524",
        "unavailable",
        "high demand",
        "try again later",
        "temporarily unavailable",
        "service unavailable",
        "rate limit",
        "rate_limit",
        "quota exceeded",
        "overloaded",
        "capacity",
        "resource_exhausted",
        "resourceexhausted",
        "timeout",
        "timed out",
    )

    @staticmethod
    def _retry_after_seconds(text: str) -> Optional[float]:
        """The seconds a provider asked us to wait, when it said so.

        Read from the error text because the conversation layer hands back a
        string: "429 ... retry after 34", "Retry-After: 34" or Groq's
        "Please try again in 7.5s". Nothing is inferred when the provider stays
        silent.
        """
        match = re.search(
            r"(?:retry[-_ ]?after|try again in)[^\d]{0,12}(\d+(?:\.\d+)?)", text, re.I
        )
        if not match:
            return None
        try:
            seconds = float(match.group(1))
        except ValueError:
            return None
        return seconds if 0 < seconds <= 600 else None

    @classmethod
    def _is_transient_error(cls, text: str) -> bool:
        """Return True when *text* contains a known transient-error indicator."""
        lower = text.lower()
        return any(ind in lower for ind in cls._TRANSIENT_ERROR_INDICATORS)

    @staticmethod
    def _check_ai_response_for_errors(response: str) -> None:
        """Check for known AI error patterns and raise ValueError with a helpful message.

        This must be called BEFORE any ``try/except`` block that would swallow the
        ValueError — doing so ensures the user-friendly message reaches the caller
        without being re-wrapped by generic exception handlers.

        Note: transient service errors (503 / 429 / overloaded) are NOT raised here;
        they are handled by the retry loop in ``_call_openai`` which calls
        ``_is_transient_error`` directly.

        Raises:
            ValueError: if the response contains a known error pattern.
        """
        response_lower = response.lower()

        # Transient service errors (503 / 429 / rate-limit / UNAVAILABLE).
        # These are retried by _call_openai — raise here only when all retries
        # are exhausted (the caller sets a flag to skip further retries).
        if AIRecipeBuilder._is_transient_error(response):
            _LOGGER.error(
                "AI service returned a transient error after all retries: %s",
                response[:500],
            )
            raise ValueError(
                f"The AI service is temporarily unavailable (high demand or rate limit). "
                f"Please try again in a few minutes. "
                f"AI response: {response[:500]}"
            )

        # Token-limit cut-off
        if "max_tokens" in response_lower or "FinishReason.MAX_TOKENS" in response:
            _LOGGER.error("AI response cut off by token limit: %s", response[:500])
            raise ValueError(
                "The AI response was cut off due to token limits. "
                "Please configure your AI assistant with a higher max_tokens setting "
                "(recommended: 2000 or more for recipe generation)."
            )

        # Content policy block
        if "content violations" in response_lower or "got blocked" in response_lower:
            _LOGGER.error("AI blocked response due to content policy: %s", response[:500])
            raise ValueError(
                "The AI blocked the response due to content policy. "
                "This may be a false positive. Try different ingredients or cooking style. "
                "If this persists, check your AI assistant's content filtering settings."
            )

        # Generic AI component error (must come AFTER the more specific checks above
        # so callers get the most actionable message possible).
        generic_error_patterns = [
            "sorry, i had a problem",
            "reason:",
        ]
        for pattern in generic_error_patterns:
            if pattern in response_lower:
                _LOGGER.error(
                    "AI conversation component returned an error: %s", response[:500]
                )
                raise ValueError(
                    f"The AI conversation component encountered an error. "
                    f"AI response: {response[:500]}. "
                    f"Please check your AI assistant configuration."
                )

    @staticmethod
    def _extract_json_from_text(text: str, start_char: str, end_char: str) -> str:
        """Scan *text* for a JSON value that starts with *start_char* (``[`` or ``{``).

        Returns the candidate substring if it parses as valid JSON, otherwise
        returns *text* unchanged so that the caller's ``json.loads`` can raise the
        real ``JSONDecodeError``.

        This handles the common case where the AI prepends a conversational
        sentence before the JSON (e.g. "Here are 4 recipes:\\n\\n[...]").
        """
        import json

        pos = text.find(start_char)
        if pos < 0:
            return text  # nothing to scan
        candidate = text[pos:]
        last_end = candidate.rfind(end_char)
        if last_end <= 0:
            return text
        candidate = candidate[: last_end + 1]
        try:
            json.loads(candidate)
            return candidate
        except json.JSONDecodeError:
            return text  # not valid JSON; let the caller handle the error

    async def _call_openai(
        self,
        prompt: str,
        language: str,
        validator: Optional[Callable[[str], bool]] = None,
    ) -> str:
        """Call the AI agent via Home Assistant conversation integration.

        Retries automatically on transient service errors (503 / 429 / 524 /
        overloaded / timeout) using exponential backoff with jitter (up to
        ``_MAX_RETRIES`` attempts per agent).  If the primary agent fails after
        all retries *and* a backup agent is configured, the same retry loop is
        executed against the backup agent before giving up entirely.  Non-transient
        errors on the primary agent also fall through to the backup agent (a
        different provider may succeed even when the first one has a permanent
        problem).

        Each individual call to ``conversation.async_converse`` is wrapped with
        ``asyncio.wait_for`` so it cannot hang indefinitely (which would cause
        the HTTP request from the frontend to time out with a 524 before the
        retry logic ever fires).

        Args:
            prompt: The prompt to send
            language: Home Assistant language code for the conversation agent
            validator: Optional check on the answer itself. An agent that is
                reachable and answers - but answers with something the caller
                cannot use, such as an empty ``[]`` instead of four recipes -
                has failed as surely as one that throws. Without this the first
                usable-looking text wins and the backup is never asked.

        Returns:
            AI response text
        """
        _MAX_RETRIES = 3             # each agent gets 3 attempts
        _CALL_TIMEOUT = 45          # seconds per conversation call (longer to avoid premature timeouts)
        _MAX_TIMEOUTS_PER_AGENT = 3 # let each agent use all its retries even on timeouts
        # A free tier's rate limit is a *window*, not a hiccup: Groq's 8k tokens
        # per minute meant every retry at 2/4/8 s landed inside the same window
        # and failed again. Wait as long as the provider asks (up to a minute),
        # but never longer than the caller can afford in total.
        _MAX_RETRY_WAIT = 60        # seconds of a single wait
        _RETRY_BUDGET = 75          # seconds of waiting before handing over

        # Load AI settings outside the retry loop so errors here propagate clearly.
        from .storage import async_load_ai_settings
        ai_settings = await async_load_ai_settings(self.hass)
        primary_agent_id = ai_settings.get("agent_id", "extended_openai_conversation_2")
        backup_agent_id = ai_settings.get("backup_agent_id", "").strip()

        # Pre-import intent helper for response_type checking (avoids repeated
        # imports inside the hot retry loop).
        try:
            from homeassistant.helpers import intent as intent_helper
            _IntentResponseTypeERROR = intent_helper.IntentResponseType.ERROR
        except Exception:
            _IntentResponseTypeERROR = None

        _LOGGER.info("Using configured AI agent: %s", primary_agent_id)
        if backup_agent_id:
            _LOGGER.info("Backup AI agent configured: %s", backup_agent_id)

        # Build the list of agents to try. Backup is only added when non-empty
        # and different from the primary so we don't double-attempt the same agent.
        agents_to_try = [primary_agent_id]
        if backup_agent_id and backup_agent_id != primary_agent_id:
            agents_to_try.append(backup_agent_id)

        _LOGGER.info("Calling conversation agent with prompt length: %d", len(prompt))

        last_exception: Exception | None = None

        for agent_id in agents_to_try:
            is_backup = agent_id != primary_agent_id
            agent_started = time.monotonic()
            if is_backup:
                _LOGGER.warning(
                    "Primary AI agent exhausted all retries — switching to backup agent '%s'",
                    agent_id,
                )
                self._set_status(
                    f"⚠️ Primary agent exhausted — switching to backup AI agent..."
                )

            timeout_count = 0  # consecutive timeouts on this agent

            for attempt in range(_MAX_RETRIES):
                # Emit the real step so the frontend polling sees it immediately.
                if attempt == 0 and not is_backup:
                    self._set_status(f"🤖 Sending request to AI agent (attempt 1/{_MAX_RETRIES})...")
                elif attempt == 0 and is_backup:
                    self._set_status(f"🤖 Trying backup AI agent (attempt 1/{_MAX_RETRIES})...")
                else:
                    self._set_status(f"🔄 Retrying AI agent (attempt {attempt + 1}/{_MAX_RETRIES})...")

                # --- perform the API call (with timeout) ---
                try:
                    result = await asyncio.wait_for(
                        conversation.async_converse(
                            hass=self.hass,
                            text=prompt,
                            conversation_id=None,
                            context=None,
                            language=language,
                            agent_id=agent_id,
                        ),
                        timeout=_CALL_TIMEOUT,
                    )
                except asyncio.TimeoutError:
                    timeout_count += 1
                    _LOGGER.warning(
                        "AI agent '%s' timed out after %ds (attempt %d/%d, "
                        "timeout %d/%d for this agent)",
                        agent_id, _CALL_TIMEOUT, attempt + 1, _MAX_RETRIES,
                        timeout_count, _MAX_TIMEOUTS_PER_AGENT,
                    )
                    last_exception = TimeoutError(
                        f"AI agent '{agent_id}' timed out after {_CALL_TIMEOUT}s"
                    )
                    if timeout_count >= _MAX_TIMEOUTS_PER_AGENT:
                        # This agent is consistently hanging — switch to backup
                        # immediately rather than wasting the HTTP timeout budget.
                        self._set_status(
                            f"⏱️ AI agent timed out {timeout_count} times — "
                            f"switching to backup agent..."
                        )
                        _LOGGER.warning(
                            "AI agent '%s' timed out %d times in a row — "
                            "breaking to backup agent.",
                            agent_id, timeout_count,
                        )
                        break  # exit inner retry loop → try backup agent
                    # Backoff is capped at 10s (not 30s like other transient errors)
                    # because we're already burning ~30s per timeout and need to
                    # stay within the ~100s HTTP proxy timeout window.
                    wait = min(2 ** attempt, 10) + random.uniform(0, 2)
                    self._set_status(
                        f"⏱️ AI agent timed out — waiting {wait:.0f}s before retry "
                        f"(attempt {attempt + 1}/{_MAX_RETRIES} failed)..."
                    )
                    await asyncio.sleep(wait)
                    continue
                except Exception as ex:
                    ex_str = str(ex)
                    if self._is_transient_error(ex_str):
                        # The provider's own retry-after wins when it says it;
                        # otherwise exponential backoff, capped. The jitter spreads
                        # concurrent requests so they don't all hammer the service
                        # at the same moment the window resets.
                        requested = self._retry_after_seconds(ex_str)
                        wait = (
                            requested
                            if requested is not None
                            else min(2 ** attempt, 30)
                        )
                        wait = min(wait, _MAX_RETRY_WAIT) + random.uniform(0, 2)
                        if time.monotonic() - agent_started + wait > _RETRY_BUDGET:
                            _LOGGER.warning(
                                "AI agent '%s' asks to wait %.0fs, past the %.0fs budget "
                                "this request can spend; trying the next agent instead",
                                agent_id, wait, _RETRY_BUDGET,
                            )
                            last_exception = ex
                            break
                        _LOGGER.warning(
                            "AI agent '%s' overloaded/unavailable — retrying in %.1fs "
                            "(attempt %d/%d): %s",
                            agent_id, wait, attempt + 1, _MAX_RETRIES, ex_str[:200],
                        )
                        self._set_status(
                            f"⚠️ AI overloaded — waiting {wait:.0f}s before retry "
                            f"(attempt {attempt + 1}/{_MAX_RETRIES} failed)..."
                        )
                        last_exception = ex
                        await asyncio.sleep(wait)
                        continue
                    # Non-transient exception — no point retrying the same agent,
                    # but a backup agent (different provider) may still succeed.
                    _LOGGER.error(
                        "Failed to call conversation agent '%s': %s", agent_id, ex, exc_info=True
                    )
                    last_exception = ex
                    break  # exit inner retry loop → try backup agent (if any)

                response_text = result.response.speech.get("plain", {}).get("speech", "")
                _LOGGER.debug(
                    "AI agent '%s' raw response (first 500 chars): %s",
                    agent_id,
                    response_text[:500] if response_text else "(empty)",
                )

                # ── Check for intent-level errors ──────────────────────────
                # HA's conversation component may return a result with
                # response_type == ERROR instead of raising an exception.
                # Detect this early so we can retry / fall back properly.
                is_error_response = (
                    _IntentResponseTypeERROR is not None
                    and result.response.response_type == _IntentResponseTypeERROR
                )

                if is_error_response:
                    error_speech = response_text or "(no details)"
                    if self._is_transient_error(error_speech):
                        wait = min(2 ** attempt, 30) + random.uniform(0, 2)
                        _LOGGER.warning(
                            "AI agent '%s' returned ERROR response (transient) — "
                            "retrying in %.1fs (attempt %d/%d): %s",
                            agent_id, wait, attempt + 1, _MAX_RETRIES, error_speech[:200],
                        )
                        self._set_status(
                            f"⚠️ AI agent error — waiting {wait:.0f}s before retry "
                            f"(attempt {attempt + 1}/{_MAX_RETRIES} failed)..."
                        )
                        last_exception = RuntimeError(
                            f"AI agent error response: {error_speech[:200]}"
                        )
                        await asyncio.sleep(wait)
                        continue
                    # Non-transient error response — try backup agent.
                    _LOGGER.error(
                        "AI agent '%s' returned ERROR response: %s",
                        agent_id, error_speech[:500],
                    )
                    last_exception = RuntimeError(
                        f"AI agent error response: {error_speech[:200]}"
                    )
                    break  # exit inner retry loop → try backup agent

                if not response_text:
                    _LOGGER.error(
                        "Empty response from AI agent '%s'. "
                        "The agent is reachable but returned no text. "
                        "Check the agent's configuration and API key.",
                        agent_id,
                    )
                    last_exception = ValueError(
                        f"Empty response from AI agent '{agent_id}'. "
                        f"The agent is connected but returned no text. "
                        f"Check the agent configuration and ensure it can generate text responses."
                    )
                    break  # exit inner retry loop → try backup agent

                # Check whether the response body itself signals a transient error
                # (some providers return HTTP 200 with an error payload).
                if self._is_transient_error(response_text):
                    wait = min(2 ** attempt, 30) + random.uniform(0, 2)  # capped at 30s + jitter
                    _LOGGER.warning(
                        "AI agent '%s' response contains transient error indicator — "
                        "retrying in %.1fs (attempt %d/%d): %s",
                        agent_id, wait, attempt + 1, _MAX_RETRIES, response_text[:200],
                    )
                    self._set_status(
                        f"⚠️ AI overloaded — waiting {wait:.0f}s before retry "
                        f"(attempt {attempt + 1}/{_MAX_RETRIES} failed)..."
                    )
                    last_exception = RuntimeError(
                        f"Transient error in AI response: {response_text[:200]}"
                    )
                    await asyncio.sleep(wait)
                    continue

                if validator is not None:
                    try:
                        usable = validator(response_text)
                    except Exception as ex:  # a validator must never mask the call
                        _LOGGER.warning("Answer validator raised: %s", ex)
                        usable = False
                    if not usable:
                        _LOGGER.error(
                            "AI agent '%s' answered in a form the caller cannot use "
                            "(first 300 chars: %r) - trying the next agent",
                            agent_id, response_text[:300],
                        )
                        self._set_status(
                            "⚠️ AI answered in the wrong format — trying the backup agent..."
                        )
                        last_exception = ValueError(
                            f"AI agent '{agent_id}' answered in an unusable format"
                        )
                        break  # exit inner retry loop -> try backup agent

                _LOGGER.info(
                    "Received response of length %d from agent '%s'",
                    len(response_text), agent_id,
                )
                return response_text

            # Inner retry loop exhausted for this agent — move to backup (if any).
            _LOGGER.warning(
                "AI agent '%s' still overloaded after %d retries.",
                agent_id, _MAX_RETRIES,
            )

        # Both primary (and backup, if configured) exhausted.
        agents_tried = " → ".join(agents_to_try)
        err_detail = str(last_exception)[:200] if last_exception else "unknown"
        _LOGGER.error(
            "All AI agents (%s) exhausted after %d retries each. Last error: %s",
            agents_tried, _MAX_RETRIES, last_exception,
        )
        raise RuntimeError(
            f"All AI agents ({agents_tried}) failed after "
            f"{_MAX_RETRIES} retries each. "
            f"Last error: {err_detail}. "
            f"Please try again later."
        )
    
    def _parse_suggestions(self, response: str) -> List[AIRecipeSuggestion]:
        """Parse AI response into recipe suggestions.
        
        Args:
            response: AI response text
        
        Returns:
            List of parsed suggestions
        """
        import json
        import re
        
        # Save the original response BEFORE any extraction so we can include it
        # in error messages even after the variable is reassigned.
        original_response = response

        # Check for AI error messages BEFORE the try/except block so the ValueError
        # propagates cleanly to the caller without being re-wrapped by the generic
        # except-Exception handler below.
        _LOGGER.debug(f"Raw AI response (first 500 chars): {response[:500]}")
        self._check_ai_response_for_errors(response)

        try:
            # Try to extract JSON from response
            # AI might wrap it in markdown code blocks or add extra text
            response = response.strip()
            
            # Handle markdown code blocks
            if "```json" in response:
                start = response.find("```json") + 7
                end = response.find("```", start)
                if end == -1:
                    end = len(response)
                response = response[start:end].strip()
            elif "```" in response:
                start = response.find("```") + 3
                end = response.find("```", start)
                if end == -1:
                    end = len(response)
                response = response[start:end].strip()
            
            # Try to find JSON array in the response
            json_match = re.search(r'\[\s*\{.*\}\s*\]', response, re.DOTALL)
            if json_match:
                response = json_match.group(0)
            else:
                # Fallback: scan from the first '[' for cases where the AI
                # prepends conversational text before the JSON array.
                response = self._extract_json_from_text(response, '[', ']')
            
            # Check if response is empty or too short
            if not response or len(response) < 10:
                raise ValueError(f"Response too short or empty: '{response}'")
            
            data = json.loads(response)
            
            # Validate that we got a list
            if not isinstance(data, list):
                raise ValueError(f"Expected JSON array, got {type(data).__name__}")
            
            if len(data) == 0:
                raise ValueError("AI returned empty recipe list")
            
            suggestions = []
            for i, item in enumerate(data[:4]):  # Max 4 suggestions
                if not isinstance(item, dict):
                    _LOGGER.warning(f"Skipping invalid suggestion item {i}: {item}")
                    continue
                    
                suggestion = AIRecipeSuggestion(
                    id=f"ai_recipe_{i+1}",
                    name=item.get("name", "Unnamed Recipe"),
                    description=item.get("description", ""),
                    cook_time_minutes=item.get("cook_time_minutes", 30),
                    difficulty=item.get("difficulty", "medium"),
                    main_ingredients=item.get("main_ingredients", []),
                    cuisine_type=item.get("cuisine_type"),
                    required_appliances=item.get("required_appliances", []),
                    recipe_origin=item.get("recipe_origin", "original"),
                )
                suggestions.append(suggestion)
            
            if not suggestions:
                raise ValueError("No valid recipes found in AI response")
            
            return suggestions
            
        except json.JSONDecodeError as ex:
            _LOGGER.error(
                "Failed to parse JSON from AI response. "
                "Error: %s. "
                "Original AI response (first 500 chars): %s",
                ex,
                original_response[:500],
            )
            raise ValueError(
                f"AI returned invalid JSON format. "
                f"The AI responded with: '{original_response[:500]}'. "
                f"This usually means the AI assistant returned a conversational response "
                f"instead of JSON. Check your AI agent configuration. "
                f"Error: {str(ex)}"
            )
        except Exception as ex:
            _LOGGER.error("Failed to parse AI suggestions: %s", ex, exc_info=True)
            # Include part of the response in the error for debugging
            response_preview = original_response[:500] if original_response else "(empty response)"
            raise ValueError(
                f"Could not parse AI response into recipe suggestions. "
                f"Response preview: {response_preview}... "
                f"Error: {str(ex)}"
            )

    
    def _parse_recipe_detail(
        self,
        response: str,
        suggestion: AIRecipeSuggestion,
        cut_context: Optional[Dict[str, Any]] = None,
    ) -> AIRecipeDetail:
        """Parse detailed recipe from AI response.
        
        Args:
            response: AI response text
            suggestion: The original suggestion object
        
        Returns:
            Parsed recipe detail
        """
        import json
        import re
        
        # Save the original response BEFORE any extraction for error reporting.
        original_response = response

        # Check for AI error messages BEFORE the try/except block so the ValueError
        # propagates cleanly to the caller without being re-wrapped by the generic
        # except-Exception handler below.
        _LOGGER.debug(f"Raw AI detail response (first 500 chars): {response[:500]}")
        self._check_ai_response_for_errors(response)

        try:
            # Extract JSON from response
            response = response.strip()
            
            # Handle markdown code blocks
            if "```json" in response:
                start = response.find("```json") + 7
                end = response.find("```", start)
                if end == -1:
                    end = len(response)
                response = response[start:end].strip()
            elif "```" in response:
                start = response.find("```") + 3
                end = response.find("```", start)
                if end == -1:
                    end = len(response)
                response = response[start:end].strip()
            
            # Try to find JSON object in the response
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                response = json_match.group(0)
            else:
                # Fallback: scan from the first '{' for cases where the AI
                # prepends conversational text before the JSON object.
                response = self._extract_json_from_text(response, '{', '}')
            
            # Check if response is empty or too short
            if not response or len(response) < 10:
                raise ValueError(f"Response too short or empty: '{response}'")
            
            data = json.loads(response)
            
            # Validate that we got an object
            if not isinstance(data, dict):
                raise ValueError(f"Expected JSON object, got {type(data).__name__}")
            
            # Parse cooking phases
            phases = []
            for phase_data in data.get("phases", []):
                if not isinstance(phase_data, dict):
                    continue
                # Server owns the Celsius→Fahrenheit conversion. The model's
                # temperature_f is ignored: it echoed the example's 392 °F
                # (200 °C) into a 90 °C phase, which the panel then showed
                # as "90°C (392°F)".
                try:
                    temperature_c = int(round(float(phase_data.get("temperature_c", 200))))
                except (TypeError, ValueError):
                    temperature_c = 200
                phase = CookingPhase(
                    mode=phase_data.get("mode", "oven"),
                    temperature_c=temperature_c,
                    temperature_f=celsius_to_fahrenheit(temperature_c),
                    duration_minutes=phase_data.get("duration_minutes", 30),
                    description=phase_data.get("description", ""),
                    appliance_id=str(phase_data.get("appliance_id") or ""),
                )
                phases.append(phase)
            
            # Parse step_ingredients — validate it's a list of lists aligned
            # with instructions; fall back to empty if missing or malformed.
            raw_si = data.get("step_ingredients", [])
            raw_instructions = data.get("instructions", [])
            if not isinstance(raw_instructions, list):
                raise ValueError("AI recipe instructions must be a JSON array")
            instructions_list = [str(instruction) for instruction in raw_instructions]
            step_ingredients: List[List[str]] = []
            if isinstance(raw_si, list):
                for entry in raw_si:
                    if isinstance(entry, list):
                        step_ingredients.append([str(s) for s in entry])
                    else:
                        step_ingredients.append([])
            # Pad or trim to match instruction count
            while len(step_ingredients) < len(instructions_list):
                step_ingredients.append([])
            step_ingredients = step_ingredients[:len(instructions_list)]

            # Same rule for the probe target: keep the model's Celsius,
            # derive Fahrenheit. A null target_temp_f (the observed recipe)
            # still gets its Fahrenheit from the Celsius here.
            target_temp_c = data.get("target_temp_c")
            if target_temp_c is not None:
                try:
                    target_temp_c = int(round(float(target_temp_c)))
                except (TypeError, ValueError):
                    target_temp_c = None
            target_temp_f = (
                celsius_to_fahrenheit(target_temp_c)
                if target_temp_c is not None
                else data.get("target_temp_f")
            )

            # A1: the cut's own band wins over the model's number.
            # A5: a method id the cut's files do not publish is dropped.
            doneness = None
            cut_slug = cut_context.get("slug") if cut_context else None
            band = cut_target_band(cut_context)
            if band:
                target_temp_c = band["target_temp_c"]
                target_temp_f = band["target_temp_f"]
                doneness = band.get("doneness")
            cooking_method = allowed_method(cut_context, data.get("method"))

            detail = AIRecipeDetail(
                suggestion=suggestion,
                ingredients=data.get("ingredients", []),
                instructions=instructions_list,
                tips=data.get("tips", []),
                phases=phases,
                step_ingredients=step_ingredients,
                use_probe=data.get("use_probe", False),
                target_temp_c=target_temp_c,
                target_temp_f=target_temp_f,
                doneness=doneness,
                cooking_method=cooking_method,
                cut_slug=cut_slug,
                servings=data.get("servings", 4),
                prep_time_minutes=data.get("prep_time_minutes", 0),
            )
            
            return detail
            
        except json.JSONDecodeError as ex:
            _LOGGER.error(
                "Failed to parse JSON from AI detail response. "
                "Error: %s. "
                "Original AI response (first 500 chars): %s",
                ex,
                original_response[:500],
            )
            raise ValueError(
                f"AI returned invalid JSON format for recipe details. "
                f"The AI responded with: '{original_response[:500]}'. "
                f"Check your AI agent configuration. "
                f"Error: {str(ex)}"
            )
        except Exception as ex:
            _LOGGER.error("Failed to parse recipe detail: %s", ex, exc_info=True)
            response_preview = original_response[:500] if original_response else "(empty response)"
            raise ValueError(
                f"Could not parse AI response into recipe details. "
                f"Response preview: {response_preview}... "
                f"Error: {str(ex)}"
            )

    
    @staticmethod
    def _settle_labels(detail: AIRecipeDetail, labels: List[str]) -> AIRecipeDetail:
        """Put the cook's own spelling back where the model echoed a whole label."""
        if not labels:
            return detail
        detail.ingredients = restore_labels(detail.ingredients, labels)
        detail.step_ingredients = [
            restore_labels(step, labels) for step in detail.step_ingredients
        ]
        if detail.suggestion.main_ingredients:
            detail.suggestion.main_ingredients = restore_labels(
                detail.suggestion.main_ingredients, labels
            )
        return detail

    @staticmethod
    def _recipe_problems(
        detail: AIRecipeDetail,
        appliance_info: Dict[str, Any],
        main_appliance_id: Optional[str],
        labels: List[str],
        declared_minutes: Optional[int] = None,
        named_cuts: Optional[List[Dict[str, Any]]] = None,
    ) -> List[str]:
        """Everything the parsed answer gets wrong about the request it answers.

        Arithmetic only: the appliances the cook has, the labels the cook chose,
        and whether the stated total time matches the phases the recipe itself
        lists. No judgement about cooking is made here.
        """
        problems = phase_problems(appliance_info, main_appliance_id, detail.phases)
        problems.extend(machine_prose_problems(appliance_info, detail.instructions))
        problems.extend(
            f"The ingredient list never mentions the cook's ingredient '{label}'."
            for label in absent_labels(detail.ingredients, labels)
        )
        phase_minutes = sum(
            int(getattr(phase, "duration_minutes", 0) or 0) for phase in detail.phases
        )
        total = phase_minutes + int(detail.prep_time_minutes or 0)
        if declared_minutes and total and abs(int(declared_minutes) - total) > 20:
            problems.append(
                f"The recipe states {int(declared_minutes)} minutes in total, but its "
                f"phases plus prep add up to {total} minutes. Make the stated total and "
                "the phases agree, counting every minute the cook is involved."
            )
        # The catalogue's own yardstick: a promised crust needs a dry phase.
        problems.extend(
            surface_problems(
                f"{detail.suggestion.name} {detail.suggestion.description}",
                named_cuts,
                detail.phases,
                appliance_info,
            )
        )
        return problems

    def _get_fallback_suggestions(
        self,
        ingredients: List[str],
        language: str = "en",
    ) -> List[AIRecipeSuggestion]:
        """Get fallback suggestions when AI is unavailable.
        
        Args:
            ingredients: Selected ingredients
        
        Returns:
            Basic fallback suggestions
        """
        fallback_main = {
            "en": "your ingredients",
            "sv": "dina ingredienser",
            "da": "dine ingredienser",
        }
        main_ingredient = ingredients[0] if ingredients else fallback_main.get(language, fallback_main["en"])
        display_main = main_ingredient.title() if language == "en" else main_ingredient
        templates = {
            "en": [
                (f"Simple {display_main} Bake", f"A straightforward baked {main_ingredient} dish", 45, "oven"),
                (f"{display_main} Stir-Fry", f"Quick and easy stir-fry with {main_ingredient}", 25, "stovetop"),
                (f"Air-Fried {display_main}", f"Crispy {main_ingredient} with your favorite seasonings", 30, "air_fryer"),
                (f"Slow-Cooked {display_main}", f"Tender, flavorful {main_ingredient} with minimal effort", 180, "slow_cooker"),
            ],
            "sv": [
                (f"Enkel ugnsrätt med {display_main}", f"En lättlagad ugnsrätt med {main_ingredient}", 45, "oven"),
                (f"Wok med {display_main}", f"En snabb och enkel wok med {main_ingredient}", 25, "stovetop"),
                (f"Airfryer-rätt med {display_main}", f"Krispig {main_ingredient} med valfria kryddor", 30, "air_fryer"),
                (f"Långkok med {display_main}", f"Mör och smakrik {main_ingredient} med liten arbetsinsats", 180, "slow_cooker"),
            ],
            "da": [
                (f"Enkel ovnret med {display_main}", f"En nem ovnret med {main_ingredient}", 45, "oven"),
                (f"Wokret med {display_main}", f"En hurtig og nem wokret med {main_ingredient}", 25, "stovetop"),
                (f"Airfryer-ret med {display_main}", f"Sprød {main_ingredient} med dine foretrukne krydderier", 30, "air_fryer"),
                (f"Langtidstilberedt {display_main}", f"Mør og smagfuld {main_ingredient} med minimal indsats", 180, "slow_cooker"),
            ],
        }

        selected_templates = templates.get(language, templates["en"])
        return [
            AIRecipeSuggestion(
                id=f"fallback_{index}",
                name=name,
                description=description,
                cook_time_minutes=minutes,
                difficulty="easy",
                main_ingredients=ingredients[:3],
                required_appliances=[appliance],
            )
            for index, (name, description, minutes, appliance) in enumerate(selected_templates, start=1)
        ]


def get_cooking_styles() -> List[Dict[str, str]]:
    """Get list of available cooking styles.
    
    Returns:
        List of cooking style options for UI
    """
    from .ai_recipe_data import COOKING_STYLES
    return COOKING_STYLES


def get_common_ingredients() -> Dict[str, List[Dict[str, str]]]:
    """Get common ingredients grouped by category.
    
    Returns:
        Dictionary mapping categories to ingredient lists
    """
    from .ai_recipe_data import COMMON_INGREDIENTS
    return COMMON_INGREDIENTS
