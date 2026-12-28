# Lab 02 — Effective Test Cases

- **`bank.py` / `test_bank.py`**: Tests `BankAccount` (`deposit`, `withdraw`, `transfer`) using pytest fixtures, boundary checks (withdrawing the full balance), exception message assertions, and checks that failed operations leave balances unchanged.
- **`grades.py` / `test_grades.py`**: Tests `calculate_grade()` and `is_passing()` using equivalence partitioning and boundary value analysis across `0`–`100`, grade cutoffs, out-of-range numbers, and invalid types (including booleans).
- **`validators.py` / `test_validators.py`**: Parametrized tests for email, password, and age validation covering valid formats, invalid formats, length/range boundaries, whitespace, and non-string/boolean inputs.

## Run Tests

```bash
python -m pytest Lab02-EffectiveTestCases -v
```