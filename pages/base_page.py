from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import BASE_URL
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step('Получаем текущий URL')
    def current_url(self):
        return self.driver.current_url

    @allure.step('Ждём загрузку элемента')
    def wait_element(self, element):
        self.wait.until(EC.visibility_of_element_located(element))

    @allure.step('Открываем главную страницу')
    def open_url(self):
        self.driver.get(BASE_URL)

    @allure.step('Скролим до элемента')
    def scroll(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Ищем элемент "{locator}"')
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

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

    @allure.step('Ожидание, пока URL не будет содержать ожидаемый текст')
    def wait_url(self, expected_text):
        self.wait.until(lambda d: expected_text in d.current_url)