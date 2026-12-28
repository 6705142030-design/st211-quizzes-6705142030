TIER_DISCOUNTS: dict[str, tuple[float, float]] = {
    "standard": (0.0, 5.0),
    "silver": (5.0, 10.0),
    "gold": (10.0, 15.0),
}


def _validate_non_negative_number(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number")
    if value < 0:
        raise ValueError(f"{name} cannot be negative")
    return float(value)


def calculate_discount_percent(tier: str, subtotal: float) -> float:
    """Return the discount percentage based on customer tier and order subtotal."""
    valid_subtotal = _validate_non_negative_number(subtotal, "Subtotal")
    if not isinstance(tier, str):
        raise TypeError("Tier must be a string")

    key = tier.strip().lower()
    if key not in TIER_DISCOUNTS:
        raise ValueError(f"Unknown tier: '{tier}'")

    low_rate, high_rate = TIER_DISCOUNTS[key]
    return high_rate if valid_subtotal >= 100 else low_rate


def calculate_shipping(
    subtotal: float,
    weight_kg: float,
    express: bool = False,
) -> float:
    """Calculate shipping cost; standard shipping is free at subtotal >= 100."""
    valid_subtotal = _validate_non_negative_number(subtotal, "Subtotal")
    valid_weight = _validate_non_negative_number(weight_kg, "Weight")
    if not isinstance(express, bool):
        raise TypeError("Express flag must be a boolean")

    if express:
        return round(15.0 + 3.0 * valid_weight, 2)
    if valid_subtotal >= 100:
        return 0.0
    return round(5.0 + 2.0 * valid_weight, 2)


def calculate_final_price(
    subtotal: float,
    weight_kg: float,
    tier: str = "standard",
    express: bool = False,
) -> float:
    """Return final order price after tier discount plus shipping (based on discounted subtotal)."""
    valid_subtotal = _validate_non_negative_number(subtotal, "Subtotal")
    discount_percent = calculate_discount_percent(tier, valid_subtotal)
    discounted = valid_subtotal * (1 - discount_percent / 100)
    shipping = calculate_shipping(discounted, weight_kg, express=express)
    return round(discounted + shipping, 2)