from selenium import webdriver

class DriverFactory:
    """создание страницы"""
    
    @staticmethod #для вызова без экземпляра
    def create_driver():
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        
        options.add_experimental_option(#при регистрации вылетает google менеджер паролей
            "prefs",
            {"profile.password_manager_leak_detection": False}
        )
        
        return webdriver.Chrome(options = options)
    