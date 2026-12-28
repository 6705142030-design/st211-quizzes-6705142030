# Lab 07 — Code Coverage

- **`shipping_rules.py`**: Implements `calculate_shipping_cost` (weight brackets, distance surcharge above 50 km, `fragile` and `express` modifiers, `standard`/`member`/`vip` tiers, and input validation) and `estimate_delivery_days` (distance tiers, `express` speedup, `remote_area` addition, and validation).
- **`access_control.py`**: Implements `evaluate_access` and `can_access` covering role permissions (`guest`, `member`, `editor`, `admin`), account status checks (`is_active`, `is_suspended`), MFA checks for sensitive actions (`delete`, `manage_users`), owner overrides (`edit`, `delete` for `member`/`editor`), and input validation.
- **`test_shipping_rules.py`**: Parametrized tests covering weight/distance boundaries, `fragile`/`express`/`remote_area` flags, `member` and `vip` discounts, and error paths.
- **`test_access_control.py`**: Parametrized tests covering allowed role and owner permissions, denial reasons (`account_inactive`, `account_suspended`, `mfa_required`, `forbidden`), invalid inputs, and the `can_access` wrapper.

## Run Tests with Branch Coverage

```bash
python -m pytest Code-Coverage --cov=Code-Coverage --cov-branch --cov-report=term-missing -v
```

This lab targets at least **90% line and branch coverage** across `shipping_rules.py` and `access_control.py`.