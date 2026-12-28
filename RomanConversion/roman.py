import re

ROMAN_VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}

VALID_ROMAN_PATTERN = re.compile(
    r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$"
)


def convert(number: str) -> int:
    """Convert a standard Roman numeral string (I..MMMCMXCIX) to an integer."""
    if not isinstance(number, str):
        raise TypeError("Roman numeral must be a string")

    cleaned = number.strip().upper()
    if not cleaned:
        raise ValueError("Roman numeral cannot be empty")

    if not VALID_ROMAN_PATTERN.match(cleaned):
        raise ValueError(f"Invalid Roman numeral: {number}")

    total = 0
    prev_value = 0
    for char in reversed(cleaned):
        value = ROMAN_VALUES[char]
        if value < prev_value:
            total -= value
        else:
            total += value
        prev_value = value

    return total