import pytest
import allure
import datetime
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import ORDER_DATASETS

class TestOrder:
    @allure.title('Проверка оформления заказа через кнопку в заголовке')
    @allure.description("Проверяем успешное оформление заказа через кнопку в заголовке, двумя наборами данных из data ORDER_DATASETS")
    @pytest.mark.parametrize("ORDER_DATASETS", ORDER_DATASETS)
    def test_order_header_btn(self, driver, ORDER_DATASETS):
        main_page = MainPage(driver)
        main_page.open()

        main_page.click_order_header_btn()
        
        order_page = OrderPage(driver)

        order_page.fill_personal_info(
            name=ORDER_DATASETS["name"],
            surname=ORDER_DATASETS["surname"],
            address=ORDER_DATASETS["address"],
            metro_station=ORDER_DATASETS["metro"],
            phone=ORDER_DATASETS["phone"]
        )

        today = datetime.date.today().strftime("%d.%m.%Y")
        order_page.fill_rental_info(
            date=today,
            rental_period=ORDER_DATASETS["rental_period"],
            color=ORDER_DATASETS["color"],
            comment=ORDER_DATASETS["comment"]
        )
        assert order_page.is_order_successful(), "Заказ не был оформлен успешно"

    @allure.title('Проверка оформления заказа через кнопку на странице')
    @allure.description("Проверяем успешное оформление заказа через кнопку в теле страницы, двумя наборами данных из data ORDER_DATASETS")
    @pytest.mark.parametrize("ORDER_DATASETS", ORDER_DATASETS)
    def test_order_bottom_btn(self, driver, ORDER_DATASETS):
        main_page = MainPage(driver)
        main_page.open()
        
        main_page.click_order_bottom_btn()

        order_page = OrderPage(driver)

        order_page.fill_personal_info(
            name=ORDER_DATASETS["name"],
            surname=ORDER_DATASETS["surname"],
            address=ORDER_DATASETS["address"],
            metro_station=ORDER_DATASETS["metro"],
            phone=ORDER_DATASETS["phone"]
        )

        today = datetime.date.today().strftime("%d.%m.%Y")
        order_page.fill_rental_info(
            date=today,
            rental_period=ORDER_DATASETS["rental_period"],
            color=ORDER_DATASETS["color"],
            comment=ORDER_DATASETS["comment"]
        )
        assert order_page.is_order_successful(), "Заказ не был оформлен успешно"