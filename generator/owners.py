"""
Generator module for cadastral owners.
"""

from __future__ import annotations

import random
from datetime import date
from typing import Dict, Iterable, List, Optional, Sequence

from . import config, utils

try:
    from faker import Faker
except ImportError:  # pragma: no cover
    Faker = None

OWNER_GENDERS = ["Male", "Female", "Other"]
OWNER_OCCUPATIONS = [
    "Miner",
    "Trader",
    "Engineer",
    "Teacher",
    "Doctor",
    "Civil Servant",
    "Farmer",
    "Entrepreneur",
    "Consultant",
    "Retired",
    "Accountant",
    "Technician",
    "Lawyer",
    "Architect",
    "Business Owner",
]
OWNER_FIRST_NAMES = [
    "Jean",
    "Marie",
    "Alex",
    "Luc",
    "Joseph",
    "Claire",
    "Eric",
    "Grace",
    "Benjamin",
    "Aline",
    "Paul",
    "Sandra",
    "David",
    "Nathalie",
    "Samuel",
]
OWNER_LAST_NAMES = [
    "Kabila",
    "Mwamba",
    "Kabongo",
    "Mushame",
    "Lukasa",
    "Katembo",
    "Ngoyi",
    "Makala",
    "Kalombo",
    "Nkulu",
    "Banza",
    "Mwana",
    "Mutombo",
    "Kasongo",
    "Chikaya",
]

if Faker is not None:
    _FAKER = Faker()
    _FAKER.seed_instance(config.RANDOM_SEED)
else:
    _FAKER = None


def _coerce_rng(rng: Optional[random.Random]) -> random.Random:
    return rng if rng is not None else utils.get_rng()


def generate_owner_name(rng: Optional[random.Random] = None) -> str:
    """Generate a realistic owner name."""
    rng = _coerce_rng(rng)

    if _FAKER is not None:
        return _FAKER.name()

    first_name = rng.choice(OWNER_FIRST_NAMES)
    last_name = rng.choice(OWNER_LAST_NAMES)
    return f"{first_name} {last_name}"


def generate_owner_email(name: str, rng: Optional[random.Random] = None) -> str:
    """Create a synthetic email address from a name."""
    rng = _coerce_rng(rng)
    slug = "".join(ch.lower() for ch in name if ch.isalnum())
    suffix = rng.choice(["@example.com", "@mail.com", "@cadastral.cd"])
    return f"{slug}{rng.randint(1, 999)}{suffix}"


def generate_owner_phone(rng: Optional[random.Random] = None) -> str:
    """Generate a synthetic Congolese phone number."""
    rng = _coerce_rng(rng)
    prefix = rng.choice(["97", "99", "89", "84", "81"])
    blocks = [rng.randint(100, 999), rng.randint(10, 99), rng.randint(10, 99)]
    return f"+243 {prefix} {blocks[0]} {blocks[1]} {blocks[2]}"


def generate_owner_occupation(rng: Optional[random.Random] = None) -> str:
    """Choose a synthetic occupation for the owner."""
    rng = _coerce_rng(rng)
    return rng.choice(OWNER_OCCUPATIONS)


def generate_owner_gender(rng: Optional[random.Random] = None) -> str:
    """Choose a gender label for the owner."""
    rng = _coerce_rng(rng)
    return rng.choice(OWNER_GENDERS)


def generate_owner_record(
    index: int,
    rng: Optional[random.Random] = None,
) -> Dict[str, object]:
    """Generate a single owner record."""
    rng = _coerce_rng(rng)
    name = generate_owner_name(rng)
    owner_id = utils.generate_owner_id(index)

    return {
        "Owner_ID": owner_id,
        "Owner_Name": name,
        "Gender": generate_owner_gender(rng),
        "Occupation": generate_owner_occupation(rng),
        "Email": generate_owner_email(name, rng),
        "Phone": generate_owner_phone(rng),
        "Registration_Date": utils.generate_transaction_date(rng=rng),
    }


def generate_owners(
    count: int,
    rng: Optional[random.Random] = None,
) -> List[Dict[str, object]]:
    """Generate a list of owner records."""
    rng = _coerce_rng(rng)
    return [generate_owner_record(i + 1, rng) for i in range(count)]


def generate_owners_dataframe(
    count: int,
    rng: Optional[random.Random] = None,
):
    """Generate owner records as a pandas DataFrame when pandas is available."""
    try:
        import pandas as pd
    except ImportError:  # pragma: no cover
        raise RuntimeError("pandas is required to create a DataFrame")

    records = generate_owners(count, rng)
    return pd.DataFrame(records)
