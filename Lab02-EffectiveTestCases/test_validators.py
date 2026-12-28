import pytest
from validators import is_valid_age, is_valid_email, is_valid_password


@pytest.mark.parametrize(
    "email",
    [
        "alice@example.com",
        "first.last+tag@sub.domain.org",
        "  user_123@mail.co.th  ",
    ],
)
def test_valid_emails(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "bad_email",
    [
        "",
        "   ",
        "plainaddress",
        "@example.com",
        "alice@",
        "alice@example",
        "alice@example.c",
        "alice..bob@example.com",
        "alice bob@example.com",
        "alice@.example.com",
        None,
        123,
    ],
)
def test_invalid_emails(bad_email):
    assert is_valid_email(bad_email) is False


@pytest.mark.parametrize(
    "password",
    [
        "Abcdef12",
        "StrongPass99!",
        "Aa1" + "x" * 61,
    ],
)
def test_valid_passwords(password):
    assert is_valid_password(password) is True


@pytest.mark.parametrize(
    "bad_password",
    [
        "Abcde12",
        "Aa1" + "x" * 62,
        "alllowercase1",
        "ALLUPPERCASE1",
        "NoDigitsHere",
        "Pass word1",
        "",
        None,
        12345678,
    ],
)
def test_invalid_passwords(bad_password):
    assert is_valid_password(bad_password) is False


@pytest.mark.parametrize("age", [0, 1, 25, 119, 120])
def test_valid_ages(age):
    assert is_valid_age(age) is True


@pytest.mark.parametrize("bad_age", [-1, 121, 25.5, "25", None, True, False])
def test_invalid_ages(bad_age):
    assert is_valid_age(bad_age) is False