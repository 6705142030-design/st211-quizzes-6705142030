import pytest
from bank import BankAccount


@pytest.fixture
def account():
    return BankAccount("Alice", 100.0)


@pytest.fixture
def target():
    return BankAccount("Bob", 50.0)


def test_create_account_valid():
    acc = BankAccount("  Alice  ", 100)
    assert acc.owner == "Alice"
    assert acc.balance == 100.0


def test_create_account_default_balance():
    acc = BankAccount("Bob")
    assert acc.balance == 0.0


@pytest.mark.parametrize("bad_owner", ["", "   "])
def test_create_account_invalid_owner(bad_owner):
    with pytest.raises(ValueError, match="Owner name cannot be empty"):
        BankAccount(bad_owner, 10)


def test_create_account_negative_balance():
    with pytest.raises(ValueError, match="Initial balance cannot be negative"):
        BankAccount("Alice", -1)


def test_deposit_valid(account):
    new_balance = account.deposit(50)
    assert new_balance == 150.0
    assert account.balance == 150.0


@pytest.mark.parametrize("bad_amount", [0, -10])
def test_deposit_invalid_amount(account, bad_amount):
    with pytest.raises(ValueError, match="Deposit amount must be positive"):
        account.deposit(bad_amount)
    assert account.balance == 100.0


def test_withdraw_valid(account):
    new_balance = account.withdraw(40)
    assert new_balance == 60.0
    assert account.balance == 60.0


def test_withdraw_entire_balance(account):
    new_balance = account.withdraw(100)
    assert new_balance == 0.0
    assert account.balance == 0.0


@pytest.mark.parametrize("bad_amount", [0, -5])
def test_withdraw_invalid_amount(account, bad_amount):
    with pytest.raises(ValueError, match="Withdrawal amount must be positive"):
        account.withdraw(bad_amount)
    assert account.balance == 100.0


def test_withdraw_insufficient_funds(account):
    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(100.01)
    assert account.balance == 100.0


def test_transfer_valid(account, target):
    account.transfer(target, 30)
    assert account.balance == 70.0
    assert target.balance == 80.0


def test_transfer_insufficient_funds_keeps_balances(account, target):
    with pytest.raises(ValueError, match="Insufficient funds"):
        account.transfer(target, 200)
    assert account.balance == 100.0
    assert target.balance == 50.0


def test_transfer_to_self_raises(account):
    with pytest.raises(ValueError, match="Cannot transfer to the same account"):
        account.transfer(account, 10)


def test_transfer_invalid_target_raises(account):
    with pytest.raises(TypeError, match="Target must be a BankAccount"):
        account.transfer("not_an_account", 10)