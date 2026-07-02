"""
Generator module for cadastral buildings.
"""

from __future__ import annotations

import random
from typing import Dict, List, Optional, Sequence

from . import config, utils

BUILDING_TYPES = [
    "Residential",
    "Commercial",
    "Industrial",
    "Mixed-use",
    "Public",
]
CONSTRUCTION_MATERIALS = [
    "Concrete",
    "Brick",
    "Wood",
    "Metal",
    "Mixed",
]
ROOF_TYPES = [
    "Metal",
    "Tile",
    "Concrete",
    "Asphalt",
]
HEATING_TYPES = [
    "None",
    "Electric",
    "Gas",
    "Solar",
]
BUILDING_QUALITIES = [
    "Low",
    "Medium",
    "Good",
    "Excellent",
]


def _coerce_rng(rng: Optional[random.Random]) -> random.Random:
    return rng if rng is not None else utils.get_rng()


def _building_type_from_land_use(land_use: str, rng: random.Random) -> str:
    mapping = {
        "Residential": ["Residential", "Mixed-use"],
        "Commercial": ["Commercial", "Mixed-use"],
        "Industrial": ["Industrial", "Mixed-use"],
        "Agricultural": ["Public", "Residential"],
        "Mixed": ["Mixed-use", "Residential", "Commercial"],
    }
    return rng.choice(mapping.get(land_use, BUILDING_TYPES))


def generate_building_area(parcel_area: float, rng: Optional[random.Random] = None) -> float:
    """Generate a realistic building area from a parcel area."""
    rng = _coerce_rng(rng)
    if parcel_area <= 0:
        return 0.0

    min_ratio = 0.12
    max_ratio = 0.75 if parcel_area > 1000 else 0.6
    built_area = parcel_area * rng.uniform(min_ratio, max_ratio)
    return round(max(10.0, min(built_area, parcel_area * 0.9)), 2)


def generate_construction_year(rng: Optional[random.Random] = None) -> int:
    rng = _coerce_rng(rng)
    return int(rng.triangular(1980, config.END_YEAR, config.END_YEAR))


def generate_last_renovation_year(construction_year: int, rng: Optional[random.Random] = None) -> int:
    rng = _coerce_rng(rng)
    if construction_year >= config.END_YEAR:
        return construction_year

    return rng.randint(construction_year, config.END_YEAR)


def generate_building_record(
    index: int,
    parcel: Dict[str, object],
    rng: Optional[random.Random] = None,
) -> Dict[str, object]:
    """Generate a single building record."""
    rng = _coerce_rng(rng)
    parcel_area = float(parcel.get("Area_m2", 0.0))
    land_use = str(parcel.get("Land_Use", "Residential"))
    building_type = _building_type_from_land_use(land_use, rng)
    built_area = generate_building_area(parcel_area, rng)
    construction_year = generate_construction_year(rng)
    renovation_year = generate_last_renovation_year(construction_year, rng)
    floors = rng.randint(1, 5)
    rooms = rng.randint(1, max(1, min(12, int(built_area // 20))))
    quality = rng.choice(BUILDING_QUALITIES)
    material = rng.choice(CONSTRUCTION_MATERIALS)
    roof = rng.choice(ROOF_TYPES)
    heating = rng.choice(HEATING_TYPES)
    price_base = utils.config.PRICE_PER_M2.get(str(parcel.get("Neighborhood")), 200000)
    quality_factor = {
        "Low": 0.8,
        "Medium": 1.0,
        "Good": 1.2,
        "Excellent": 1.4,
    }.get(quality, 1.0)
    material_factor = {
        "Concrete": 1.2,
        "Brick": 1.1,
        "Wood": 0.85,
        "Metal": 1.0,
        "Mixed": 1.05,
    }.get(material, 1.0)
    estimated_value = round(built_area * price_base * quality_factor * material_factor * rng.uniform(0.95, 1.1), 2)

    return {
        "Building_ID": utils.format_id("BUILD", index, width=7),
        "Parcel_ID": parcel.get("Parcel_ID"),
        "Owner_ID": parcel.get("Owner_ID"),
        "Building_Type": building_type,
        "Construction_Material": material,
        "Roof_Type": roof,
        "Heating_Type": heating,
        "Number_of_Floors": floors,
        "Number_of_Rooms": rooms,
        "Built_Area_m2": built_area,
        "Construction_Year": construction_year,
        "Last_Renovation_Year": renovation_year,
        "Quality": quality,
        "Security_Level": parcel.get("Security_Level"),
        "Estimated_Value": estimated_value,
    }


def generate_buildings(
    count: int,
    parcels: Sequence[Dict[str, object]],
    rng: Optional[random.Random] = None,
) -> List[Dict[str, object]]:
    """Generate a list of building records based on parcels."""
    rng = _coerce_rng(rng)

    if not parcels:
        raise ValueError("parcels must contain at least one parcel record")

    return [
        generate_building_record(i + 1, rng.choice(parcels), rng)
        for i in range(count)
    ]


def generate_buildings_dataframe(
    count: int,
    parcels: Sequence[Dict[str, object]],
    rng: Optional[random.Random] = None,
):
    """Generate building records as a pandas DataFrame when pandas is available."""
    try:
        import pandas as pd
    except ImportError:  # pragma: no cover
        raise RuntimeError("pandas is required to create a DataFrame")

    records = generate_buildings(count, parcels, rng)
    return pd.DataFrame(records)
