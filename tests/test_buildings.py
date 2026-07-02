from generator import buildings, utils


def test_generate_building_record_fields() -> None:
    parcel = {
        "Parcel_ID": "PARC-0000001",
        "Owner_ID": "OWN-000001",
        "Area_m2": 500.0,
        "Land_Use": "Residential",
        "Neighborhood": "Golf",
        "Security_Level": "Medium",
    }
    rng = utils.get_rng(123)
    record = buildings.generate_building_record(1, parcel, rng)

    assert record["Building_ID"] == "BUILD-0000001"
    assert record["Parcel_ID"] == parcel["Parcel_ID"]
    assert record["Owner_ID"] == parcel["Owner_ID"]
    assert record["Built_Area_m2"] > 0
    assert record["Estimated_Value"] >= 0


def test_generate_buildings_length() -> None:
    parcels_list = [
        {
            "Parcel_ID": "PARC-0000001",
            "Owner_ID": "OWN-000001",
            "Area_m2": 500.0,
            "Land_Use": "Commercial",
            "Neighborhood": "Kapata",
            "Security_Level": "High",
        }
    ]
    records = buildings.generate_buildings(3, parcels_list, utils.get_rng(42))

    assert len(records) == 3
    assert records[0]["Building_ID"] == "BUILD-0000001"
    assert records[2]["Building_ID"] == "BUILD-0000003"


def test_generate_buildings_dataframe() -> None:
    try:
        import pandas as pd
    except ImportError:
        return

    parcels_list = [
        {
            "Parcel_ID": "PARC-0000001",
            "Owner_ID": "OWN-000001",
            "Area_m2": 400.0,
            "Land_Use": "Residential",
            "Neighborhood": "Golf",
            "Security_Level": "Low",
        }
    ]
    df = buildings.generate_buildings_dataframe(2, parcels_list, utils.get_rng(7))
    assert df.shape[0] == 2
    assert "Building_ID" in df.columns
