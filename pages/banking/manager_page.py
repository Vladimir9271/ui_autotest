from selenium.webdriver.common.by import By

from pages.banking.banking import Banking


class ManagerPage(Banking):
    """cтраница менеджера"""
    
    #5.2
    ADD_CUSTOMER_TAB = (By.CSS_SELECTOR, "button[ng-click='addCust()']")
    FIRSTNAME = (By.CSS_SELECTOR, "input[ng-model='fName']")
    LASTNAME = (By.CSS_SELECTOR, "input[ng-model='lName']")
    POSTCODE = (By.CSS_SELECTOR, "input[ng-model='postCd']")
    OPEN_ACCOUNT_TAB = (By.CSS_SELECTOR, "button[ng-click='openAccount()']")
    CURRENCY = (By.ID, "currency")
    PROCESS = (By.XPATH, "//button[normalize-space()='Process']")
    # 5.3
    HOME = (By.XPATH, "//button[normalize-space()='Home']")
    # 5.4
    CUSTOMERS_TAB = (By.CSS_SELECTOR, "button[ng-click='showCust()']")
    SEARCH = (By.CSS_SELECTOR, "input[ng-model='searchCustomer']")
    CUSTOMER_ROWS = (By.TAG_NAME, "tr")
    
    #5.2.1
    def open_add_customer(self):
        """открывает форму нового клиента"""
        self.click(self.ADD_CUSTOMER_TAB)

    def add_customer(self, firstname, lastname, postcode):
        """добавляет нового клиента"""

        self.fill(self.FIRSTNAME, firstname)
        self.fill(self.LASTNAME, lastname)
        self.fill(self.POSTCODE, postcode)

        self.click(self.SUBMIT)

        return self.accept_alert()
    
    #5.2.2
    def open_add_account(self):
        """открывает форму создание счёта"""
        self.click(self.OPEN_ACCOUNT_TAB)
    
    def select_currency(self, currency):
        """выбирает валюту"""
        self.select_by_value(self.CURRENCY, currency)
    
    def add_account(self, firstname, lastname, currency):
        """открывает банковский счёт"""
        self.select_customer(firstname, lastname)
        self.select_currency(currency)
        self.click(self.PROCESS)
    
        return self.accept_alert()
    
    #5.3
    def open_bank_home(self):
        """возвращает в главное меню банка"""
        self.click(self.HOME)
        
    #5.4
    def open_customers(self):
        """открывает список клиентов"""
        self.click(self.CUSTOMERS_TAB)

    def search_customer(self, firstname):
        """поиск клиента"""
        self.fill(self.SEARCH, firstname)

    def customers(self):
        """возвращает имена и фамилии клиентов"""
        rows = self.find_all(self.CUSTOMER_ROWS)
        result = []

        for row in rows:
            cells = self.table_cells(row)
            result.append((cells[0].text, cells[1].text))

        return result

    def delete_customer(self, firstname, lastname):
        """удаляет указанного клиента"""
        locator = (
            By.XPATH,
            f"//tr[td[1]='{firstname}' and td[2]='{lastname}']"
            "//button[normalize-space()='Delete']"
        )

        self.click(locator)

    def clear_search(self):
        """очищает поле поиска"""
        self.wait_visible(self.SEARCH).clear()