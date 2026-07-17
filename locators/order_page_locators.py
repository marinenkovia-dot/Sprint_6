from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Форма "Для кого самокат"
    NAME_FIELD = By.XPATH, "//input[@placeholder='* Имя']"
    SURNAME_FIELD = By.XPATH, "//input[@placeholder='* Фамилия']"
    ADDRESS_FIELD = By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"
    METRO_FIELD = By.XPATH, "//input[@placeholder='* Станция метро']"
    METRO_OPTION = By.XPATH, "//div[contains(@class, 'select-search__select')]//div[text()='{}']"
    PHONE_FIELD = By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"
    NEXT_BUTTON = By.XPATH, "//button[text()='Далее']"

    # Форма "Про аренду"
    DATE_FIELD = By.XPATH, "//input[@placeholder='* Когда привезти самокат']"
    RENTAL_PERIOD = By.XPATH, "//div[@class='Dropdown-control']"
    RENTAL_OPTION = By.XPATH, "//div[contains(@class, 'Dropdown-option') and text()='{}']"
    COLOR_BLACK = By.ID, "black"
    COLOR_GREY = By.ID, "grey"
    COMMENT_FIELD = By.XPATH, "//input[@placeholder='Комментарий для курьера']"
    ORDER_BUTTON = By.XPATH, "//div[contains(@class,'Order_Buttons')]//button[text()='Заказать']"
    CONFIRM_ORDER_BUTTON = By.XPATH, "//button[text()='Да']"

    # Всплывающее окно с подтверждением
    ORDER_SUCCESS_TEXT = By.XPATH, "//div[contains(@class, 'Order_ModalHeader__3FDaJ') and text()='Заказ оформлен']"