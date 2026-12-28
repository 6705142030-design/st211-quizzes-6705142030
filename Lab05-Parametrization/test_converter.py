import json
from pathlib import Path
import pytest
from converter import convert_distance, convert_temperature


def load_converter_cases(section: str):
    json_path = Path(__file__).parent / "converter_cases.json"
    data = json.loads(json_path.read_text(encoding="utf-8"))
    return [
        pytest.param(
            case["value"],
            case["from_unit"],
            case["to_unit"],
            case["expected"],
            id=case["id"],
        )
        for case in data[section]
    ]


@pytest.mark.parametrize(
    "value, from_unit, to_unit, expected",
    load_converter_cases("temperature"),
)
def test_convert_temperature_from_json(value, from_unit, to_unit, expected):
    result = convert_temperature(value, from_unit, to_unit)
    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "value, from_unit, to_unit, expected",
    load_converter_cases("distance"),
)
def test_convert_distance_from_json(value, from_unit, to_unit, expected):
    result = convert_distance(value, from_unit, to_unit)
    assert result == pytest.approx(expected)


@pytest.mark.parametrize("unit", ["C", "F", "K"])
@pytest.mark.parametrize("value", [0, 100], ids=["zero", "hundred"])
def test_convert_temperature_same_unit_identity(value, unit):
    assert convert_temperature(value, unit, unit) == pytest.approx(value)


@pytest.mark.parametrize(
    "value, from_unit, to_unit, exc_type",
    [
        pytest.param(-273.16, "C", "K", ValueError, id="below_abs_zero_celsius"),
        pytest.param(-0.01, "K", "C", ValueError, id="below_abs_zero_kelvin"),
        pytest.param("100", "C", "F", TypeError, id="string_value"),
        pytest.param(True, "C", "F", TypeError, id="bool_value"),
        pytest.param(25, "X", "C", ValueError, id="bad_source_unit"),
        pytest.param(25, "C", "Y", ValueError, id="bad_target_unit"),
        pytest.param(25, None, "C", TypeError, id="none_source_unit"),
        pytest.param(25, "C", 123, TypeError, id="int_target_unit"),
    ],
)
def test_convert_temperature_invalid_inputs(value, from_unit, to_unit, exc_type):
    with pytest.raises(exc_type):
        convert_temperature(value, from_unit, to_unit)


@pytest.mark.parametrize(
    "value, from_unit, to_unit, exc_type",
    [
        pytest.param(-1, "m", "km", ValueError, id="negative_distance"),
        pytest.param("10", "m", "km", TypeError, id="string_distance"),
        pytest.param(False, "m", "km", TypeError, id="bool_distance"),
        pytest.param(10, "ft", "m", ValueError, id="bad_source_unit"),
        pytest.param(10, "m", "yd", ValueError, id="bad_target_unit"),
        pytest.param(10, 1, "m", TypeError, id="int_source_unit"),
        pytest.param(10, "m", None, TypeError, id="none_target_unit"),
    ],
)
def test_convert_distance_invalid_inputs(value, from_unit, to_unit, exc_type):
    with pytest.raises(exc_type):
        convert_distance(value, from_unit, to_unit)