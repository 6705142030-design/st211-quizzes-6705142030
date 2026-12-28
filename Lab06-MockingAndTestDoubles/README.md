# Lab 06 — Mocking & Test Doubles

- **`services.py`**: Implements `WeatherAdvisor`, `CheckoutService`, and `UserRegistrationService` using dependency injection for weather clients, payment gateways, email services, user repositories, and loggers.
- **`test_mock_exercises.py`**: Covers 6 `unittest.mock.Mock` exercises:
  1. Basic mock calls and verification (`assert_called`, `call_count`, `assert_called_with`, `assert_has_calls`, `assert_not_called`)
  2. Configuring `return_value`
  3. `side_effect` raising an exception
  4. `side_effect` with a list of sequential values (and `StopIteration` when exhausted)
  5. `side_effect` with a callable function for dynamic lookup
  6. Comparing `return_value` vs `side_effect` (and confirming `side_effect` takes precedence)
- **`test_test_doubles.py`**: Demonstrates all 5 test double types across weather, payment, email, and user registration flows:
  - **Dummy**: `DummyLogger`
  - **Stub**: `StubWeatherClient`, `StubPaymentGateway`
  - **Spy**: `SpyEmailService`, `SpyLogger`
  - **Mock**: `unittest.mock.Mock` interaction verification
  - **Fake**: `FakeUserRepository` (in-memory store)

## Run Tests

```bash
python -m pytest Lab06-MockingAndTestDoubles -v
```