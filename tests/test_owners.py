import random

from generator import owners, utils


def test_generate_owner_record_has_required_fields() -> None:
    rng = utils.get_rng(123)
    record = owners.generate_owner_record(1, rng)

    assert record["Owner_ID"] == "OWN-000001"
    assert record["Owner_Name"]
    assert record["Email"].startswith(record["Owner_Name"].split()[0].lower()) or "@" in record["Email"]
    assert record["Phone"].startswith("+243")
    assert record["Registration_Date"].year >= utils.config.START_YEAR


def test_generate_owners_count() -> None:
    rng = utils.get_rng(42)
    records = owners.generate_owners(5, rng)
    assert len(records) == 5
    assert records[0]["Owner_ID"] == "OWN-000001"
    assert records[-1]["Owner_ID"] == "OWN-000005"


def test_generate_owners_dataframe() -> None:
    try:
        import pandas as pd
    except ImportError:
        return

    df = owners.generate_owners_dataframe(3, utils.get_rng(7))
    assert df.shape[0] == 3
    assert "Owner_ID" in df.columns
