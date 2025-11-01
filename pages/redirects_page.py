import allure
from pages.basee_page import BasePage
from locators.redirects_locators import RedirectsLocators
from selenium.webdriver.support import expected_conditions as ec


class RedirectsPage(BasePage):

    @allure.step('Открытие урла')
    def open_url(self, url):
        self.driver.get(url)

    @allure.step('Поиск тайтла на странице заказа')
    def find_title_on_order_page(self):
        self.find_element_with_wait(RedirectsLocators.TXT_TITLE_ORDER_PAGE)

    @allure.step('Поиск тайтла на главной странице')
    def find_title_on_main_page(self):
        return self.find_element_with_wait(RedirectsLocators.TXT_HOME_TITLE)

    @allure.step('Клик на картинку с текстом Самокат на главной')
    def click_to_logo_scooter(self):
        self.wait.until(ec.visibility_of_element_located(RedirectsLocators.IMG_LOGO_SCOOTER))
        self.driver.find_element(*RedirectsLocators.IMG_LOGO_SCOOTER).click()

    @allure.step('Клик на картинку с текстом Яндекс на главной')
    def click_to_logo_yandex(self):
        self.wait.until(ec.visibility_of_element_located(RedirectsLocators.IMG_LOGO_YANDEX))
        self.driver.find_element(*RedirectsLocators.IMG_LOGO_YANDEX).click()

    @allure.step('Поиск кнопки Установить на попапе главной страницы Яндекса')
    def find_search_btn_on_yandex_page(self):
        return self.find_element_with_wait(RedirectsLocators.BTN_INSTALL)