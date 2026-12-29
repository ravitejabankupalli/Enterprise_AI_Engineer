from account import Account
import pytest

@pytest.fixture
def acc():
    return Account("Ravi", 1000)

# def test_deposit_increases_balance():
#     acc = Account("Ravi", 1000)
#     acc.deposit(500)
#     assert acc.balance == 1500

# def test_withdraw_more_than_balance_is_rejected():
#     acc = Account("Ravi", 1000)
#     assert acc.withdraw(5000) == False
#     assert acc.balance == 1000

def test_withdraw_reduces_balance(acc):
    acc.withdraw(500)
    assert acc.balance==500

def test_withdraw_full_balance(acc):
    acc.withdraw(1000)
    assert acc.balance==0

def test_valid_withdraw_returns_true(acc):
    assert acc.withdraw(500)==True

def test_deposit_zero_changes_nothing(acc):
    acc.deposit(0)
    assert acc.balance==1000

def test_deposit_negative_changes_n0thing(acc):
    acc.deposit(-500)
    assert acc.balance==1000

def test_two_deposits_add_up(acc):
    acc.deposit(500)
    acc.deposit(300)
    assert acc.balance==1800

def test_withdraw_negative_changes_nothing(acc):
    acc.withdraw(-500)
    assert acc.balance==1000
