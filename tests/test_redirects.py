import allure
from pages.main_page import MainPage
from selenium.webdriver.support.wait import WebDriverWait
from data import BASE_URL, DZEN_URL

class TestRedirects:
    @allure.title('Проверка перехода по нажатию на логотип Самокат')
    @allure.description('Тест проверяет, что клик на логотип Самоката открывает главную страницу')
    def test_scooter_logo_redirects_to_main(self, driver):
        main_page = MainPage(driver)
        main_page.open()

        main_page.click_order_header_btn()

        main_page.click_scooter_logo()

        assert driver.current_url == BASE_URL, \
            f"Ожидался URL: {BASE_URL}, получен: {driver.current_url}"

    @allure.title('Проверка перехода по нажатию на логотип Яндекс')
    @allure.description('Тест проверяет, что клик на логотип Яндекса, в новом окне через редирект открывает главную страницу Дзена')
    def test_yandex_logo_redirects_to_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        
        main_page.click_yandex_logo()

        driver.implicitly_wait(5)

        windows = driver.window_handles
        driver.switch_to.window(windows[1])
        WebDriverWait(driver, 15).until(lambda d: DZEN_URL in d.current_url)

        current_url = driver.current_url
        assert DZEN_URL in current_url, f"Ожидался редирект на Дзен, получен URL: {current_url}"