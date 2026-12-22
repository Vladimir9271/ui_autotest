import pytest

from core.driver_factory import DriverFactory
from pages.home_page import HomePage
from pages.banking.bank_home_page import BankHomePage
from pages.banking.manager_page import ManagerPage

from contextlib import contextmanager

from pages.login_page import LoginPage


@pytest.fixture
def driver():
    """создаёт и закрывает браузер"""
    browser = DriverFactory.create_driver()

    try:
        yield browser
    finally:
        browser.quit()

@pytest.fixture(scope="module")
def bank_driver():
    """cоздаёт браузер для банковских тестов"""
    driver = DriverFactory.create_driver()

    try:
        yield driver
    finally:
        driver.quit()

@pytest.fixture
def home_page(driver):
    """открывает главную страницу"""
    return HomePage(driver).open()

@pytest.fixture
def login_page(driver):
    """открывает страницу регистрации"""
    return LoginPage(driver).open()

@pytest.fixture(scope="module")
def bank_home_page(bank_driver):
    """открывает страницу банка"""
    return BankHomePage(bank_driver).open()

@pytest.fixture(scope="module")
def manager_page(bank_home_page: BankHomePage):
    """открывает страницу менеджера"""
    return bank_home_page.open_manager()

@pytest.fixture(scope="module")
def customer_page(manager_page: ManagerPage, bank_home_page: BankHomePage):
    """открывает страницу клиента"""
    manager_page.open_bank_home()
    return bank_home_page.open_customer()

@pytest.fixture
def open_transactions(customer_page):
    """управляет открытием и закрытием истории транзакций"""

    @contextmanager
    def open_page():
        page = customer_page.open_transactions()

        try:
            yield page
        finally:
            page.back()

    return open_page