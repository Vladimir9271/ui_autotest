from data import user

from random import randint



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


def test_open_account(created_customer):
    """5.2.2 проверяет создание счёта"""
    created_customer.open_add_account()

    message = created_customer.add_account(
        user.FIRST_NAME,
        user.LAST_NAME,
        user.CURRENCY,
    )

    assert "Account created successfully" in message, (
        f"не удалось создать счёт, сообщение: {message}"
    )


def test_customer_login(customer_login_page):
    """5.3 проверяет вход в аккаунт клиента"""
    customer_login_page.login(
        user.FIRST_NAME,
        user.LAST_NAME,
    )

    welcome_message = f"Welcome {user.FIRST_NAME} {user.LAST_NAME} !!"
    actual = customer_login_page.welcome_message()

    assert actual == welcome_message, (
        f"не удалось войти в аккаунт, "
        f"ожидалось: {welcome_message}, получено: {actual}"
    )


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


def test_zero_deposit(funded_account, open_transactions):
    """5.3.2 проверяет пополнение нулевой суммой"""
    funded_account.open_deposit()
    funded_account.deposit(0)

    message = funded_account.transaction_message()
    assert message != "Deposit Successful", (
        f"пополнение нулевой суммой прошло успешно, сообщение: {message}"
    )

    balance = funded_account.balance()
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


def test_successful_withdrawal(funded_account, open_transactions):
    """5.3.3 проверяет успешное снятие средств"""
    balance = funded_account.balance()
    amount = randint(1, balance - 1)

    funded_account.open_withdraw()
    funded_account.withdraw(amount)

    message = funded_account.transaction_message()
    assert message == "Transaction successful", (
        f"не удалось снять средства, сообщение: {message}"
    )

    actual = funded_account.balance()
    assert actual == balance - amount, (
        f"неверный баланс, ожидалось: {balance - amount}, получено: {actual}"
    )

    with open_transactions() as transactions_page:
        assert transactions_page.wait_transaction(amount, "Debit"), (
            f"не найдена транзакция снятия на сумму {amount}"
        )


def test_excessive_withdrawal(funded_account, open_transactions):
    """5.3.4 проверяет снятие средств сверх баланса"""
    balance = funded_account.balance()
    amount = 1000000

    funded_account.open_withdraw()
    funded_account.withdraw(amount)

    message = funded_account.transaction_message()
    expected = (
        "Transaction Failed. You can not withdraw "
        "amount more than the balance."
    )
    assert message == expected, (
        f"неверное сообщение, ожидалось: {expected}, получено: {message}"
    )

    actual = funded_account.balance()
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


def test_balance_matches_transactions(
    account_with_history, open_transactions
):
    """5.3.5 проверяет баланс по истории транзакций"""
    balance = account_with_history.balance()

    with open_transactions() as transactions_page:
        calculated_balance = transactions_page.calculate_balance()

        assert calculated_balance == balance, (
            f"баланс не соответствует истории транзакций, "
            f"ожидалось: {balance}, получено: {calculated_balance}"
        )


def test_withdraw_remaining_balance(funded_account):
    """5.3.6 проверяет снятие оставшихся средств"""
    balance = funded_account.balance()

    funded_account.open_withdraw()
    funded_account.withdraw(balance)

    message = funded_account.transaction_message()
    assert message == "Transaction successful", (
        f"не удалось снять оставшиеся средства, сообщение: {message}"
    )

    actual = funded_account.balance()
    assert actual == 0, (
        f"неверный баланс, ожидалось: 0, получено: {actual}"
    )


def test_reset_transactions(account_with_history, open_transactions):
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

    balance = account_with_history.balance()
    assert balance == 0, (
        f"неверный баланс, ожидалось: 0, получено: {balance}"
    )


def test_delete_customer(created_customer):
    """5.4 проверяет удаление клиента"""
    created_customer.open_customers()
    created_customer.search_customer(user.FIRST_NAME)

    customer = (user.FIRST_NAME, user.LAST_NAME)

    assert customer in created_customer.customers(), (
        f"клиент {customer} не найден в списке клиентов"
    )

    created_customer.delete_customer(user.FIRST_NAME, user.LAST_NAME)
    created_customer.clear_search()

    assert customer not in created_customer.customers(), (
        f"не удалось удалить клиента {customer}"
    )
