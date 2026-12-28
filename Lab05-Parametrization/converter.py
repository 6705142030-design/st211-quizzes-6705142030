LENGTH_TO_METERS: dict[str, float] = {
    "m": 1.0,
    "km": 1000.0,
    "mi": 1609.34,
}


def _validate_number(value: float, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label} must be a number")
    return float(value)


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a temperature value between Celsius (C), Fahrenheit (F), and Kelvin (K)."""
    amount = _validate_number(value, "Temperature")
    if not isinstance(from_unit, str) or not isinstance(to_unit, str):
        raise TypeError("Units must be strings")

    src = from_unit.strip().upper()
    dst = to_unit.strip().upper()
    valid_units = {"C", "F", "K"}

    if src not in valid_units:
        raise ValueError(f"Unsupported source unit: '{from_unit}'")
    if dst not in valid_units:
        raise ValueError(f"Unsupported target unit: '{to_unit}'")

    if src == "C":
        celsius = amount
    elif src == "F":
        celsius = (amount - 32.0) * 5.0 / 9.0
    else:
        celsius = amount - 273.15

    if celsius < -273.15 - 1e-9:
        raise ValueError("Temperature cannot be below absolute zero")

    if dst == "C":
        result = celsius
    elif dst == "F":
        result = celsius * 9.0 / 5.0 + 32.0
    else:
        result = celsius + 273.15

    return round(result, 2)


def convert_distance(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a non-negative distance between meters (m), kilometers (km), and miles (mi)."""
    amount = _validate_number(value, "Distance")
    if amount < 0:
        raise ValueError("Distance cannot be negative")
    if not isinstance(from_unit, str) or not isinstance(to_unit, str):
        raise TypeError("Units must be strings")

    src = from_unit.strip().lower()
    dst = to_unit.strip().lower()

    if src not in LENGTH_TO_METERS:
        raise ValueError(f"Unsupported source unit: '{from_unit}'")
    if dst not in LENGTH_TO_METERS:
        raise ValueError(f"Unsupported target unit: '{to_unit}'")

    meters = amount * LENGTH_TO_METERS[src]
    return round(meters / LENGTH_TO_METERS[dst], 4)