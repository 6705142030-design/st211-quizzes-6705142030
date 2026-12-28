import pytest
from user_store import UserStore


@pytest.fixture(scope="module")
def module_tracker():
    """Module-scoped fixture created once per test file and cleaned up after."""
    tracker = {"created_for": "test_user_store", "events": ["setup"]}
    yield tracker
    tracker["events"].append("teardown")


@pytest.fixture(scope="module")
def sample_users():
    """Module-scoped read-only test dataset shared across tests."""
    return [
        {"username": "alice", "email": "alice@example.com", "role": "student"},
        {"username": "bob", "email": "bob@example.com", "role": "ta"},
        {"username": "carol", "email": "carol@example.com", "role": "instructor"},
    ]


@pytest.fixture
def store():
    """Function-scoped UserStore with yield-based setup and teardown."""
    user_store = UserStore()
    user_store.connect()
    yield user_store
    if user_store.connected:
        user_store.clear()
        user_store.close()


@pytest.fixture
def persistent_store(tmp_path):
    """UserStore backed by a temporary JSON file that pytest cleans up."""
    json_path = tmp_path / "users.json"
    user_store = UserStore(storage_path=json_path)
    user_store.connect()
    yield user_store, json_path
    if user_store.connected:
        user_store.close()


@pytest.fixture
def make_user(store):
    """Factory fixture that creates and adds users with sensible defaults."""
    counter = 0

    def _create(username=None, email=None, role="student"):
        nonlocal counter
        counter += 1
        final_username = username if username is not None else f"user{counter}"
        final_email = email if email is not None else f"{final_username}@example.com"
        return store.add_user(final_username, final_email, role=role)

    return _create


@pytest.fixture
def seeded_store(store, make_user, sample_users):
    """Function-scoped store pre-loaded with sample users."""
    for data in sample_users:
        make_user(
            username=data["username"],
            email=data["email"],
            role=data["role"],
        )
    return store