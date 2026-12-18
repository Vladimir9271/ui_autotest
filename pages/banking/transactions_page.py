from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class TransactionsPage(BasePage):
    """страница транзакций"""
    
    TABLE = (By.TAG_NAME, "table")
    ROWS = (By.CSS_SELECTOR, "tbody tr")
    BACK = (By.CSS_SELECTOR, "button[ng-click='back()']")
    #5.3.7
    RESET = (By.CSS_SELECTOR, "button[ng-click='reset()']")

    def transactions(self):
        """возвращает транзакции"""
        self.wait_visible(self.TABLE)
        rows = self.find_all(self.ROWS)

        result = []

        for row in rows:
            cells = row.find_elements(By.TAG_NAME, "td")

            result.append(
                (int(cells[1].text), cells[2].text)
            )

        return result

    def wait_transaction(self, amount, transaction_type):
        """ожидает появления транзакции"""
        return self.wait.until(
            lambda _: (amount, transaction_type) in self.transactions()
        )

    def back(self):
        """возвращаетс к аккаунту"""
        self.click(self.BACK)
        
    def calculate_balance(self):
        """рассчитывает баланс"""
        balance = 0

        for amount, transaction_type in self.transactions():
            if transaction_type == "Credit":
                balance += amount
            elif transaction_type == "Debit":
                balance -= amount

        return balance
    
    #5.3.7
    def transactions_count(self):
        """возвращает количество транзакций"""
        return len(self.transactions())

    def reset(self):
        """очищает историю"""
        self.wait_visible(self.RESET)
        self.click(self.RESET)