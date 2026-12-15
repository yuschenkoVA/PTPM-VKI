from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:


    URL = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"

    # --- Локаторы (приватные кортежи By) ---
    _FIRST_INPUT = (By.CSS_SELECTOR, "input[ng-model='first']")
    _SECOND_INPUT = (By.CSS_SELECTOR, "input[ng-model='second']")
    _OPERATION_SELECT = (By.CSS_SELECTOR, "select[ng-model='op']")
    _RESULT = (By.CSS_SELECTOR, "span[ng-bind='result']")
    _GO_BUTTON = (By.CSS_SELECTOR, "button[ng-click='calculate()']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.driver.get(self.URL)



    def enter_first_number(self, value):

        field = self.wait.until(EC.element_to_be_clickable(self._FIRST_INPUT))
        field.clear()
        field.send_keys(str(value))

    def enter_second_number(self, value):

        field = self.wait.until(EC.element_to_be_clickable(self._SECOND_INPUT))
        field.clear()
        field.send_keys(str(value))

    def select_operation(self, op):

        from selenium.webdriver.support.ui import Select
        select = Select(self.wait.until(EC.element_to_be_clickable(self._OPERATION_SELECT)))
        select.select_by_value(op)

    def click_go(self):

        self.wait.until(EC.element_to_be_clickable(self._GO_BUTTON)).click()

    def get_result(self):

        return self.wait.until(EC.visibility_of_element_located(self._RESULT)).text



    def calculate(self, first, second, operation):

        self.enter_first_number(first)
        self.enter_second_number(second)
        self.select_operation(operation)
        self.click_go()
        return self.get_result()