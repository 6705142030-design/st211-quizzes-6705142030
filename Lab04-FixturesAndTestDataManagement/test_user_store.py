import json
import pytest
from user_store import UserStore

_seen_tracker_ids: list[int] = []


def test_store_fixture_starts_connected_and_empty(store):
    assert store.connected is True
    assert store.count() == 0
    assert store.list_users() == []


def test_disconnected_store_raises():
    raw_store = UserStore()
    assert raw_store.connected is False
    with pytest.raises(RuntimeError, match="UserStore is not connected"):
        raw_store.count()


def test_module_fixture_shared_first(module_tracker):
    assert module_tracker["created_for"] == "test_user_store"
    assert module_tracker["events"] == ["setup"]
    _seen_tracker_ids.append(id(module_tracker))
    assert len(set(_seen_tracker_ids)) == 1


def test_module_fixture_shared_second(module_tracker):
    assert module_tracker["events"] == ["setup"]
    _seen_tracker_ids.append(id(module_tracker))
    assert len(set(_seen_tracker_ids)) == 1


def test_make_user_factory_defaults_and_custom(store, make_user):
    first = make_user()
    second = make_user(role="ta")
    custom = make_user(username="dave", email="dave@example.com", role="instructor")

    assert first == {
        "username": "user1",
        "email": "user1@example.com",
        "role": "student",
    }
    assert second == {
        "username": "user2",
        "email": "user2@example.com",
        "role": "ta",
    }
    assert custom == {
        "username": "dave",
        "email": "dave@example.com",
        "role": "instructor",
    }
    assert store.count() == 3


def test_seeded_store_and_role_filter(seeded_store):
    assert seeded_store.count() == 3
    assert seeded_store.get_user("alice") == {
        "username": "alice",
        "email": "alice@example.com",
        "role": "student",
    }
    assert seeded_store.get_user("missing") is None

    tas = seeded_store.list_users(role="ta")
    assert len(tas) == 1
    assert tas[0]["username"] == "bob"


def test_returned_user_is_defensive_copy(seeded_store):
    user = seeded_store.get_user("alice")
    user["role"] = "admin"
    assert seeded_store.get_user("alice")["role"] == "student"


def test_add_user_validation_errors(store):
    with pytest.raises(ValueError, match="Username cannot be empty"):
        store.add_user("   ", "a@example.com")
    with pytest.raises(ValueError, match="Email must contain '@'"):
        store.add_user("eve", "invalid-email")

    store.add_user("eve", "eve@example.com")
    with pytest.raises(ValueError, match="already exists"):
        store.add_user("eve", "other@example.com")


def test_delete_user_and_missing_raises(seeded_store):
    seeded_store.delete_user("  bob  ")
    assert seeded_store.count() == 2
    assert seeded_store.get_user("bob") is None

    with pytest.raises(KeyError, match="not found"):
        seeded_store.delete_user("nobody")


def test_clear_removes_all_users(seeded_store):
    seeded_store.clear()
    assert seeded_store.count() == 0
    assert seeded_store.list_users() == []


def test_persistent_store_saves_and_reloads_json(persistent_store):
    user_store, json_path = persistent_store
    user_store.add_user("alice", "alice@example.com", role="student")
    user_store.add_user("bob", "bob@example.com", role="ta")
    user_store.close()

    assert user_store.connected is False
    assert json_path.exists()

    raw_data = json.loads(json_path.read_text(encoding="utf-8"))
    assert set(raw_data.keys()) == {"alice", "bob"}

    reloaded = UserStore(storage_path=json_path)
    reloaded.connect()
    assert reloaded.count() == 2
    assert reloaded.get_user("alice")["email"] == "alice@example.com"
    reloaded.close()