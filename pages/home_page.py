from selenium.webdriver.common.by import By

from config import BASE_URL
from pages.base_page import BasePage
from pages.membership_page import MembershipPage

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage(BasePage):
    """главная страница"""
    
    #1.1
    HEADER = (By.TAG_NAME, "header")
    NAVIGATION = (By.CSS_SELECTOR, "header nav")
    FOOTER = (By.TAG_NAME, "footer")
    JOIN_NOW = (By.LINK_TEXT, "Join Now")
    COURSES = (By.XPATH, "//*[normalize-space(text())='Popular Courses']")
    #1.2
    HEADER_ITEMS = (By.CSS_SELECTOR, "a, button")
    #1.3
    COURSE_TITLES = (By.XPATH, "//section[.//*[normalize-space(text())='Popular Courses']]//h3")
    COURSE_LINKS = (By.XPATH, "//section[.//*[normalize-space(text())='Popular Courses']]//a[contains(., 'Learn more')]")
    #1.4
    FOOTER_TITLES = (By.CSS_SELECTOR, "footer h4")
    FOOTER_LINKS = (By.CSS_SELECTOR, "footer a")
    #3
    MEMBERSHIP = (By.XPATH, "//header//nav//a[normalize-space(.)='Lifetime Membership']")
    
    def open(self):
        """открывает главную страницу"""
        super().open(BASE_URL)
        return self
    
    #1.1
    def is_header_displayed(self):
        """проверка хедера"""
        return self.displayed(self.HEADER)
    
    def is_navigation_displayed(self):
        """проверяет меню"""
        return self.displayed(self.NAVIGATION)

    def is_join_now_displayed(self):
        """проверяет кнопку регистрации"""
        return self.displayed(self.JOIN_NOW)
    
    def is_courses_displayed(self):
        """проверяет блок курсов"""
        self.scroll_to(self.COURSES)
        return self.wait_visible(self.COURSES).is_displayed()
    
    def is_footer_displayed(self):
        """проверяет футер"""
        return self.displayed(self.FOOTER)
    
    #1.2
    def header_menu(self):
        """возвращает навигацию хедера"""
        header = self.find(self.HEADER)
        elements = header.find_elements(*self.HEADER_ITEMS)

        result = []

        for element in elements:
            if element.is_displayed():
                name = element.text.strip().rstrip("▾").strip()

                if name:
                    result.append(name)

        return result
    
    #1.3
    def course_titles(self):
        """возвращает заголовки курсы"""
        self.scroll_to(self.COURSE_TITLES)

        elements = self.wait_all_visible(self.COURSE_TITLES)

        return [element.text.strip() for element in elements]
    
    def course_links(self):
        """возвращает ссылки курсов"""
        self.scroll_to(self.COURSE_LINKS)
        elements = self.wait_all_visible(self.COURSE_LINKS)
                
        return [
            element.get_attribute("href")
            for element in elements
        ]
        
    #1.4
    def footer_titles(self):
        """возвращает заголовки футера"""
        self.scroll_to(self.FOOTER_TITLES)
        elements = self.wait_all_visible(self.FOOTER_TITLES)

        return [element.text.strip() for element in elements]
    
    def footer_links(self):
        """возвращает ссылоки футера"""
        self.scroll_to(self.FOOTER_LINKS)
        elements = self.wait_all_visible(self.FOOTER_LINKS)

        return [element.text.strip() for element in elements]
    
    #2
    def is_navigation_in_viewport(self):
        """проверяет меню на экране"""
        return self.is_in_viewport(self.NAVIGATION)
    
    def scroll_to_footer(self):
        """прокручивает к футеру"""
        self.scroll_to(self.FOOTER)
        
    #3
    def open_membership(self):
        """переходит на Membership"""
        self.click(self.MEMBERSHIP)
        return MembershipPage(self.driver)