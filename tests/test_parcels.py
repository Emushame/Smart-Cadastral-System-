from generator import parcels, utils


def test_generate_parcel_record_contains_fields() -> None:
    rng = utils.get_rng(123)
    record = parcels.generate_parcel_record(1, "OWN-000001", rng)

    assert record["Parcel_ID"] == "PARC-0000001"
    assert record["Owner_ID"] == "OWN-000001"
    assert record["Commune"] in utils.config.COMMUNES
    assert record["Neighborhood"] in utils.config.NEIGHBORHOODS[record["Commune"]]
    assert record["Area_m2"] > 0
    assert record["Cadastral_Value"] >= 0


def test_generate_parcels_length_with_owner_ids() -> None:
    owner_ids = ["OWN-000001", "OWN-000002"]
    records = parcels.generate_parcels(3, owner_ids, utils.get_rng(42))

    assert len(records) == 3
    assert records[0]["Owner_ID"] == "OWN-000001"
    assert records[1]["Owner_ID"] == "OWN-000002"
    assert records[2]["Owner_ID"] == "OWN-000001"


def test_generate_parcels_dataframe() -> None:
    try:
        import pandas as pd
    except ImportError:
        return

    df = parcels.generate_parcels_dataframe(2, ["OWN-000001"], utils.get_rng(5))
    assert df.shape[0] == 2
    assert "Parcel_ID" in df.columns
