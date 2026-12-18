from selenium.webdriver.common.by import By

from config import LOGIN_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    """страница авторизации."""
    
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN = (By.XPATH, "//button[normalize-space()='Login']")
    #4.2
    DESCRIPTION = (By.ID, "formly_1_input_username_0")
    SUCCESS_MESSAGE = (By.XPATH, "//p[normalize-space(.)=\"You're logged in!!\"]")
    #4.3
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".alert-danger")
    #4.4
    LOGOUT = (By.LINK_TEXT, "Logout")
    
    def open(self):
        """открывает страницу авторизации."""
        super().open(LOGIN_URL)
        return self

    #4.1
    def is_username_displayed(self):
        """проверяет поля имени"""
        return self.wait_visible(self.USERNAME).is_displayed()

    def is_password_displayed(self):
        """проверяет поля пароля"""
        return self.wait_visible(self.USERNAME).is_displayed()

    def is_login_enabled(self):
        """проверяет доступность кнопки"""
        return self.enabled(self.LOGIN)
    
    #4.2
    def login(self, username, password, description):
        """авторизация пользователя"""
        self.wait_visible(self.USERNAME)

        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.fill(self.DESCRIPTION, description)

        self.click(self.LOGIN)
        
    def success_message(self):
        """возвращает сообщение об успешной авторизации"""
        return self.wait_visible(self.SUCCESS_MESSAGE).text.strip()
    
    #4.3
    def error_message(self):
        """возвращает ошибку авторизации"""
        return self.wait_visible(self.ERROR_MESSAGE).text.strip()
    
    #4.4
    def logout(self):
        """выход из аккаунта"""
        self.wait_visible(self.LOGOUT).click()
        