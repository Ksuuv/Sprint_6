from selenium.webdriver.common.by import By


class GeneralLocators:
    
    BTN_TO_ORDER_TOP = By.XPATH, '//*[contains(@class,"Button_Button") and text()="Заказать"]'
    BTN_TO_ORDER_BOTTOM = By.XPATH, '//*[contains(@class,"Button_Middle") and text()="Заказать"]'
    BTN_APPLY_COOKIES = By.XPATH, '//*[@id="rcc-confirm-button"]'
