from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class SampleFormPage(BasePage):
    """страница регистрации"""
    
    #5.1
    FIRSTNAME = (By.ID, "firstName")
    LASTNAME = (By.ID, "lastName")
    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "password")
    HOBBIES = (By.CSS_SELECTOR, "input[name='hobbies']")
    GENDER = (By.ID, "gender")
    ABOUT = (By.ID, "about")
    REGISTER = (By.TAG_NAME, "button")
    SUCCESSMESSAGE = (By.ID, "successMessage")

    def fill_valid_data(self, first_name, last_name, email, password):
        """заполняет форму"""
        self.wait_visible(self.FIRSTNAME)
        
        self.fill(self.FIRSTNAME, first_name)
        self.fill(self.LASTNAME, last_name)
        self.fill(self.EMAIL, email)
        self.fill(self.PASSWORD, password)
        
    def hobbies(self):
        """возвращает хобби"""
        elements = self.wait_all_visible(self.HOBBIES)
        
        return [
            element.get_attribute("value")
            for element in elements]
    
    def select_hobby(self, name):
        """выбирает хобби"""
        locator = (By.CSS_SELECTOR, f"input[value='{name}']")

        element = self.wait_visible(locator)

        if not element.is_selected():
            element.click()
    
    def select_gender(self, gender):
        """выбирает пол"""
        element = self.wait_visible(self.GENDER)
        Select(element).select_by_value(gender)
        
    def enter_about(self, value):
        """заполняет о себе"""
        self.fill(self.ABOUT, value)

    def register(self):
        """отправляет форму"""
        self.click(self.REGISTER)
    
    def success_message(self):
        """возвращает сообщение о регистрации"""
        return self.wait_visible(self.SUCCESSMESSAGE).text.strip()