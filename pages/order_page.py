import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):

    @allure.step('Заполнение формы заказа: Часть 1: "Для кого самокат"')
    def fill_personal_info(self, name, surname, address, metro_station, phone):
        self.send_keys(OrderPageLocators.NAME_FIELD, name)
        self.send_keys(OrderPageLocators.SURNAME_FIELD, surname)
        self.send_keys(OrderPageLocators.ADDRESS_FIELD, address)

        # Выбор станции метро
        self.send_keys(OrderPageLocators.METRO_FIELD, metro_station)
        self.click_element((OrderPageLocators.METRO_OPTION[0],
                OrderPageLocators.METRO_OPTION[1].format(metro_station)))

        self.send_keys(OrderPageLocators.PHONE_FIELD, phone)
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Заполнение формы заказа: Часть 2: "Про аренду"')
    def fill_rental_info(self, date, rental_period, color, comment):

        self.send_keys(OrderPageLocators.DATE_FIELD, date)

        if color == "black":
            self.click_element(OrderPageLocators.COLOR_BLACK)
        elif color == "grey":
            self.click_element(OrderPageLocators.COLOR_GREY)

        self.click_element(OrderPageLocators.RENTAL_PERIOD)
        rental_locator = (OrderPageLocators.RENTAL_OPTION[0],
                          OrderPageLocators.RENTAL_OPTION[1].format(rental_period))
        self.click_element(rental_locator)

        if comment:
            self.send_keys(OrderPageLocators.COMMENT_FIELD, comment)

        self.click_element(OrderPageLocators.ORDER_BUTTON)

        self.click_element(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    @allure.step('Проверка что заказ успешно сформирован')
    def is_order_successful(self):
        return self.find_element(OrderPageLocators.ORDER_SUCCESS_TEXT).is_displayed()