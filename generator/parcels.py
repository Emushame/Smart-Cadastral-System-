"""
Generator module for cadastral parcels.
"""

from __future__ import annotations

import random
from typing import Dict, List, Optional, Sequence, Tuple

from . import config, utils

PARCEL_STATUSES = ["Active", "Inactive", "Pending", "Archived"]
STREET_PREFIXES = ["Rue", "Avenue", "Boulevard", "Route", "Impasse"]
STREET_SUFFIXES = ["du Marché", "des Étoiles", "de la Paix", "des Mines", "du Lac", "de la République"]


def _coerce_rng(rng: Optional[random.Random]) -> random.Random:
    return rng if rng is not None else utils.get_rng()


def _choose_commune_and_neighborhood(rng: Optional[random.Random] = None) -> Tuple[str, str]:
    rng = _coerce_rng(rng)
    commune = rng.choice(config.COMMUNES)
    neighborhood = rng.choice(config.NEIGHBORHOODS[commune])
    return commune, neighborhood


def generate_parcel_area(land_use: str, rng: Optional[random.Random] = None) -> float:
    """Generate a realistic parcel surface area in square meters."""
    rng = _coerce_rng(rng)

    if land_use == "Agricultural":
        base_area = rng.uniform(1500.0, 10000.0)
    elif land_use == "Industrial":
        base_area = rng.uniform(800.0, 5000.0)
    elif land_use == "Commercial":
        base_area = rng.uniform(300.0, 2500.0)
    elif land_use == "Mixed":
        base_area = rng.uniform(400.0, 3000.0)
    else:
        base_area = rng.uniform(200.0, 1800.0)

    variation = rng.uniform(0.9, 1.2)
    return round(base_area * variation, 2)


def generate_parcel_address(neighborhood: str, rng: Optional[random.Random] = None) -> str:
    rng = _coerce_rng(rng)
    prefix = rng.choice(STREET_PREFIXES)
    suffix = rng.choice(STREET_SUFFIXES)
    number = rng.randint(1, 999)
    return f"{number} {prefix} {suffix}, {neighborhood}"


def generate_parcel_record(
    index: int,
    owner_id: str,
    rng: Optional[random.Random] = None,
) -> Dict[str, object]:
    """Generate a single parcel record."""
    rng = _coerce_rng(rng)
    commune, neighborhood = _choose_commune_and_neighborhood(rng)
    land_use = rng.choice(config.LAND_USE)
    zoning = rng.choice(config.ZONING)
    road_type = rng.choice(config.ROAD_TYPES)
    soil_type = rng.choice(config.SOIL_TYPES)
    construction_quality = rng.choice(config.CONSTRUCTION_QUALITY)
    security_level = rng.choice(config.SECURITY_LEVEL)
    population_density = rng.choice(config.POPULATION_DENSITY)
    area_m2 = generate_parcel_area(land_use, rng)
    latitude, longitude = utils.generate_coordinate(
        config.CITY_CENTER_LAT,
        config.CITY_CENTER_LON,
        max_radius_m=5000.0,
        rng=rng,
    )
    cadastral_value = utils.calculate_cadastral_value(
        area_m2,
        neighborhood,
        zoning,
        road_type,
        land_use,
        rng=rng,
    )
    return {
        "Parcel_ID": utils.generate_parcel_id(index),
        "Owner_ID": owner_id,
        "Commune": commune,
        "Neighborhood": neighborhood,
        "Address": generate_parcel_address(neighborhood, rng),
        "Latitude": round(latitude, 6),
        "Longitude": round(longitude, 6),
        "Area_m2": area_m2,
        "Land_Use": land_use,
        "Zoning": zoning,
        "Road_Type": road_type,
        "Soil_Type": soil_type,
        "Construction_Quality": construction_quality,
        "Security_Level": security_level,
        "Population_Density": population_density,
        "Cadastral_Value": cadastral_value,
        "Parcel_Status": rng.choice(PARCEL_STATUSES),
        "Registration_Date": utils.generate_transaction_date(rng=rng),
    }


def generate_parcels(
    count: int,
    owner_ids: Optional[Sequence[str]] = None,
    rng: Optional[random.Random] = None,
) -> List[Dict[str, object]]:
    """Generate a list of parcel records and assign owners."""
    rng = _coerce_rng(rng)

    if owner_ids is None:
        owner_ids = [utils.generate_owner_id(i + 1) for i in range(count)]

    if len(owner_ids) == 0:
        raise ValueError("owner_ids must contain at least one owner")

    return [
        generate_parcel_record(i + 1, owner_ids[i % len(owner_ids)], rng)
        for i in range(count)
    ]


def generate_parcels_dataframe(
    count: int,
    owner_ids: Optional[Sequence[str]] = None,
    rng: Optional[random.Random] = None,
):
    """Generate parcel records as a pandas DataFrame when pandas is available."""
    try:
        import pandas as pd
    except ImportError:  # pragma: no cover
        raise RuntimeError("pandas is required to create a DataFrame")

    records = generate_parcels(count, owner_ids, rng)
    return pd.DataFrame(records)
