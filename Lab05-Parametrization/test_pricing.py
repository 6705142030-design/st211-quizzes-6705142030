import csv
from pathlib import Path
import pytest
from pricing import (
    TIER_DISCOUNTS,
    calculate_discount_percent,
    calculate_final_price,
    calculate_shipping,
)


def load_pricing_cases():
    csv_path = Path(__file__).parent / "pricing_cases.csv"
    with csv_path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return [
        pytest.param(
            float(row["subtotal"]),
            float(row["weight_kg"]),
            row["tier"],
            row["express"].strip().lower() == "true",
            float(row["expected"]),
            id=row["id"],
        )
        for row in rows
    ]


@pytest.mark.parametrize(
    "subtotal, weight_kg, tier, express, expected",
    load_pricing_cases(),
)
def test_calculate_final_price_from_csv(subtotal, weight_kg, tier, express, expected):
    result = calculate_final_price(subtotal, weight_kg, tier=tier, express=express)
    assert result == pytest.approx(expected)


@pytest.mark.parametrize("tier", ["standard", "silver", "gold"])
@pytest.mark.parametrize(
    "subtotal",
    [0, 99.99, 100, 250],
    ids=["zero", "just_below_100", "at_100", "large_order"],
)
def test_calculate_discount_percent_matrix(tier, subtotal):
    low_rate, high_rate = TIER_DISCOUNTS[tier]
    expected = high_rate if subtotal >= 100 else low_rate
    assert calculate_discount_percent(tier, subtotal) == pytest.approx(expected)


@pytest.mark.parametrize("express", [False, True], ids=["standard_ship", "express_ship"])
@pytest.mark.parametrize("weight_kg", [0, 2.5], ids=["zero_weight", "medium_weight"])
@pytest.mark.parametrize(
    "subtotal",
    [50, 100],
    ids=["below_free_threshold", "at_free_threshold"],
)
def test_calculate_shipping_combinations(subtotal, weight_kg, express):
    if express:
        expected = round(15.0 + 3.0 * weight_kg, 2)
    elif subtotal >= 100:
        expected = 0.0
    else:
        expected = round(5.0 + 2.0 * weight_kg, 2)
    assert calculate_shipping(subtotal, weight_kg, express=express) == pytest.approx(expected)


@pytest.mark.parametrize(
    "bad_tier, exc_type",
    [
        pytest.param("platinum", ValueError, id="unknown_tier"),
        pytest.param("", ValueError, id="empty_tier"),
        pytest.param(123, TypeError, id="int_tier"),
        pytest.param(None, TypeError, id="none_tier"),
    ],
)
def test_calculate_discount_percent_invalid_tier(bad_tier, exc_type):
    with pytest.raises(exc_type):
        calculate_discount_percent(bad_tier, 100)


@pytest.mark.parametrize(
    "bad_subtotal, exc_type",
    [
        pytest.param(-1, ValueError, id="negative_subtotal"),
        pytest.param(True, TypeError, id="bool_subtotal"),
        pytest.param("50", TypeError, id="string_subtotal"),
    ],
)
def test_calculate_discount_percent_invalid_subtotal(bad_subtotal, exc_type):
    with pytest.raises(exc_type):
        calculate_discount_percent("standard", bad_subtotal)


@pytest.mark.parametrize(
    "subtotal, weight_kg, express, exc_type",
    [
        pytest.param(50, -1, False, ValueError, id="negative_weight"),
        pytest.param(50, False, False, TypeError, id="bool_weight"),
        pytest.param(50, 1, "yes", TypeError, id="non_bool_express"),
    ],
)
def test_calculate_shipping_invalid_inputs(subtotal, weight_kg, express, exc_type):
    with pytest.raises(exc_type):
        calculate_shipping(subtotal, weight_kg, express=express)