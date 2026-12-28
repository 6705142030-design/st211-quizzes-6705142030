VALID_TIERS = {"standard", "member", "vip"}


def _validate_number(value: float, label: str, allow_zero: bool = False) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label} must be a number")
    if allow_zero:
        if value < 0:
            raise ValueError(f"{label} cannot be negative")
    elif value <= 0:
        raise ValueError(f"{label} must be greater than zero")
    return float(value)


def calculate_shipping_cost(
    weight_kg: float,
    distance_km: float,
    tier: str = "standard",
    express: bool = False,
    fragile: bool = False,
) -> float:
    """Calculate shipping cost using weight, distance, tier, express, and fragile rules."""
    weight = _validate_number(weight_kg, "Weight", allow_zero=False)
    distance = _validate_number(distance_km, "Distance", allow_zero=True)

    if not isinstance(tier, str):
        raise TypeError("Tier must be a string")
    if not isinstance(express, bool) or not isinstance(fragile, bool):
        raise TypeError("Flags must be booleans")

    normalized_tier = tier.strip().lower()
    if normalized_tier not in VALID_TIERS:
        raise ValueError(f"Unsupported tier: '{tier}'")

    if weight > 20:
        weight_cost = 40.0 + (weight - 20) * 3.0
    elif weight > 5:
        weight_cost = 15.0 + (weight - 5) * 2.0
    else:
        weight_cost = 10.0

    distance_cost = 0.0 if distance <= 50 else (distance - 50) * 0.25
    total = weight_cost + distance_cost

    if fragile:
        total += 12.0

    if express:
        total *= 1.5

    if normalized_tier == "vip":
        if not express and weight <= 10:
            return 0.0
        total *= 0.8
    elif normalized_tier == "member":
        total *= 0.9

    return round(total, 2)


def estimate_delivery_days(
    distance_km: float,
    express: bool = False,
    remote_area: bool = False,
) -> int:
    """Estimate delivery time in business days based on distance and delivery flags."""
    distance = _validate_number(distance_km, "Distance", allow_zero=True)
    if not isinstance(express, bool) or not isinstance(remote_area, bool):
        raise TypeError("Flags must be booleans")

    if distance <= 50:
        days = 1
    elif distance <= 300:
        days = 3
    else:
        days = 5

    if express:
        days = max(1, days - 2)

    if remote_area:
        days += 2

    return days