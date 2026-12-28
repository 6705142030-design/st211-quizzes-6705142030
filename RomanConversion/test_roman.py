import pytest
from roman import convert


@pytest.mark.parametrize(
    "numeral, expected",
    [
        ("I", 1),
        ("V", 5),
        ("X", 10),
        ("L", 50),
        ("C", 100),
        ("D", 500),
        ("M", 1000),
    ],
)
def test_single_digits(numeral, expected):
    assert convert(numeral) == expected


def test_additive_numerals():
    assert convert("II") == 2
    assert convert("III") == 3
    assert convert("VI") == 6
    assert convert("XVI") == 16


def test_subtractive_numerals():
    assert convert("IV") == 4
    assert convert("IX") == 9
    assert convert("XL") == 40
    assert convert("XC") == 90
    assert convert("CD") == 400
    assert convert("CM") == 900


def test_combined_numerals():
    assert convert("XIX") == 19
    assert convert("MCMXCIV") == 1994


def test_lowercase_and_whitespace_are_accepted():
    assert convert("xiv") == 14
    assert convert("  ix  ") == 9


def test_valid_boundaries():
    assert convert("I") == 1
    assert convert("MMMCMXCIX") == 3999


@pytest.mark.parametrize(
    "bad_input",
    ["", "   ", "VX", "XXC", "IIII", "VV", "IC", "MMMM", "ABC"],
)
def test_invalid_numerals_raise_value_error(bad_input):
    with pytest.raises(ValueError):
        convert(bad_input)


def test_non_string_raises_type_error():
    with pytest.raises(TypeError):
        convert(123)