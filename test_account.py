from account import Account
import pytest

@pytest.fixture
def acc():
    return Account("Ravi", 1000)

@pytest.mark.parametrize("amount", [0, -1, -0.01, -99999, 1000000])
def test_invalid_withdraw_is_rejected(acc, amount):
    assert acc.withdraw(amount) == False
    assert acc.balance == 1000

@pytest.mark.parametrize("amount, expected", [(500, 1500),(0, 1000),(-200, 1000)])
def test_deposit(acc, amount, expected):
    acc.deposit(amount)
    assert acc.balance == expected


def test_withdraw_reduces_balance(acc):
    acc.withdraw(500)
    assert acc.balance==500

def test_withdraw_full_balance(acc):
    acc.withdraw(1000)
    assert acc.balance==0

def test_valid_withdraw_returns_true(acc):
    assert acc.withdraw(500)==True


def test_two_deposits_add_up(acc):
    acc.deposit(500)
    acc.deposit(300)
    assert acc.balance==1800


def test_new_account_starts_at_zero():
    assert Account("Ravi").balance == 0.0