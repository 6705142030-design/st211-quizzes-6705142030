ROLE_PERMISSIONS: dict[str, set[str]] = {
    "guest": {"read"},
    "member": {"read", "create"},
    "editor": {"read", "create", "edit"},
    "admin": {"read", "create", "edit", "delete", "manage_users"},
}

SENSITIVE_ACTIONS = {"delete", "manage_users"}
OWNER_ALLOWED_ACTIONS = {"edit", "delete"}


def evaluate_access(
    role: str,
    action: str,
    *,
    is_active: bool = True,
    is_suspended: bool = False,
    is_owner: bool = False,
    mfa_verified: bool = False,
) -> dict[str, object]:
    """Evaluate whether a user can perform an action and return the decision with reason."""
    if not isinstance(role, str) or not isinstance(action, str):
        raise TypeError("Role and action must be strings")
    if (
        not isinstance(is_active, bool)
        or not isinstance(is_suspended, bool)
        or not isinstance(is_owner, bool)
        or not isinstance(mfa_verified, bool)
    ):
        raise TypeError("Access flags must be booleans")

    normalized_role = role.strip().lower()
    normalized_action = action.strip().lower()

    if not normalized_action:
        raise ValueError("Action cannot be empty")
    if normalized_role not in ROLE_PERMISSIONS:
        raise ValueError(f"Unknown role: '{role}'")

    if not is_active:
        return {"allowed": False, "reason": "account_inactive"}
    if is_suspended:
        return {"allowed": False, "reason": "account_suspended"}

    if normalized_action in SENSITIVE_ACTIONS and not mfa_verified:
        return {"allowed": False, "reason": "mfa_required"}

    if normalized_action in ROLE_PERMISSIONS[normalized_role]:
        return {"allowed": True, "reason": "role_permission"}

    if (
        normalized_role in {"member", "editor"}
        and is_owner
        and normalized_action in OWNER_ALLOWED_ACTIONS
    ):
        return {"allowed": True, "reason": "owner_permission"}

    return {"allowed": False, "reason": "forbidden"}


def can_access(
    role: str,
    action: str,
    *,
    is_active: bool = True,
    is_suspended: bool = False,
    is_owner: bool = False,
    mfa_verified: bool = False,
) -> bool:
    """Return True if the requested access is permitted, otherwise False."""
    decision = evaluate_access(
        role,
        action,
        is_active=is_active,
        is_suspended=is_suspended,
        is_owner=is_owner,
        mfa_verified=mfa_verified,
    )
    return bool(decision["allowed"])