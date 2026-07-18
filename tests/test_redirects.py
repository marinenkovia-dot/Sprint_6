import allure
from pages.main_page import MainPage
from data import BASE_URL, DZEN_URL

class TestRedirects:
    @allure.title('Проверка перехода по нажатию на логотип Самокат')
    @allure.description('Тест проверяет, что клик на логотип Самоката открывает главную страницу')
    def test_scooter_logo_redirects_to_main(self, driver):
        main_page = MainPage(driver)
        main_page.open()

        main_page.click_order_header_btn()

        main_page.click_scooter_logo()

        assert main_page.current_url() == BASE_URL, \
            f"Ожидался URL: {BASE_URL}, получен: {main_page.current_url()}"

    @allure.title('Проверка перехода по нажатию на логотип Яндекс')
    @allure.description('Тест проверяет, что клик на логотип Яндекса, в новом окне через редирект открывает главную страницу Дзена')
    def test_yandex_logo_redirects_to_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        
        main_page.click_yandex_logo()

        main_page.switch_to_new_window()

        main_page.wait_element(lambda d: DZEN_URL in d.current_url)

        c_url = main_page.current_url()
        assert DZEN_URL in c_url, f"Ожидался редирект на Дзен, получен URL: {c_url}"