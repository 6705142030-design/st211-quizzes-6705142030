# Lab 05 — Parametrization

- **`pricing.py`**: Implements order pricing helpers (`calculate_discount_percent`, `calculate_shipping`, and `calculate_final_price`) with tier discounts (`standard`, `silver`, `gold`), free standard shipping at subtotal `>= 100`, express shipping rates, and input validation.
- **`converter.py`**: Implements `convert_temperature` (`C`, `F`, `K` with absolute-zero validation) and `convert_distance` (`m`, `km`, `mi` with non-negative validation).
- **`pricing_cases.csv`**: External CSV dataset with 8 test cases for `calculate_final_price`, including readable test IDs.
- **`converter_cases.json`**: External JSON dataset with 8 temperature conversion cases and 7 distance conversion cases.
- **`test_pricing.py`**: Demonstrates CSV-driven `@pytest.mark.parametrize` using `pytest.param(..., id=...)`, stacked decorators for discount and shipping combinations, and parameterized invalid-input exception checks.
- **`test_converter.py`**: Demonstrates JSON-driven `@pytest.mark.parametrize` with readable IDs, stacked identity tests, and parameterized error checks for invalid temperatures, distances, units, and types.

## Run Tests

```bash
python -m pytest Lab05-Parametrization -v
```