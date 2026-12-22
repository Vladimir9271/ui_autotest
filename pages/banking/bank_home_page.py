from selenium.webdriver.common.by import By

from config import BANKING_URL
from pages.banking.banking import Banking
from pages.banking.sample_form_page import SampleFormPage
from pages.banking.manager_page import ManagerPage
from pages.banking.customer_page import CustomerPage


class BankHomePage(Banking):
    """главная страница банка"""
    
    #5.1
    SAMPLE_FORM = (By.XPATH, "//a[normalize-space()='Sample Form']")
    #5.2
    MANAGER_LOGIN = (By.XPATH, "//button[normalize-space()='Bank Manager Login']")
    #5.3
    CUSTOMER_LOGIN = (By.XPATH, "//button[normalize-space()='Customer Login']")
    
    def open(self):
        """открывает главную страницу"""
        super().open(BANKING_URL)
        return self
    
    #5.1
    def open_sample_form(self) -> SampleFormPage:
        """переходит к форме регистрации sample"""
        self.click(self.SAMPLE_FORM)

        return SampleFormPage(self.driver)
    
    #5.2
    def open_manager(self) -> ManagerPage:
        """переходит на страницу менеджера"""
        self.click(self.MANAGER_LOGIN)

        return ManagerPage(self.driver)
    
    #5.3
    def open_customer(self):
        """открывает лк клиента"""
        self.click(self.CUSTOMER_LOGIN)

        return CustomerPage(self.driver)