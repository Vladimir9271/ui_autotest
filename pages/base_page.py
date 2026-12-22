from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from config import TIMEOUT

class BasePage:
    """базовые мметоды страниц"""

    def __init__(self, driver: WebDriver):
        """конструктор"""
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def open(self, url):
        """открывает страницу"""
        self.driver.get(url)
        return self

    def find(self, locator) -> WebElement:
        """находит элемент"""
        return self.driver.find_element(*locator)

    def find_all(self, locator) -> list[WebElement]:
        """находит все элементы"""
        return self.driver.find_elements(*locator)

    def click(self, locator):
        """нажимает на элемент"""
        self.wait_visible(locator).click()

    def fill(self, locator, value):
        """заполняет поле ввода"""
        element = self.wait_visible(locator)
        element.clear()
        element.send_keys(str(value))

    def text(self, locator):
        """возвращает текст элемента"""
        return self.wait_visible(locator).text

    def displayed(self, locator):
        """проверяет отображение элемента"""
        return self.find(locator).is_displayed()

    # на основе паттерна Loadable Component
    def wait_visible(self, locator) -> WebElement:
        """ожидает отображения"""
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        
    def wait_all_visible(self, locator) -> list[WebElement]:
        """wait_visible для нескольких элементов"""
        return self.wait.until(
            EC.visibility_of_all_elements_located(locator)
        )
    
    def scroll_to(self, locator):
        """прокручивает страницу"""
        element = self.wait.until(
            EC.presence_of_element_located(locator)
        )
    
        ActionChains(self.driver).scroll_to_element(element).perform()
        
    #2
    def is_in_viewport(self, locator):
        """проверяет нахождение элемента в видимой области"""
        element = self.wait.until(
            EC.presence_of_element_located(locator)
        )

        return element.is_displayed() and self.driver.execute_script(
            """
            const rect = arguments[0].getBoundingClientRect();

            return (
                rect.top >= 0 &&
                rect.left >= 0 &&
                rect.bottom <= window.innerHeight &&
                rect.right <= window.innerWidth
            );
            """,
            element
        )
        
    def scroll_position(self):
        """возвращает где сейчас тест"""
        #количесто пикселей по вертикали
        return self.driver.execute_script("return window.scrollY;")

    def scroll_to_top(self):
        """прокручивает страницу до top 0"""
        self.driver.execute_script(
            "window.scrollTo({top: 0, behavior: 'instant'});"
        )
        
    #3
    def current_url(self):
        """возвращает текущий URL"""
        return self.driver.current_url
    
    #4.1
    def enabled(self, locator):
        """проверяет "задизейблен" ли элемент"""
        return self.wait_visible(locator).is_enabled()
    
    #5
    def accept_alert(self):
        """получает текст с alert"""
        alert = self.wait.until(EC.alert_is_present())
        message = alert.text
        alert.accept()

        return message