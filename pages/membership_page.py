from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class MembershipPage(BasePage):
    """cтраница The Lifetime Membership Club"""
    
    #3
    HEADING = (By.TAG_NAME, "h1")

    def heading(self):
        """возвращает заголовок"""
        return self.wait_visible(self.HEADING).text.strip()