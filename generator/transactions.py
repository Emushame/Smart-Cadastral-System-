"""
Generator module for cadastral transactions.
"""

from __future__ import annotations

import random
from typing import Dict, List, Optional, Sequence

from . import config, utils

TRANSACTION_TYPES = [
    "Sale",
    "Mortgage",
    "Inheritance",
    "Gift",
    "Lease",
    "Refinance",
]
PAYMENT_METHODS = [
    "Cash",
    "Bank Transfer",
    "Mortgage",
    "Check",
    "Mobile Money",
]


def _coerce_rng(rng: Optional[random.Random]) -> random.Random:
    return rng if rng is not None else utils.get_rng()


def _choose_buyer(owner_ids: Sequence[str], seller_id: str, rng: random.Random) -> str:
    if len(owner_ids) < 2:
        raise ValueError("owner_ids must contain at least two distinct owners")

    buyer_id = seller_id
    while buyer_id == seller_id:
        buyer_id = rng.choice(owner_ids)
    return buyer_id


def _transaction_amount(parcel_value: float, transaction_type: str, rng: random.Random) -> float:
    if transaction_type == "Sale":
        multiplier = rng.uniform(0.95, 1.25)
    elif transaction_type == "Mortgage":
        multiplier = rng.uniform(0.35, 0.65)
    elif transaction_type == "Inheritance":
        multiplier = rng.uniform(0.20, 0.55)
    elif transaction_type == "Gift":
        multiplier = rng.uniform(0.05, 0.25)
    elif transaction_type == "Lease":
        multiplier = rng.uniform(0.01, 0.03)
    else:  # Refinance
        multiplier = rng.uniform(0.40, 0.80)

    return round(parcel_value * multiplier, 2)


def generate_transaction_record(
    index: int,
    parcel: Dict[str, object],
    owner_ids: Sequence[str],
    rng: Optional[random.Random] = None,
) -> Dict[str, object]:
    """Generate a single transaction record."""
    rng = _coerce_rng(rng)
    transaction_type = rng.choice(TRANSACTION_TYPES)
    seller_id = str(parcel["Owner_ID"])
    buyer_id = _choose_buyer(owner_ids, seller_id, rng)
    parcel_value = float(parcel.get("Cadastral_Value", 0.0))
    amount = _transaction_amount(parcel_value, transaction_type, rng)
    area_m2 = float(parcel.get("Area_m2", 1.0))
    transaction_date = utils.generate_transaction_date(rng=rng)

    sale_price_per_m2 = round(amount / area_m2, 2) if area_m2 > 0 else 0.0
    notary_fee = round(amount * rng.uniform(0.015, 0.035), 2)
    agency_fee = round(amount * rng.uniform(0.01, 0.03), 2)

    return {
        "Transaction_ID": utils.generate_transaction_id(index),
        "Parcel_ID": parcel["Parcel_ID"],
        "Seller_ID": seller_id,
        "Buyer_ID": buyer_id,
        "Transaction_Date": transaction_date,
        "Transaction_Type": transaction_type,
        "Payment_Method": rng.choice(PAYMENT_METHODS),
        "Transaction_Amount": amount,
        "Sale_Price_per_m2": sale_price_per_m2,
        "Notary_Fee": notary_fee,
        "Agency_Fee": agency_fee,
        "Parcel_Area_m2": area_m2,
        "Parcel_Cadastral_Value": parcel_value,
    }


def generate_transactions(
    count: int,
    parcels: Sequence[Dict[str, object]],
    owner_ids: Optional[Sequence[str]] = None,
    rng: Optional[random.Random] = None,
) -> List[Dict[str, object]]:
    """Generate a list of transaction records for a parcel inventory."""
    rng = _coerce_rng(rng)

    if not parcels:
        raise ValueError("parcels must contain at least one parcel record")

    if owner_ids is None:
        owner_ids = [parcel["Owner_ID"] for parcel in parcels]

    if len(owner_ids) < 2:
        raise ValueError("owner_ids must contain at least two owner identifiers")

    return [
        generate_transaction_record(i + 1, parcels[i % len(parcels)], owner_ids, rng)
        for i in range(count)
    ]


def generate_transactions_dataframe(
    count: int,
    parcels: Sequence[Dict[str, object]],
    owner_ids: Optional[Sequence[str]] = None,
    rng: Optional[random.Random] = None,
):
    """Generate transaction records as a pandas DataFrame when pandas is available."""
    try:
        import pandas as pd
    except ImportError:  # pragma: no cover
        raise RuntimeError("pandas is required to create a DataFrame")

    records = generate_transactions(count, parcels, owner_ids, rng)
    return pd.DataFrame(records)
