"""
Package entrypoint for generating cadastral datasets.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence

from . import config, utils
from .owners import generate_owners
from .parcels import generate_parcels
from .transactions import generate_transactions
from .buildings import generate_buildings

DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parents[1] / "data" / "processed"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate synthetic cadastral datasets.")
    parser.add_argument(
        "--output-dir",
        default=str(DEFAULT_OUTPUT_DIR),
        help="Directory where generated CSV files will be written.",
    )
    parser.add_argument(
        "--entities",
        nargs="+",
        choices=["owners", "parcels", "buildings", "transactions"],
        default=["owners", "parcels", "buildings", "transactions"],
        help="Entities to generate.",
    )
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Do not save generated records to CSV files.",
    )
    return parser.parse_args()


def _save_records_to_csv(records: List[Dict[str, object]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    try:
        import pandas as pd

        pd.DataFrame(records).to_csv(path, index=False, encoding="utf-8")
    except ImportError:
        with path.open("w", newline="", encoding="utf-8") as csv_file:
            if not records:
                return
            writer = csv.DictWriter(csv_file, fieldnames=list(records[0].keys()))
            writer.writeheader()
            writer.writerows(records)


def _generate_data(entities: Sequence[str]) -> Dict[str, List[Dict[str, object]]]:
    utils.set_seed(config.RANDOM_SEED)

    results: Dict[str, List[Dict[str, object]]] = {}
    owners = []
    owner_ids = []
    parcels = []

    if "owners" in entities:
        owners = generate_owners(config.NUMBER_OF_OWNERS)
        owner_ids = [owner["Owner_ID"] for owner in owners]
        results["owners"] = owners

    if "parcels" in entities:
        if not owner_ids:
            owner_ids = [utils.generate_owner_id(i + 1) for i in range(config.NUMBER_OF_PARCELS)]
        parcels = generate_parcels(config.NUMBER_OF_PARCELS, owner_ids)
        results["parcels"] = parcels

    if "buildings" in entities:
        if not parcels:
            if not owner_ids:
                owner_ids = [utils.generate_owner_id(i + 1) for i in range(config.NUMBER_OF_PARCELS)]
            parcels = generate_parcels(config.NUMBER_OF_PARCELS, owner_ids)
        buildings = generate_buildings(config.NUMBER_OF_BUILDINGS, parcels)
        results["buildings"] = buildings

    if "transactions" in entities:
        if not parcels:
            if not owner_ids:
                owner_ids = [utils.generate_owner_id(i + 1) for i in range(config.NUMBER_OF_PARCELS)]
            parcels = generate_parcels(config.NUMBER_OF_PARCELS, owner_ids)
        transactions = generate_transactions(config.NUMBER_OF_TRANSACTIONS, parcels, owner_ids)
        results["transactions"] = transactions

    return results


def main(args: Optional[argparse.Namespace] = None) -> None:
    """Run the generation pipeline for selected cadastral entities."""
    if args is None:
        args = parse_args()

    entities = args.entities
    output_dir = Path(args.output_dir)
    save_output = not args.no_save

    generated = _generate_data(entities)

    for name, records in generated.items():
        print(f"Generated {len(records):,} {name}")
        if save_output:
            file_name = f"{name}.csv"
            path = output_dir / file_name
            _save_records_to_csv(records, path)
            print(f"Saved {name} to {path}")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
