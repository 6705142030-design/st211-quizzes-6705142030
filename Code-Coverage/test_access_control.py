import pytest
from access_control import can_access, evaluate_access


@pytest.mark.parametrize(
    "role, action, flags, expected",
    [
        pytest.param("guest", "read", {}, {"allowed": True, "reason": "role_permission"}, id="guest_read"),
        pytest.param(" Member ", " CREATE ", {}, {"allowed": True, "reason": "role_permission"}, id="member_create_trimmed"),
        pytest.param("editor", "edit", {}, {"allowed": True, "reason": "role_permission"}, id="editor_edit"),
        pytest.param(
            "admin",
            "manage_users",
            {"mfa_verified": True},
            {"allowed": True, "reason": "role_permission"},
            id="admin_manage_users_with_mfa",
        ),
        pytest.param(
            "admin",
            "delete",
            {"mfa_verified": True},
            {"allowed": True, "reason": "role_permission"},
            id="admin_delete_with_mfa",
        ),
    ],
)
def test_role_permissions_allowed(role, action, flags, expected):
    assert evaluate_access(role, action, **flags) == expected


@pytest.mark.parametrize(
    "role, action, flags, expected",
    [
        pytest.param(
            "member",
            "edit",
            {"is_owner": True},
            {"allowed": True, "reason": "owner_permission"},
            id="member_owner_edit",
        ),
        pytest.param(
            "member",
            "delete",
            {"is_owner": True, "mfa_verified": True},
            {"allowed": True, "reason": "owner_permission"},
            id="member_owner_delete_with_mfa",
        ),
        pytest.param(
            "editor",
            "delete",
            {"is_owner": True, "mfa_verified": True},
            {"allowed": True, "reason": "owner_permission"},
            id="editor_owner_delete_with_mfa",
        ),
    ],
)
def test_owner_permissions_allowed(role, action, flags, expected):
    assert evaluate_access(role, action, **flags) == expected


@pytest.mark.parametrize(
    "role, action, flags, expected",
    [
        pytest.param(
            "admin",
            "read",
            {"is_active": False, "is_suspended": True},
            {"allowed": False, "reason": "account_inactive"},
            id="inactive_account_takes_priority",
        ),
        pytest.param(
            "admin",
            "read",
            {"is_suspended": True},
            {"allowed": False, "reason": "account_suspended"},
            id="suspended_account",
        ),
        pytest.param(
            "admin",
            "delete",
            {"mfa_verified": False},
            {"allowed": False, "reason": "mfa_required"},
            id="admin_delete_requires_mfa",
        ),
        pytest.param(
            "member",
            "manage_users",
            {"mfa_verified": False},
            {"allowed": False, "reason": "mfa_required"},
            id="sensitive_action_requires_mfa",
        ),
        pytest.param(
            "guest",
            "edit",
            {"is_owner": True},
            {"allowed": False, "reason": "forbidden"},
            id="guest_owner_cannot_edit",
        ),
        pytest.param(
            "member",
            "edit",
            {"is_owner": False},
            {"allowed": False, "reason": "forbidden"},
            id="member_non_owner_cannot_edit",
        ),
        pytest.param(
            "member",
            "manage_users",
            {"is_owner": True, "mfa_verified": True},
            {"allowed": False, "reason": "forbidden"},
            id="owner_cannot_manage_users",
        ),
    ],
)
def test_access_denied_reasons(role, action, flags, expected):
    assert evaluate_access(role, action, **flags) == expected


@pytest.mark.parametrize(
    "role, action, flags, exc_type",
    [
        pytest.param(123, "read", {}, TypeError, id="non_str_role"),
        pytest.param("guest", None, {}, TypeError, id="non_str_action"),
        pytest.param("guest", "read", {"is_active": 1}, TypeError, id="non_bool_is_active"),
        pytest.param("guest", "read", {"is_suspended": "no"}, TypeError, id="non_bool_is_suspended"),
        pytest.param("guest", "read", {"is_owner": "yes"}, TypeError, id="non_bool_is_owner"),
        pytest.param("guest", "read", {"mfa_verified": None}, TypeError, id="non_bool_mfa"),
        pytest.param("guest", "   ", {}, ValueError, id="empty_action"),
        pytest.param("superadmin", "read", {}, ValueError, id="unknown_role"),
    ],
)
def test_evaluate_access_invalid_inputs(role, action, flags, exc_type):
    with pytest.raises(exc_type):
        evaluate_access(role, action, **flags)


def test_can_access_boolean_wrapper():
    assert can_access("editor", "edit") is True
    assert can_access("member", "edit", is_owner=True) is True
    assert can_access("admin", "delete", mfa_verified=False) is False
    assert can_access("guest", "delete", is_active=False) is False
    assert can_access("editor", "read", is_suspended=True) is False