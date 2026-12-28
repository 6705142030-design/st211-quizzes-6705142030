# ST211 Automated Software Testing — Hein Thant (6705142030)

Individual coursework repository for **ST211 Automated Software Testing** (International College, Siam University).

- **Student:** Hein Thant (Austin)
- **Student ID:** `6705142030`
- **Repository:** `https://github.com/6705142030-design/st211-quizzes-6705142030`

## Repository Structure

| Folder | Topic | Verified Results |
| :--- | :--- | :--- |
| `RomanConversion` | Roman numeral conversion exercise and unit tests | Included in root suite |
| `Lab01-TestingFundamentals` | Lab 01 — Testing fundamentals with `pytest` | Included in root suite |
| `Lab02-EffectiveTestCases` | Lab 02 — Effective test case design | Included in root suite |
| `Lab03-Assertions-Organizations` | Lab 03 — Assertions, organization, `skip` and `xfail` markers | Included in root suite (1 expected skip, 1 expected xfail) |
| `Lab04-FixturesAndTestDataManagement` | Lab 04 — Fixtures and test data management | Included in root suite |
| `Lab05-Parametrization` | Lab 05 — Parametrized tests with CSV and JSON test data | `74 passed` |
| `Lab06-MockingAndTestDoubles` | Lab 06 — `unittest.mock` exercises and Dummy/Stub/Spy/Mock/Fake test doubles | `13 passed` |
| `Code-Coverage` | Lab 07 — Shipping rules and access control with branch coverage | `57 passed` (`100%` line and branch coverage) |

*Note: This repository contains individual lab submissions only (`GroupWork` and `Quizzes/quiz_01` are omitted).*

## Setup

Activate the virtual environment and install dependencies (Windows PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run Tests

Run the full test suite from the repository root:

```powershell
python -m pytest -q -ra
```

Latest verified result: **`318 passed, 1 skipped, 1 xfailed` in `1.05s`**.

- **Skipped:** `Lab03-Assertions-Organizations/test_shopping_cart.py` — coupon code support is not implemented yet.
- **XFail:** `Lab03-Assertions-Organizations/test_shopping_cart.py::TestCartPricingAndAssertions::test_exact_float_equality_fails` — exact float equality fails for `0.1 + 0.2` without `pytest.approx`.

Run Lab 07 with line and branch coverage:

```powershell
python -m pytest Code-Coverage --cov=Code-Coverage --cov-branch --cov-report=term-missing -v
```

Latest verified coverage: **`100%`** (`125` statements, `0` missed; `56` branches, `0` partial).