import pytest
import allure
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import MainPage
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from data import FAQ_QUESTIONS

class TestQuestions:
    @allure.title('Проверка раздела «Вопросы о важном»')
    @allure.description('Тест проверяет, что при клике на вопрос открывается соответствующий текст')
    @pytest.mark.parametrize("question_index, answer_index, expected_text", FAQ_QUESTIONS)
    def test_question_opens_correct_answer(self, driver, question_index, answer_index, expected_text):
        main_page = MainPage(driver)
        main_page.open()

        main_page.click_question(question_index)

        BasePage(driver).wait.until(EC.visibility_of_element_located((MainPageLocators.ANSWERS[answer_index])))
        actual_text = main_page.get_answer_text(answer_index)

        assert main_page.is_answer_displayed(answer_index), f"Ответ {answer_index} не отображается"
        assert actual_text == expected_text, f"Ожидался текст: {expected_text}, получен: {actual_text}"