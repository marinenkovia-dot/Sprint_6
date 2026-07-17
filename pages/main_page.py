from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from data import BASE_URL
import allure

class MainPage(BasePage):
    @allure.step('Открываем главную страницу')
    def open(self):
        self.driver.get(BASE_URL)

    @allure.step('Кликаем на кнопку заказать в заголовке')
    def click_order_header_btn(self):
        self.click_element(MainPageLocators.ORDER_HEADER_BTN)

    @allure.step('Кликаем на кнопку Заказать в теле страницы')
    def click_order_bottom_btn(self):
        element = self.find_element(MainPageLocators.ORDER_BOTTOM_BTN)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        self.click_element(MainPageLocators.ORDER_BOTTOM_BTN)

    @allure.step('Кликаем на вопрос "{question_index}"')
    def click_question(self, question_index):
        questions = MainPageLocators.QUESTIONS
        question_locator = questions[question_index]
        element = self.find_element(question_locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        self.click_element(questions[question_index])

    @allure.step('Получение текста ответа')
    def get_answer_text(self, answer_index):
        answers = MainPageLocators.ANSWERS
        return self.get_text(answers[answer_index])

    @allure.step('Кликаем на логотип Самокат')
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step('Кликаем на логотип Яндекс')
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

    @allure.step('Проверка, что ответ на вопрос {answer_index} отображается и содержит правильный текст')
    def is_answer_displayed(self, answer_index):
        answers = MainPageLocators.ANSWERS
        return self.find_element(answers[answer_index]).is_displayed()