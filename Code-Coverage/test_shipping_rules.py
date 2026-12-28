import pytest
from shipping_rules import calculate_shipping_cost, estimate_delivery_days


@pytest.mark.parametrize(
    "weight_kg, distance_km, expected",
    [
        pytest.param(5, 50, 10.0, id="light_boundary"),
        pytest.param(10, 50, 25.0, id="medium_bracket"),
        pytest.param(20, 50, 45.0, id="medium_upper_boundary"),
        pytest.param(25, 50, 55.0, id="heavy_bracket"),
    ],
)
def test_weight_brackets_standard_shipping(weight_kg, distance_km, expected):
    assert calculate_shipping_cost(weight_kg, distance_km) == pytest.approx(expected)


@pytest.mark.parametrize(
    "weight_kg, distance_km, express, fragile, expected",
    [
        pytest.param(4, 150, False, False, 35.0, id="distance_surcharge"),
        pytest.param(4, 150, False, True, 47.0, id="fragile_fee"),
        pytest.param(4, 150, True, True, 70.5, id="express_and_fragile"),
        pytest.param(4, 0, True, False, 15.0, id="zero_distance_express"),
    ],
)
def test_distance_surcharge_and_flags(weight_kg, distance_km, express, fragile, expected):
    result = calculate_shipping_cost(
        weight_kg,
        distance_km,
        tier="standard",
        express=express,
        fragile=fragile,
    )
    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "weight_kg, distance_km, tier, express, fragile, expected",
    [
        pytest.param(10, 50, " Member ", False, False, 22.5, id="member_discount_trimmed"),
        pytest.param(10, 200, "VIP", False, True, 0.0, id="vip_free_standard_up_to_10kg"),
        pytest.param(10, 50, "vip", True, False, 30.0, id="vip_express_discount"),
        pytest.param(12, 50, "vip", False, False, 23.2, id="vip_heavy_discount"),
    ],
)
def test_member_and_vip_discounts(weight_kg, distance_km, tier, express, fragile, expected):
    result = calculate_shipping_cost(
        weight_kg,
        distance_km,
        tier=tier,
        express=express,
        fragile=fragile,
    )
    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "weight_kg, distance_km, tier, express, fragile, exc_type",
    [
        pytest.param(0, 10, "standard", False, False, ValueError, id="zero_weight"),
        pytest.param(-2, 10, "standard", False, False, ValueError, id="negative_weight"),
        pytest.param(True, 10, "standard", False, False, TypeError, id="bool_weight"),
        pytest.param("5", 10, "standard", False, False, TypeError, id="str_weight"),
        pytest.param(5, -1, "standard", False, False, ValueError, id="negative_distance"),
        pytest.param(5, False, "standard", False, False, TypeError, id="bool_distance"),
        pytest.param(5, 10, 123, False, False, TypeError, id="non_str_tier"),
        pytest.param(5, 10, "gold", False, False, ValueError, id="unsupported_tier"),
        pytest.param(5, 10, "standard", "yes", False, TypeError, id="non_bool_express"),
        pytest.param(5, 10, "standard", False, 1, TypeError, id="non_bool_fragile"),
    ],
)
def test_calculate_shipping_cost_invalid_inputs(
    weight_kg, distance_km, tier, express, fragile, exc_type
):
    with pytest.raises(exc_type):
        calculate_shipping_cost(
            weight_kg,
            distance_km,
            tier=tier,
            express=express,
            fragile=fragile,
        )


@pytest.mark.parametrize(
    "distance_km, express, remote_area, expected_days",
    [
        pytest.param(0, False, False, 1, id="local_standard"),
        pytest.param(50, True, False, 1, id="local_express_min_1_day"),
        pytest.param(50, False, True, 3, id="local_remote"),
        pytest.param(200, False, False, 3, id="regional_standard"),
        pytest.param(300, True, False, 1, id="regional_boundary_express"),
        pytest.param(301, False, False, 5, id="national_standard"),
        pytest.param(500, True, True, 5, id="national_express_remote"),
    ],
)
def test_estimate_delivery_days(distance_km, express, remote_area, expected_days):
    assert estimate_delivery_days(
        distance_km,
        express=express,
        remote_area=remote_area,
    ) == expected_days


@pytest.mark.parametrize(
    "distance_km, express, remote_area, exc_type",
    [
        pytest.param(-5, False, False, ValueError, id="negative_distance"),
        pytest.param(True, False, False, TypeError, id="bool_distance"),
        pytest.param(100, "no", False, TypeError, id="non_bool_express"),
        pytest.param(100, False, None, TypeError, id="non_bool_remote"),
    ],
)
def test_estimate_delivery_days_invalid_inputs(distance_km, express, remote_area, exc_type):
    with pytest.raises(exc_type):
        estimate_delivery_days(
            distance_km,
            express=express,
            remote_area=remote_area,
        )