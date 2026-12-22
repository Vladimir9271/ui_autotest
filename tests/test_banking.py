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

    assert "Customer added successfully" in message, (
        f"не удалось создать клиента, сообщение: {message}"
    )


@pytest.mark.order(2)
def test_open_account(manager_page):
    """5.2.2 проверяет создание счёта"""
    manager_page.open_add_account()

    message = manager_page.add_account(
        user.FIRST_NAME,
        user.LAST_NAME,
        user.CURRENCY,
    )

    assert "Account created successfully" in message, (
        f"не удалось создать счёт, сообщение: {message}"
    )

@pytest.mark.order(3)
def test_customer_login(customer_page):
    """5.3 проверяет вход в аккаунт клиента"""
    customer_page.login(
        user.FIRST_NAME,
        user.LAST_NAME,
    )
    welcome_message = f"Welcome {user.FIRST_NAME} {user.LAST_NAME} !!"
    actual = customer_page.welcome_message()
    assert actual == welcome_message, (
        f"не удалось войти в аккаунт, "
        f"ожидалось: {welcome_message}, получено: {actual}"
    )

@pytest.mark.order(4)
def test_successful_deposit(customer_page, open_transactions):
    """5.3.1 проверяет успешное пополнение счёта"""
    customer_page.open_deposit()
    customer_page.deposit(100321)

    message = customer_page.transaction_message()
    assert message == "Deposit Successful", (
        f"не удалось пополнить счёт, сообщение: {message}"
    )
    balance = customer_page.balance()
    assert balance == 100321, (
        f"неверный баланс, ожидалось: 100321, получено: {balance}"
    )

    with open_transactions() as transactions_page:
        assert transactions_page.wait_transaction(100321, "Credit"), (
            "не найдена транзакция пополнения на сумму 100321"
        )

@pytest.mark.order(5)
def test_zero_deposit(customer_page, open_transactions):
    """5.3.2 проверяет пополнение нулевой суммой"""
    customer_page.open_deposit()
    customer_page.deposit(0)

    message = customer_page.transaction_message()
    assert message != "Deposit Successful", (
        f"пополнение нулевой суммой прошло успешно, сообщение: {message}"
    )
    balance = customer_page.balance()
    assert balance == 100321, (
        f"неверный баланс, ожидалось: 100321, получено: {balance}"
    )

    with open_transactions() as transactions_page:
        assert transactions_page.wait_transaction(100321, "Credit"), (
            "не найдена транзакция пополнения на сумму 100321"
        )
        assert (0, "Credit") not in transactions_page.transactions(), (
            "найдена транзакция пополнения нулевой суммой"
        )

@pytest.mark.order(6)
def test_successful_withdrawal(customer_page, open_transactions):
    """5.3.3 проверяет успешное снятие средств"""
    balance = customer_page.balance()
    amount = randint(1, balance - 1)

    customer_page.open_withdraw()
    customer_page.withdraw(amount)

    message = customer_page.transaction_message()
    assert message == "Transaction successful", (
        f"не удалось снять средства, сообщение: {message}"
    )
    actual = customer_page.balance()
    assert actual == balance - amount, (
        f"неверный баланс, ожидалось: {balance - amount}, получено: {actual}"
    )

    with open_transactions() as transactions_page:
        assert transactions_page.wait_transaction(amount, "Debit"), (
            f"не найдена транзакция снятия на сумму {amount}"
        )

@pytest.mark.order(7)
def test_excessive_withdrawal(customer_page, open_transactions):
    """5.3.4 проверяет снятие средств сверх баланса"""
    balance = customer_page.balance()
    amount = 1000000

    customer_page.open_withdraw()
    customer_page.withdraw(amount)

    message = customer_page.transaction_message()
    expected = (
        "Transaction Failed. You can not withdraw "
        "amount more than the balance."
    )
    assert message == expected, (
        f"неверное сообщение, ожидалось: {expected}, получено: {message}"
    )

    actual = customer_page.balance()
    assert actual == balance, (
        f"неверный баланс, ожидалось: {balance}, получено: {actual}"
    )

    with open_transactions() as transactions_page:
        assert transactions_page.wait_transaction(100321, "Credit"), (
            "не найдена транзакция пополнения на сумму 100321"
        )
        assert (amount, "Debit") not in transactions_page.transactions(), (
            f"найдена транзакция снятия сверх баланса на сумму {amount}"
        )

@pytest.mark.order(8)
def test_balance_matches_transactions(customer_page, open_transactions):
    """5.3.5 проверяет баланс по истории транзакций"""
    balance = customer_page.balance()

    with open_transactions() as transactions_page:
        calculated_balance = transactions_page.calculate_balance()
        assert calculated_balance == balance, (
            f"баланс не соответствует истории транзакций, "
            f"ожидалось: {balance}, получено: {calculated_balance}"
        )

@pytest.mark.order(9)
def test_withdraw_remaining_balance(customer_page):
    """5.3.6 проверяет снятие оставшихся средств"""
    balance = customer_page.balance()

    customer_page.open_withdraw()
    customer_page.withdraw(balance)

    message = customer_page.transaction_message()
    assert message == "Transaction successful", (
        f"не удалось снять оставшиеся средства, сообщение: {message}"
    )
    actual = customer_page.balance()
    assert actual == 0, (
        f"неверный баланс, ожидалось: 0, получено: {actual}"
    )

@pytest.mark.order(10)
def test_reset_transactions(customer_page, open_transactions):
    """5.3.7 проверяет очистку истории транзакций"""
    with open_transactions() as transactions_page:
        count = transactions_page.transactions_count()
        assert count > 0, (
            f"история транзакций пуста, количество транзакций: {count}"
        )

        transactions_page.reset()

        count = transactions_page.transactions_count()
        assert count == 0, (
            f"история транзакций не очищена, ожидалось: 0, получено: {count}"
        )

    balance = customer_page.balance()
    assert balance == 0, (
        f"неверный баланс, ожидалось: 0, получено: {balance}"
    )

@pytest.mark.order(11)
def test_delete_customer(bank_home_page):
    """5.4 проверяет удаление клиента"""
    bank_home_page.open()
    manager_page = bank_home_page.open_manager()

    manager_page.open_customers()
    manager_page.search_customer(user.FIRST_NAME)

    customer = (user.FIRST_NAME, user.LAST_NAME)

    assert customer in manager_page.customers(), (
        f"клиент {customer} не найден в списке клиентов"
    )

    manager_page.delete_customer(user.FIRST_NAME, user.LAST_NAME)
    manager_page.clear_search()

    assert customer not in manager_page.customers(), (
        f"не удалось удалить клиента {customer}"
    )