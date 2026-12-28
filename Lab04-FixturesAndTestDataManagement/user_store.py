import json
from pathlib import Path


class UserStore:
    """Simple user store with connection state and optional JSON persistence."""

    def __init__(self, storage_path: str | Path | None = None):
        self.storage_path = Path(storage_path) if storage_path is not None else None
        self.connected = False
        self._users: dict[str, dict[str, str]] = {}

    def connect(self) -> None:
        self.connected = True
        if self.storage_path is not None and self.storage_path.exists():
            content = self.storage_path.read_text(encoding="utf-8").strip()
            self._users = json.loads(content) if content else {}

    def close(self) -> None:
        if self.connected and self.storage_path is not None:
            self.storage_path.write_text(
                json.dumps(self._users, indent=2),
                encoding="utf-8",
            )
        self.connected = False

    def _require_connection(self) -> None:
        if not self.connected:
            raise RuntimeError("UserStore is not connected")

    def add_user(self, username: str, email: str, role: str = "student") -> dict[str, str]:
        self._require_connection()
        if not isinstance(username, str) or not username.strip():
            raise ValueError("Username cannot be empty")
        if not isinstance(email, str) or "@" not in email.strip():
            raise ValueError("Email must contain '@'")
        key = username.strip()
        if key in self._users:
            raise ValueError(f"User '{key}' already exists")

        user = {
            "username": key,
            "email": email.strip(),
            "role": role.strip() if isinstance(role, str) and role.strip() else "student",
        }
        self._users[key] = user
        return dict(user)

    def get_user(self, username: str) -> dict[str, str] | None:
        self._require_connection()
        key = username.strip() if isinstance(username, str) else username
        user = self._users.get(key)
        return dict(user) if user is not None else None

    def list_users(self, role: str | None = None) -> list[dict[str, str]]:
        self._require_connection()
        users = list(self._users.values())
        if role is not None:
            users = [u for u in users if u["role"] == role]
        return [dict(u) for u in users]

    def delete_user(self, username: str) -> None:
        self._require_connection()
        key = username.strip() if isinstance(username, str) else username
        if key not in self._users:
            raise KeyError(f"User '{username}' not found")
        del self._users[key]

    def count(self) -> int:
        self._require_connection()
        return len(self._users)

    def clear(self) -> None:
        self._require_connection()
        self._users.clear()