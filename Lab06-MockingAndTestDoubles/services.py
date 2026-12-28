class WeatherAdvisor:
    """Recommends clothing advice using an injected weather client."""

    def __init__(self, weather_client):
        self.weather_client = weather_client

    def get_advice(self, city: str) -> str:
        temp_c = self.weather_client.get_temperature(city)
        if temp_c >= 32:
            return f"Hot in {city} ({temp_c}C) - stay hydrated"
        if temp_c >= 20:
            return f"Warm in {city} ({temp_c}C) - light clothes"
        return f"Cool in {city} ({temp_c}C) - bring a jacket"


class CheckoutService:
    """Charges a customer and sends a receipt using injected services."""

    def __init__(self, payment_gateway, email_service, logger=None):
        self.payment_gateway = payment_gateway
        self.email_service = email_service
        self.logger = logger

    def checkout(self, email: str, amount: float, currency: str = "THB") -> dict:
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Amount must be positive")
        if not isinstance(email, str) or "@" not in email:
            raise ValueError("Email must contain '@'")

        if self.logger is not None:
            self.logger.log(f"Starting checkout for {email}")

        result = self.payment_gateway.charge(amount, currency)
        if not result.get("success", False):
            if self.logger is not None:
                self.logger.log(f"Payment failed for {email}")
            return {"status": "failed", "transaction_id": None}

        tx_id = result["transaction_id"]
        self.email_service.send_email(
            to=email,
            subject="Payment Receipt",
            body=f"Paid {amount:.2f} {currency} (tx: {tx_id})",
        )
        if self.logger is not None:
            self.logger.log(f"Payment succeeded for {email}: {tx_id}")
        return {"status": "paid", "transaction_id": tx_id}


class UserRegistrationService:
    """Registers users into a repository and sends a welcome email."""

    def __init__(self, user_repo, email_service, audit_logger=None):
        self.user_repo = user_repo
        self.email_service = email_service
        self.audit_logger = audit_logger

    def register(self, username: str, email: str) -> dict:
        clean_name = username.strip() if isinstance(username, str) else ""
        clean_email = email.strip() if isinstance(email, str) else ""
        if not clean_name:
            raise ValueError("Username cannot be empty")
        if "@" not in clean_email:
            raise ValueError("Email must contain '@'")
        if self.user_repo.find_by_username(clean_name) is not None:
            raise ValueError(f"User '{clean_name}' already exists")

        user = {"username": clean_name, "email": clean_email}
        self.user_repo.save(user)
        self.email_service.send_email(
            to=clean_email,
            subject="Welcome",
            body=f"Hello {clean_name}, your account is ready.",
        )
        if self.audit_logger is not None:
            self.audit_logger.log(f"Registered {clean_name}")
        return user