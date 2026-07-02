from generator import transactions, utils


def test_generate_transaction_record_fields() -> None:
    rng = utils.get_rng(123)
    parcel = {
        "Parcel_ID": "PARC-0000001",
        "Owner_ID": "OWN-000001",
        "Cadastral_Value": 1000000.0,
        "Area_m2": 500.0,
    }
    owner_ids = ["OWN-000001", "OWN-000002"]
    record = transactions.generate_transaction_record(1, parcel, owner_ids, rng)

    assert record["Transaction_ID"] == "TRAN-00000001"
    assert record["Parcel_ID"] == parcel["Parcel_ID"]
    assert record["Seller_ID"] == "OWN-000001"
    assert record["Buyer_ID"] == "OWN-000002"
    assert record["Transaction_Amount"] >= 0
    assert record["Transaction_Date"].year >= utils.config.START_YEAR


def test_generate_transactions_length() -> None:
    rng = utils.get_rng(42)
    parcels_list = [
        {"Parcel_ID": "PARC-0000001", "Owner_ID": "OWN-000001", "Cadastral_Value": 500000.0, "Area_m2": 400.0},
        {"Parcel_ID": "PARC-0000002", "Owner_ID": "OWN-000002", "Cadastral_Value": 750000.0, "Area_m2": 200.0},
    ]
    records = transactions.generate_transactions(3, parcels_list, ["OWN-000001", "OWN-000002"], rng)

    assert len(records) == 3
    assert records[0]["Transaction_ID"] == "TRAN-00000001"
    assert records[-1]["Transaction_ID"] == "TRAN-00000003"


def test_generate_transactions_dataframe() -> None:
    try:
        import pandas as pd
    except ImportError:
        return

    parcels_list = [
        {"Parcel_ID": "PARC-0000001", "Owner_ID": "OWN-000001", "Cadastral_Value": 500000.0, "Area_m2": 400.0},
    ]
    df = transactions.generate_transactions_dataframe(1, parcels_list, ["OWN-000001", "OWN-000002"], utils.get_rng(7))
    assert df.shape[0] == 1
    assert "Transaction_ID" in df.columns
