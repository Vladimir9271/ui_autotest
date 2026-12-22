from contextlib import contextmanager

import pytest

from core.driver_factory import DriverFactory
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.banking.bank_home_page import BankHomePage
from data import user


@pytest.fixture
def driver():
    """создаёт и закрывает браузер"""
    browser = DriverFactory.create_driver()

    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def home_page(driver):
    """открывает главную страницу"""
    return HomePage(driver).open()


@pytest.fixture
def login_page(driver):
    """открывает страницу регистрации"""
    return LoginPage(driver).open()


@pytest.fixture
def bank_home_page(driver):
    """открывает главную страницу банка"""
    return BankHomePage(driver).open()


@pytest.fixture
def manager_page(bank_home_page):
    """открывает страницу менеджера"""
    return bank_home_page.open_manager()


@pytest.fixture
def created_customer(manager_page):
    """создаёт клиента"""
    manager_page.open_add_customer()

    manager_page.add_customer(
        user.FIRST_NAME,
        user.LAST_NAME,
        user.POST_CODE
    )

    return manager_page


@pytest.fixture
def created_account(created_customer):
    """создаёт банковский счёт"""
    created_customer.open_add_account()

    created_customer.add_account(
        user.FIRST_NAME,
        user.LAST_NAME,
        user.CURRENCY
    )

    return created_customer


@pytest.fixture
def customer_login_page(created_account, bank_home_page):
    """открывает страницу авторизации клиента"""
    created_account.open_bank_home()
    return bank_home_page.open_customer()


@pytest.fixture
def customer_page(customer_login_page):
    """авторизует клиента"""
    customer_login_page.login(
        user.FIRST_NAME,
        user.LAST_NAME
    )

    return customer_login_page


@pytest.fixture
def funded_account(customer_page, open_transactions):
    """пополняет банковский счёт"""
    customer_page.open_deposit()
    customer_page.deposit(100321)

    with open_transactions() as transactions_page:
        transactions_page.wait_transaction(100321, "Credit")

    return customer_page


@pytest.fixture
def account_with_history(funded_account):
    """подготавливает историю транзакций"""
    funded_account.open_withdraw()
    funded_account.withdraw(30000)

    return funded_account


@pytest.fixture
def open_transactions(customer_page):
    """управляет открытием и закрытием истории транзакций"""

    @contextmanager
    def open_page():
        """открывает историю транзакций"""
        page = customer_page.open_transactions()

        try:
            yield page
        finally:
            page.back()

    return open_page