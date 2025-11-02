import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from locators.general_locators import GeneralLocators
from locators.main_page_locators import MainPageLocators
from locators.redirects_locators import RedirectsLocators


class BasePage():
    
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(self.driver, self.timeout)

    @allure.step('Открытие урла')
    def open_url(self, url):
        self.driver.get(url)

    @allure.step('Поиск элемента с ожиданием')
    def find_element_with_wait(self, locator):
        self.wait.until(ec.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step('Клик на элемент')
    def click_to_element(self, element):
        self.wait.until(ec.visibility_of_element_located(element))
        self.driver.find_element(*element).click()
    
    @allure.step('Заполнение поля текстом')
    def send_keys(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    @allure.step('Извлечение текста из элемента')
    def get_text(self, locator):
        return self.find_element_with_wait(locator).text

    @allure.step('Скролл до элемента')
    def scroll_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        self.find_element_with_wait(locator)

    @allure.step('Форматирование текста с одинаковыми локаторами')
    def format_locators(self, locator_1, num):
        method, locator = locator_1
        locator = locator.format(num)
        return method, locator
    
    @allure.step('Переход на последнюю открытую вкладку в браузере')
    def switch_to_last_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step('Клик на кнопку принятия куков')
    def click_to_cookies_btn(self):
        self.wait.until(ec.visibility_of_element_located(GeneralLocators.BTN_APPLY_COOKIES))
        self.driver.find_element(*GeneralLocators.BTN_APPLY_COOKIES).click()

    @allure.step('Скролл главной к вопросу номер 8')
    def scroll_to_last_q(self):
        element = self.driver.find_element(*MainPageLocators.ACCORDION_HEAD_8)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Клик на лого Скутер в хедере')
    def click_to_scooter(self):
        self.driver.find_element(*RedirectsLocators.IMG_LOGO_SCOOTER).click()

    @allure.step('Клик на лого Яндекс в хедере')
    def click_to_yandex(self):
        self.driver.find_element(*RedirectsLocators.IMG_LOGO_YANDEX).click()