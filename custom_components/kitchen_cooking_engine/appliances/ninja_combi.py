"""Ninja Combi SFP700EU appliance class.

The Ninja Combi is a multi-function oven for the EU/UK market.
Based on the SFP700 Series manuals and research/APPLIANCE_DATA_ninja_combi.md.

Last Updated: 02 Jan 2027, 10:45 CET
Last Change: Fixed to the 12 EU/UK functions, two levels, pan water and Crisper Tray
"""

from typing import List, Optional

from . import KitchenAppliance, CookingFeature, FeatureType, ApplianceDeviceControl
from ..features.catalog import FEATURE_CATALOG


class NinjaCombi(KitchenAppliance):
    """Ninja Combi SFP700EU multi-function oven.

    Supports the 12 EU/UK functions:
    - Combi Cooker side: Combi Meals, Combi Crisp, Combi Bake, Steam, Rice/Pasta, Prove
    - Air Fry / Hob side: Grill, Air Fry, Bake, Reheat, Slow Cook, Sear/Sauté

    There are only two levels:
    - Level 1: Combi Cooker Pan (bottom)
    - Level 2: Bake Tray (top)
    Water goes in the Combi Cooker Pan. There is no separate water tank.
    """

    def __init__(
        self,
        name: str = "Ninja Combi",
        device_control: Optional[ApplianceDeviceControl] = None,
        feature_types: Optional[dict[str, str]] = None
    ):
        """Initialize Ninja Combi appliance.

        Args:
            name: Display name for the appliance
            device_control: Optional device control for power/start
            feature_types: Optional dict mapping feature names to types (standard/modified/special)
                          If not provided, uses Ninja Combi defaults
        """
        # Default Ninja Combi feature implementations
        default_features = {
            # Combi Cooker functions
            "combi_meal": FeatureType.SPECIAL,      # Combi Meals
            "combi_crisp": FeatureType.SPECIAL,     # Combi Crisp
            "combi_bake": FeatureType.SPECIAL,      # Combi Bake
            "steam": FeatureType.STANDARD,          # Steam, water in the Combi Cooker Pan
            "rice_pasta": FeatureType.MODIFIED,     # Rice/Pasta, automatic
            "prove": FeatureType.STANDARD,          # Prove, 20-35°C

            # Air Fry / Hob functions
            "grill": FeatureType.MODIFIED,          # Grill, Bake Tray Level 2
            "air_fry": FeatureType.STANDARD,        # Air Fry, Crisper Tray in pan Level 1
            "bake": FeatureType.STANDARD,           # Bake, 120-210°C
            "reheat": FeatureType.MODIFIED,         # Reheat
            "slow_cook": FeatureType.MODIFIED,      # Slow Cook, Hi/Lo, door closed
            "sear": FeatureType.MODIFIED,           # Sear/Sauté, Level 1, door open at all times
        }

        # Allow user override of feature types via config
        if feature_types:
            for feat, ftype in feature_types.items():
                # Convert string to FeatureType enum
                if ftype == "standard":
                    default_features[feat] = FeatureType.STANDARD
                elif ftype == "modified":
                    default_features[feat] = FeatureType.MODIFIED
                elif ftype == "special":
                    default_features[feat] = FeatureType.SPECIAL
                else:
                    default_features[feat] = FeatureType.STANDARD  # default

        super().__init__()

        # Set appliance properties
        self.appliance_id = f"ninja_combi_{name.lower().replace(' ', '_')}"
        self.name = name
        self.appliance_type = "ninja_combi"
        self.device_control = device_control

        # Store feature types for querying
        self._feature_types = default_features

        # Build features dict from catalog
        self.features = {}
        for feature_name, feature_type in default_features.items():
            if feature_name in FEATURE_CATALOG:
                feature = FEATURE_CATALOG[feature_name]
                self.features[feature_name] = feature

    def get_supported_features(self) -> List[CookingFeature]:
        """Return list of cooking features this appliance supports.

        Returns:
            List of CookingFeature objects supported by this appliance
        """
        return list(self.features.values())

    def get_feature_type(self, feature_name: str) -> FeatureType:
        """Get the implementation type for a specific feature.

        Args:
            feature_name: Name of the feature

        Returns:
            FeatureType indicating how this appliance implements the feature
        """
        return self._feature_types.get(feature_name, FeatureType.STANDARD)

    def get_recipes(self) -> List:
        """Get Ninja Combi-specific recipes.

        Returns:
            List of recipes (imported from ninja_combi_data.py)
        """
        try:
            from ..ninja_combi_data import NINJA_COMBI_RECIPES
            return NINJA_COMBI_RECIPES
        except ImportError:
            return []

    def get_capabilities(self) -> dict:
        """Get Ninja Combi capabilities.

        Returns:
            Dictionary of capability information
        """
        return {
            "model": "SFP700EU",
            "manufacturer": "Ninja",
            "max_temperature_c": 240,
            "min_temperature_c": 20,
            "rack_positions": 2,
            "levels": ["Level 1 (Combi Cooker Pan)", "Level 2 (Bake Tray)"],
            "has_water_tank": False,
            "water_location": "Combi Cooker Pan",
            "has_crisper_tray": True,
            "has_steamer_tray": False,
            "has_drip_tray": False,
            "multi_phase_cooking": False,
            "simultaneous_trays": 2,
            "cooking_modes": 12,
            "compatible_with_meater": None,  # UNKNOWN: manuals do not state probe compatibility
            "features": {
                "functions": [
                    "combi_meal",
                    "combi_crisp",
                    "combi_bake",
                    "steam",
                    "rice_pasta",
                    "prove",
                    "grill",
                    "air_fry",
                    "bake",
                    "reheat",
                    "slow_cook",
                    "sear",
                ],
                "combi_modes": ["combi_meal", "combi_crisp", "combi_bake"],
            },
        }
