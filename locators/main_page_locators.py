from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопки заказа
    ORDER_HEADER_BTN = By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[contains(@class, 'Button_Button__ra12g') and text()='Заказать']"
    ORDER_BOTTOM_BTN = By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[contains(@class, 'Button_Button') and text()='Заказать']"

    # Логотипы
    SCOOTER_LOGO = By.XPATH, "//img[@alt='Scooter']"
    YANDEX_LOGO = By.XPATH, "//img[@alt='Yandex']"

    # Вопросы о важном
    QUESTION_0 = By.ID, "accordion__heading-0"
    QUESTION_1 = By.ID, "accordion__heading-1"
    QUESTION_2 = By.ID, "accordion__heading-2"
    QUESTION_3 = By.ID, "accordion__heading-3"
    QUESTION_4 = By.ID, "accordion__heading-4"
    QUESTION_5 = By.ID, "accordion__heading-5"
    QUESTION_6 = By.ID, "accordion__heading-6"
    QUESTION_7 = By.ID, "accordion__heading-7"

    ANSWER_0 = By.XPATH, "//div[@id='accordion__panel-0']/p"
    ANSWER_1 = By.XPATH, "//div[@id='accordion__panel-1']/p"
    ANSWER_2 = By.XPATH, "//div[@id='accordion__panel-2']/p"
    ANSWER_3 = By.XPATH, "//div[@id='accordion__panel-3']/p"
    ANSWER_4 = By.XPATH, "//div[@id='accordion__panel-4']/p"
    ANSWER_5 = By.XPATH, "//div[@id='accordion__panel-5']/p"
    ANSWER_6 = By.XPATH, "//div[@id='accordion__panel-6']/p"
    ANSWER_7 = By.XPATH, "//div[@id='accordion__panel-7']/p"

    # Списки вопросов и ответов
    QUESTIONS = [
        QUESTION_0, QUESTION_1, QUESTION_2, QUESTION_3,
        QUESTION_4, QUESTION_5, QUESTION_6, QUESTION_7
    ]

    ANSWERS = [
        ANSWER_0, ANSWER_1, ANSWER_2, ANSWER_3,
        ANSWER_4, ANSWER_5, ANSWER_6, ANSWER_7
    ]
