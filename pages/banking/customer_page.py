from selenium.webdriver.common.by import By
from pages.banking.transactions_page import TransactionsPage

from pages.banking.banking import Banking


class CustomerPage(Banking):
    """cтраница аккаунта"""
    
    #5.3
    LOGIN = (By.XPATH, "//button[normalize-space()='Login']")
    WELCOME = (By.XPATH, "//strong[starts-with(normalize-space(.), 'Welcome')]")
    #5.3.(1,2)
    DEPOSIT_TAB = (By.CSS_SELECTOR, "button[ng-click='deposit()']")
    AMOUNT = (By.CSS_SELECTOR, "input[ng-model='amount']")
    BALANCE = (By.XPATH, "//div[contains(., 'Balance :')]/strong[2]")
    MESSAGE = (By.CSS_SELECTOR, "span[ng-show='message']")
    TRANSACTIONS = (By.CSS_SELECTOR, "button[ng-click='transactions()']")
    # 5.3.(3,4)
    WITHDRAW_TAB = (By.CSS_SELECTOR,"button[ng-click='withdrawl()']")
   
    #5.3

    def login(self, firstname, lastname):
        """входит в аккаунт"""
        self.select_customer(firstname, lastname)
        self.click(self.LOGIN)

    def welcome_message(self):
        """возвращает приветствие клиента"""
        return self.text(self.WELCOME).strip()
    
    #5.3.(1,2)
    def open_deposit(self):
        """открывает форму пополнения счёта"""
        self.click(self.DEPOSIT_TAB)

    def deposit(self, amount):
        """пополняет счёт"""
        self.fill(self.AMOUNT, amount)
        self.click(self.SUBMIT)

    def balance(self):
        """возвращает баланс"""
        return int(self.text(self.BALANCE))
    
    def open_transactions(self) -> TransactionsPage:
        """Открывает историю транзакций."""
        transactions_page = TransactionsPage(self.driver)

        self.click(self.TRANSACTIONS)

        #таблица с транзакцями может первые разы загрузиться просто пустой
        for i in range(10):
            if transactions_page.transactions():
                break

            transactions_page.back()
            self.click(self.TRANSACTIONS)

        return transactions_page
    
    def transaction_message(self):
        """возвращает результат операции"""
        elements = self.find_all(self.MESSAGE)

        return elements[0].text.strip() if elements else ""
    
    # 5.3.(3,4)
    def open_withdraw(self):
        """открывает форму снятия"""
        self.click(self.WITHDRAW_TAB)

    def withdraw(self, amount):
        """выполняет снятие"""
        self.fill(self.AMOUNT, amount)
        self.click(self.SUBMIT)
        
        