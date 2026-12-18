from data import user
import pytest
from random import randint


@pytest.mark.order(1)
def test_add_customer(manager_page):
    """5.2.1 проверяет создание клиента"""
    manager_page.open_add_customer()

    message = manager_page.add_customer(
        user.FIRST_NAME,
        user.LAST_NAME,
        user.POST_CODE,
    )

    assert "Customer added successfully" in message


@pytest.mark.order(2)
def test_open_account(manager_page):
    """5.2.2 проверяет создание счёта"""
    manager_page.open_add_account()

    message = manager_page.add_account(
        user.FIRST_NAME,
        user.LAST_NAME,
        user.CURRENCY,
    )

    assert "Account created successfully" in message
    
@pytest.mark.order(3)
def test_customer_login(customer_page):
    """5.3 проверяет вход в аккаунт клиента"""
    customer_page.login(
        user.FIRST_NAME,
        user.LAST_NAME,
    )

    assert customer_page.welcome_message() == (
        f"Welcome {user.FIRST_NAME} {user.LAST_NAME} !!"
    )
    
@pytest.mark.order(4)
def test_successful_deposit(customer_page):
    """5.3.1 проверяет успешное пополнение счёта"""
    customer_page.open_deposit()
    customer_page.deposit(100321)

    assert customer_page.transaction_message() == "Deposit Successful"
    assert customer_page.balance() == 100321

    transactions_page = customer_page.open_transactions()
    assert transactions_page.wait_transaction(100321, "Credit")
    transactions_page.back()
    
@pytest.mark.order(5)
def test_zero_deposit(customer_page):
    """5.3.2 проверяет пополнение нулевой суммой"""
    customer_page.open_deposit()
    customer_page.deposit(0)

    assert customer_page.transaction_message() != "Deposit Successful"
    assert customer_page.balance() == 100321

    transactions_page = customer_page.open_transactions()
    assert transactions_page.wait_transaction(100321, "Credit")
    assert (0, "Credit") not in transactions_page.transactions()
    transactions_page.back()
    
@pytest.mark.order(6)
def test_successful_withdrawal(customer_page):
    """5.3.3 проверяет успешное снятие средств"""
    balance = customer_page.balance()
    amount = randint(1, balance - 1)

    customer_page.open_withdraw()
    customer_page.withdraw(amount)

    assert customer_page.transaction_message() == "Transaction successful"
    assert customer_page.balance() == balance - amount

    transactions_page = customer_page.open_transactions()

    assert transactions_page.wait_transaction(amount, "Debit")

    transactions_page.back()
    
@pytest.mark.order(7)
def test_excessive_withdrawal(customer_page):
    """5.3.4 проверяет снятие средств сверх баланса"""
    balance = customer_page.balance()
    amount = 1000000

    customer_page.open_withdraw()
    customer_page.withdraw(amount)

    assert customer_page.transaction_message() == (
        "Transaction Failed. You can not withdraw "
        "amount more than the balance."
    )

    assert customer_page.balance() == balance

    transactions_page = customer_page.open_transactions()

    assert transactions_page.wait_transaction(100321, "Credit")
    assert (amount, "Debit") not in transactions_page.transactions()

    transactions_page.back()
    
@pytest.mark.order(8)
def test_balance_matches_transactions(customer_page):
    """5.3.5 проверяет баланс по истории транзакций"""
    balance = customer_page.balance()

    transactions_page = customer_page.open_transactions()

    assert transactions_page.calculate_balance() == balance

    transactions_page.back()
    
@pytest.mark.order(9)
def test_withdraw_remaining_balance(customer_page):
    """5.3.6 проверяет снятие оставшихся средств"""
    balance = customer_page.balance()

    customer_page.open_withdraw()
    customer_page.withdraw(balance)

    assert customer_page.transaction_message() == "Transaction successful"
    assert customer_page.balance() == 0
    
@pytest.mark.order(10)
def test_reset_transactions(customer_page):
    """5.3.7 проверяет очистку истории транзакций"""
    transactions_page = customer_page.open_transactions()

    assert transactions_page.transactions_count() > 0

    transactions_page.reset()

    assert transactions_page.transactions_count() == 0

    transactions_page.back()

    assert customer_page.balance() == 0
    
@pytest.mark.order(11)
def test_delete_customer(bank_home_page):
    """5.4 проверяет удаление клиента"""
    bank_home_page.open()
    manager_page = bank_home_page.open_manager()

    manager_page.open_customers()
    manager_page.search_customer(user.FIRST_NAME)

    customer = (user.FIRST_NAME, user.LAST_NAME)

    assert customer in manager_page.customers()

    manager_page.delete_customer(user.FIRST_NAME, user.LAST_NAME)
    manager_page.clear_search()

    assert customer not in manager_page.customers()