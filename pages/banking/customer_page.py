from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.banking.transactions_page import TransactionsPage

from pages.base_page import BasePage


class CustomerPage(BasePage):
    """cтраница аккаунта"""
    
    #5.3
    CUSTOMER = (By.ID, "userSelect")
    LOGIN = (By.XPATH, "//button[normalize-space()='Login']")
    WELCOME = (By.XPATH, "//strong[starts-with(normalize-space(.), 'Welcome')]")
    #5.3.(1,2)
    DEPOSIT_TAB = (By.CSS_SELECTOR, "button[ng-click='deposit()']")
    AMOUNT = (By.CSS_SELECTOR, "input[ng-model='amount']")
    DEPOSIT = (By.CSS_SELECTOR, "button[type='submit']")
    BALANCE = (By.XPATH, "//div[contains(., 'Balance :')]/strong[2]")
    MESSAGE = (By.CSS_SELECTOR, "span[ng-show='message']")
    TRANSACTIONS = (By.CSS_SELECTOR, "button[ng-click='transactions()']")
    # 5.3.(3,4)
    WITHDRAW_TAB = (By.CSS_SELECTOR,"button[ng-click='withdrawl()']")
    WITHDRAW = (By.CSS_SELECTOR, "button[type='submit']")
    
    #5.3
    def select_customer(self, firstname, lastname):
        """выбирает клиента"""
        element = self.wait_visible(self.CUSTOMER)
        Select(element).select_by_visible_text(
            f"{firstname} {lastname}"
        )

    def login(self, firstname, lastname):
        """входит в аккаунт"""
        self.select_customer(firstname, lastname)
        self.wait_visible(self.LOGIN)
        self.click(self.LOGIN)

    def welcome_message(self):
        """возвращает приветствие клиента"""
        return self.wait_visible(self.WELCOME).text.strip()
    
    #5.3.(1,2)
    def open_deposit(self):
        """открывает форму пополнения счёта"""
        self.wait_visible(self.DEPOSIT_TAB)
        self.click(self.DEPOSIT_TAB)

    def deposit(self, amount):
        """пополняет счёт"""
        self.wait_visible(self.AMOUNT)
        self.fill(self.AMOUNT, amount)
        self.click(self.DEPOSIT)

    def balance(self):
        """возвращает баланс"""
        return int(self.wait_visible(self.BALANCE).text)

    def transaction_message(self):
        """возвращает сообщение о депозите"""
        return self.wait_visible(self.MESSAGE).text.strip()
    
    def open_transactions(self) -> TransactionsPage:
        """Открывает историю транзакций."""
        transactions_page = TransactionsPage(self.driver)

        self.wait_visible(self.TRANSACTIONS)
        self.click(self.TRANSACTIONS)

        for i in range(10):#таблица с транзакцями может первые разы загрузиться просто пустой
            if transactions_page.transactions():
                break

            transactions_page.back()
            self.wait_visible(self.TRANSACTIONS)
            self.click(self.TRANSACTIONS)

        return transactions_page
    
    def transaction_message(self):
        """возвращает результат операции"""
        elements = self.find_all(self.MESSAGE)

        return elements[0].text.strip() if elements else ""
    
    # 5.3.(3,4)
    def open_withdraw(self):
        """открывает форму снятия"""
        self.wait_visible(self.WITHDRAW_TAB)
        self.click(self.WITHDRAW_TAB)

    def withdraw(self, amount):
        """выполняет снятие"""
        self.wait_visible(self.AMOUNT)
        self.fill(self.AMOUNT, amount)
        self.click(self.WITHDRAW)