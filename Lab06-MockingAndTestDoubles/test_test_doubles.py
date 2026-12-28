from unittest.mock import Mock
import pytest
from services import CheckoutService, UserRegistrationService, WeatherAdvisor


class DummyLogger:
    """Dummy: passed only to satisfy a parameter; not expected to be used."""

    def log(self, message: str) -> None:
        pass


class StubWeatherClient:
    """Stub: returns pre-configured temperatures instead of calling a real API."""

    def __init__(self, temperatures: dict[str, int]):
        self._temperatures = temperatures

    def get_temperature(self, city: str) -> int:
        return self._temperatures[city]


class StubPaymentGateway:
    """Stub: returns a canned payment response."""

    def __init__(self, response: dict):
        self._response = response

    def charge(self, amount: float, currency: str) -> dict:
        return dict(self._response)


class SpyEmailService:
    """Spy: records outgoing emails so tests can inspect them afterward."""

    def __init__(self):
        self.sent_emails: list[dict[str, str]] = []

    def send_email(self, to: str, subject: str, body: str) -> None:
        self.sent_emails.append({"to": to, "subject": subject, "body": body})


class SpyLogger:
    """Spy: captures logged messages in order."""

    def __init__(self):
        self.messages: list[str] = []

    def log(self, message: str) -> None:
        self.messages.append(message)


class FakeUserRepository:
    """Fake: working in-memory repository replacing a real database."""

    def __init__(self):
        self._users: dict[str, dict[str, str]] = {}

    def find_by_username(self, username: str) -> dict[str, str] | None:
        user = self._users.get(username)
        return dict(user) if user is not None else None

    def save(self, user: dict[str, str]) -> None:
        self._users[user["username"]] = dict(user)


# 1. Dummy
def test_dummy_logger_satisfies_checkout_parameter():
    dummy_logger = DummyLogger()
    service = CheckoutService(
        payment_gateway=Mock(),
        email_service=Mock(),
        logger=dummy_logger,
    )

    with pytest.raises(ValueError, match="Amount must be positive"):
        service.checkout("alice@example.com", -50)

    with pytest.raises(ValueError, match="Email must contain '@'"):
        service.checkout("invalid-email", 100)


# 2. Stub
def test_stub_weather_advisor():
    stub_client = StubWeatherClient({
        "Bangkok": 35,
        "Chiang Mai": 24,
        "Doi Inthanon": 12,
    })
    advisor = WeatherAdvisor(stub_client)

    assert advisor.get_advice("Bangkok") == "Hot in Bangkok (35C) - stay hydrated"
    assert advisor.get_advice("Chiang Mai") == "Warm in Chiang Mai (24C) - light clothes"
    assert advisor.get_advice("Doi Inthanon") == "Cool in Doi Inthanon (12C) - bring a jacket"


# 3. Spy
def test_spy_records_email_and_logs_on_checkout():
    payment_stub = StubPaymentGateway({"success": True, "transaction_id": "TX-101"})
    email_spy = SpyEmailService()
    logger_spy = SpyLogger()
    service = CheckoutService(payment_stub, email_spy, logger=logger_spy)

    result = service.checkout("alice@example.com", 250.5, "THB")

    assert result == {"status": "paid", "transaction_id": "TX-101"}
    assert email_spy.sent_emails == [
        {
            "to": "alice@example.com",
            "subject": "Payment Receipt",
            "body": "Paid 250.50 THB (tx: TX-101)",
        }
    ]
    assert logger_spy.messages == [
        "Starting checkout for alice@example.com",
        "Payment succeeded for alice@example.com: TX-101",
    ]


# 4. Mock
def test_mock_verifies_payment_and_email_interactions():
    payment_mock = Mock()
    payment_mock.charge.return_value = {"success": True, "transaction_id": "TX-999"}
    email_mock = Mock()
    service = CheckoutService(payment_mock, email_mock)

    result = service.checkout("bob@example.com", 100, "USD")

    assert result == {"status": "paid", "transaction_id": "TX-999"}
    payment_mock.charge.assert_called_once_with(100, "USD")
    email_mock.send_email.assert_called_once_with(
        to="bob@example.com",
        subject="Payment Receipt",
        body="Paid 100.00 USD (tx: TX-999)",
    )


def test_mock_skips_email_when_payment_fails():
    payment_mock = Mock()
    payment_mock.charge.return_value = {"success": False}
    email_mock = Mock()
    logger_spy = SpyLogger()
    service = CheckoutService(payment_mock, email_mock, logger=logger_spy)

    result = service.checkout("bob@example.com", 100, "THB")

    assert result == {"status": "failed", "transaction_id": None}
    payment_mock.charge.assert_called_once_with(100, "THB")
    email_mock.send_email.assert_not_called()
    assert logger_spy.messages == [
        "Starting checkout for bob@example.com",
        "Payment failed for bob@example.com",
    ]


# 5. Fake
def test_fake_repository_registers_user_and_blocks_duplicate():
    repo_fake = FakeUserRepository()
    email_spy = SpyEmailService()
    logger_spy = SpyLogger()
    service = UserRegistrationService(repo_fake, email_spy, audit_logger=logger_spy)

    created = service.register("  austin  ", "austin@example.com")
    assert created == {"username": "austin", "email": "austin@example.com"}
    assert repo_fake.find_by_username("austin") == created
    assert email_spy.sent_emails == [
        {
            "to": "austin@example.com",
            "subject": "Welcome",
            "body": "Hello austin, your account is ready.",
        }
    ]
    assert logger_spy.messages == ["Registered austin"]

    with pytest.raises(ValueError, match="already exists"):
        service.register("austin", "other@example.com")

    assert len(email_spy.sent_emails) == 1


def test_fake_repository_validation_errors():
    repo_fake = FakeUserRepository()
    email_spy = SpyEmailService()
    service = UserRegistrationService(repo_fake, email_spy)

    with pytest.raises(ValueError, match="Username cannot be empty"):
        service.register("   ", "a@example.com")
    with pytest.raises(ValueError, match="Email must contain '@'"):
        service.register("alice", "bad-email")

    assert email_spy.sent_emails == []