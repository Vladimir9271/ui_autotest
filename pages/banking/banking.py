from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class Banking(BasePage):
    """базовые методы для банковских страниц"""

    CUSTOMER = (By.ID, "userSelect")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")

    def select_customer(self, firstname, lastname):
        """выбирает клиента"""
        element = self.wait_visible(self.CUSTOMER)
        Select(element).select_by_visible_text(
            f"{firstname} {lastname}"
        )

    def select_by_value(self, locator, value):
        """выбирает элемент по значению"""
        element = self.wait_visible(locator)
        Select(element).select_by_value(value)

    def table_cells(self, row):
        """возвращает ячейки строки таблицы"""
        return row.find_elements(By.TAG_NAME, "td")