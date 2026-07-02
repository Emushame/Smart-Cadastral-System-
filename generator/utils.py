"""
Smart Cadastral System
Generator utility helpers.
"""

from __future__ import annotations

import math
import random
from datetime import date, timedelta
from typing import List, Optional, Sequence, Tuple

from . import config

__all__ = [
    "set_seed",
    "get_rng",
    "generate_coordinate",
    "generate_coordinates_around_city",
    "haversine_distance",
    "format_id",
    "generate_parcel_id",
    "generate_owner_id",
    "generate_transaction_id",
    "calculate_cadastral_value",
    "generate_transaction_date",
    "generate_transaction_dates",
    "random_choice",
    "random_float",
]

_RNG = random.Random(config.RANDOM_SEED)

EARTH_RADIUS_KM = 6371.0088


def set_seed(seed: Optional[int] = None) -> None:
    """Seed the module RNG for reproducible generation."""
    if seed is None:
        seed = config.RANDOM_SEED

    _RNG.seed(seed)


def set_seed(seed: Optional[int] = None) -> None:
    """Seed the module RNG for reproducible generation."""
    if seed is None:
        seed = config.RANDOM_SEED

    _RNG.seed(seed)


def get_rng(seed: Optional[int] = None) -> random.Random:
    """Return a random.Random instance seeded from the module configuration."""
    if seed is None:
        seed = config.RANDOM_SEED
    return random.Random(seed)


def _coerce_rng(rng: Optional[random.Random]) -> random.Random:
    return rng if rng is not None else _RNG


def generate_coordinate(
    latitude: float,
    longitude: float,
    max_radius_m: float = 3000.0,
    rng: Optional[random.Random] = None,
) -> Tuple[float, float]:
    """Generate a realistic GPS coordinate around a reference point.

    The point is sampled uniformly within a circle centered on the reference
    latitude/longitude.
    """
    rng = _coerce_rng(rng)
    distance_m = rng.uniform(0, max_radius_m)
    bearing = rng.uniform(0, 2 * math.pi)

    delta_lat = (distance_m / 111_000.0) * math.cos(bearing)
    delta_lon = (distance_m / (111_320.0 * math.cos(math.radians(latitude)))) * math.sin(bearing)

    return latitude + delta_lat, longitude + delta_lon


def generate_coordinates_around_city(
    count: int = 1,
    radius_km: float = 5.0,
    center_lat: Optional[float] = None,
    center_lon: Optional[float] = None,
    rng: Optional[random.Random] = None,
) -> List[Tuple[float, float]]:
    """Generate a list of GPS coordinates around the city center."""
    if center_lat is None:
        center_lat = config.CITY_CENTER_LAT
    if center_lon is None:
        center_lon = config.CITY_CENTER_LON

    rng = _coerce_rng(rng)
    max_radius_m = radius_km * 1000.0

    return [generate_coordinate(center_lat, center_lon, max_radius_m, rng) for _ in range(count)]


def haversine_distance(
    lat1: float,
    lon1: float,
    lat2: float,
    lon2: float,
    unit: str = "km",
) -> float:
    """Compute the great-circle distance between two geographic coordinates."""
    lat1_r = math.radians(lat1)
    lon1_r = math.radians(lon1)
    lat2_r = math.radians(lat2)
    lon2_r = math.radians(lon2)

    delta_lat = lat2_r - lat1_r
    delta_lon = lon2_r - lon1_r

    a = math.sin(delta_lat / 2.0) ** 2 + math.cos(lat1_r) * math.cos(lat2_r) * math.sin(delta_lon / 2.0) ** 2
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    distance_km = EARTH_RADIUS_KM * c

    if unit == "km":
        return distance_km
    if unit == "m":
        return distance_km * 1000.0
    if unit == "miles":
        return distance_km * 0.621371

    raise ValueError("Unsupported distance unit. Use 'km', 'm', or 'miles'.")


def format_id(prefix: str, number: int, width: int = 6, separator: str = "-") -> str:
    """Format a numeric identifier with a fixed-width zero-padded string."""
    return f"{prefix}{separator}{number:0{width}d}"


def generate_parcel_id(number: int, width: int = 7) -> str:
    """Generate a cadastral parcel identifier."""
    return format_id("PARC", number, width)


def generate_owner_id(number: int, width: int = 6) -> str:
    """Generate an owner identifier."""
    return format_id("OWN", number, width)


def generate_transaction_id(number: int, width: int = 8) -> str:
    """Generate a transaction identifier."""
    return format_id("TRAN", number, width)


def random_choice(options: Sequence, rng: Optional[random.Random] = None):
    """Choose a random element from a sequence."""
    rng = _coerce_rng(rng)
    return rng.choice(options)


def random_float(min_value: float, max_value: float, rng: Optional[random.Random] = None) -> float:
    """Generate a reproducible random float in a closed interval."""
    rng = _coerce_rng(rng)
    return rng.uniform(min_value, max_value)


def calculate_cadastral_value(
    area_m2: float,
    neighborhood: str,
    zoning: str,
    road_type: str,
    land_use: str,
    noise: bool = True,
    rng: Optional[random.Random] = None,
) -> float:
    """Calculate the cadastral value of a parcel using coefficients and local pricing."""
    rng = _coerce_rng(rng)
    base_price = config.PRICE_PER_M2.get(neighborhood, sum(config.PRICE_PER_M2.values()) / len(config.PRICE_PER_M2))
    zone_coef = config.ZONE_COEFFICIENT.get(zoning, 1.0)
    road_coef = config.ROAD_COEFFICIENT.get(road_type, 1.0)
    land_use_coef = config.LAND_USE_COEFFICIENT.get(land_use, 1.0)
    noise_factor = rng.uniform(config.NOISE_MIN, config.NOISE_MAX) if noise else 1.0

    value = area_m2 * base_price * zone_coef * road_coef * land_use_coef * noise_factor
    return round(value, 2)


def generate_transaction_date(
    start_year: Optional[int] = None,
    end_year: Optional[int] = None,
    rng: Optional[random.Random] = None,
) -> date:
    """Generate a random transaction date between two years, inclusive."""
    if start_year is None:
        start_year = config.START_YEAR
    if end_year is None:
        end_year = config.END_YEAR

    rng = _coerce_rng(rng)
    start_date = date(start_year, 1, 1)
    end_date = date(end_year, 12, 31)
    days_range = (end_date - start_date).days
    offset_days = rng.randint(0, days_range)
    return start_date + timedelta(days=offset_days)


def generate_transaction_dates(
    count: int,
    start_year: Optional[int] = None,
    end_year: Optional[int] = None,
    rng: Optional[random.Random] = None,
) -> List[date]:
    """Generate multiple random transaction dates."""
    rng = _coerce_rng(rng)
    return [generate_transaction_date(start_year, end_year, rng) for _ in range(count)]
