from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step('Ищем элемент "{locator}"')
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    #@allure.step('Ищем элементы {}')
    #def find_elements(self, locator):
        #return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step('Кликаем на локатор "{locator}"')
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step('Вводим в поле "{locator}" текст "{text}"')
    def send_keys(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step('Получаем текст "{locator}"')
    def get_text(self, locator):
        return self.find_element(locator).text

    @allure.step('Переключаемся на новое окно')
    def switch_to_new_window(self):
        current_window = self.driver.current_window_handle
        all_windows = self.driver.window_handles
        for window in all_windows:
            if window != current_window:
                self.driver.switch_to.window(window)
                break