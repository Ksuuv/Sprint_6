from selenium.webdriver.common.by import By


class RedirectsLocators:

    IMG_LOGO_SCOOTER = By.XPATH, '//*[@alt="Scooter"]'
    IMG_LOGO_YANDEX = By.XPATH, '//*[contains(@class, "Header_LogoYandex")]'
    TXT_TITLE_ORDER_PAGE = By.XPATH, '//*[contains(@class,"Order_Header") and text()="Для кого самокат"]'
    TXT_HOME_TITLE = By.XPATH, '//*[contains(@class, "Home_Header")]'
    BTN_SEARCH = By.XPATH, '//*[@class="arrow__button"]'
    BTN_INSTALL = By.XPATH, '//*[@title="Установить"]'