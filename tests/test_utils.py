import math

from generator import config, utils


def test_generate_coordinate_within_radius() -> None:
    rng = utils.get_rng(123)
    lat, lon = utils.generate_coordinate(config.CITY_CENTER_LAT, config.CITY_CENTER_LON, max_radius_m=2000.0, rng=rng)
    distance_m = utils.haversine_distance(config.CITY_CENTER_LAT, config.CITY_CENTER_LON, lat, lon, unit="m")

    assert 0.0 <= distance_m <= 2000.0


def test_haversine_distance_zero() -> None:
    assert utils.haversine_distance(config.CITY_CENTER_LAT, config.CITY_CENTER_LON, config.CITY_CENTER_LAT, config.CITY_CENTER_LON) == 0.0


def test_id_formatting() -> None:
    assert utils.generate_parcel_id(1) == "PARC-0000001"
    assert utils.generate_owner_id(42) == "OWN-000042"
    assert utils.generate_transaction_id(17) == "TRAN-00000017"


def test_calculate_cadastral_value_deterministic() -> None:
    expected = round(
        100.0
        * config.PRICE_PER_M2["Golf"]
        * config.ZONE_COEFFICIENT["Zone A"]
        * config.ROAD_COEFFICIENT["Asphalt"]
        * config.LAND_USE_COEFFICIENT["Residential"],
        2,
    )

    value = utils.calculate_cadastral_value(100.0, "Golf", "Zone A", "Asphalt", "Residential", noise=False)
    assert value == expected


def test_generate_transaction_date_range() -> None:
    tx_date = utils.generate_transaction_date(2015, 2016, rng=utils.get_rng(99))
    assert 2015 <= tx_date.year <= 2016


def test_random_choice_and_float() -> None:
    rng = utils.get_rng(303)
    assert utils.random_choice(["a", "b", "c"], rng=rng) in ["a", "b", "c"]
    assert 5.0 <= utils.random_float(5.0, 10.0, rng=rng) <= 10.0
