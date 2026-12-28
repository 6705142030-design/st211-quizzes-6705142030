# Lab 04 — Fixtures & Test Data Management

- **`user_store.py`**: Implements `UserStore` with connection state (`connect`, `close`), CRUD operations (`add_user`, `get_user`, `list_users` with role filtering, `delete_user`, `count`, `clear`), input validation, defensive copies, and optional JSON file persistence.
- **`conftest.py`**: Defines shared pytest fixtures demonstrating:
  - Module-scoped fixtures (`module_tracker` with setup/teardown and read-only `sample_users`)
  - Function-scoped `yield`-based setup and teardown (`store`)
  - Temporary file persistence with `tmp_path` (`persistent_store`)
  - A factory fixture for generating users with default or custom values (`make_user`)
  - A composed fixture pre-populated with sample data (`seeded_store`)
- **`test_user_store.py`**: Tests connection checks, module fixture reuse, factory creation, role filtering, defensive copies, validation errors, deletions, clearing, and JSON save/reload persistence.

## Run Tests

```bash
python -m pytest Lab04-FixturesAndTestDataManagement -v
```