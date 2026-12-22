from selenium import webdriver

class DriverFactory:
    """создание страницы"""
    
    @staticmethod
    def create_driver():
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        
        #при регистрации вылетает google менеджер паролей
        options.add_experimental_option(
            "prefs",
            {"profile.password_manager_leak_detection": False}
        )
        
        return webdriver.Chrome(options = options)
    