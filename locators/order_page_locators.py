from selenium.webdriver.common.by import By


class OrderPageLocators:

    INPUT_NAME = By.XPATH, '//*[@placeholder="* Имя"]'
    INPUT_LAST_NAME = By.XPATH, '//*[@placeholder="* Фамилия"]'
    INPUT_ADDRESS = By.XPATH, '//*[@placeholder="* Адрес: куда привезти заказ"]'
    INPUT_METRO = By.XPATH, '//*[@placeholder="* Станция метро"]'
    CEL_STATION_NAME = By.XPATH, '//*[contains(text(), "Лубянка")]'
    INPUT_PHONE = By.XPATH, '//*[@placeholder="* Телефон: на него позвонит курьер"]'
    BTN_NEXT = By.XPATH, '//*[contains(@class,"Button_Button") and text()="Далее"]'
    INPUT_DATE_WHEN = By.XPATH, '//*[@placeholder="* Когда привезти самокат"]'
    DROPDOWN_PERIOD = By.XPATH, '//*[@class="Dropdown-placeholder"]'
    CEL_PERIOD_2 = By.XPATH, '//*[@class="Dropdown-option" and text()="двое суток"]'
    CHB_COLOUR_BLACK = By.XPATH, '//*[@id="black"]'
    INPUT_COMMENT = By.XPATH, '//*[@placeholder="Комментарий для курьера"]'
    BTN_POPUP_YES = By.XPATH, '//*[contains(@class,"Button_Button") and text()="Да"]'
    TXT_POPUP_ORDER_DONE = By.XPATH, '//*[contains(@class, "Order_ModalHeader")]'
    POPUP_ORDER_DONE = By.XPATH, '//*[contains(@class, "Order_Modal_")]'
    TXT_ORDER_NUMBER = By.XPATH, '//*[contains(@class, "Order_Text")]'
    BTN_CHECK_STATUS = By.XPATH, '//*[contains(@class, "Button_Button") and text()="Посмотреть статус"]'
    BTN_TO_WATCH = By.XPATH, '//*[contains(@class, "Button_Button") and text()="Посмотреть"]'
