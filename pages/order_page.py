import allure
from pages.basee_page import BasePage
from locators.order_page_locators import OrderPageLocators
from locators.general_locators import GeneralLocators
from selenium.webdriver.common.keys import Keys


class OrderPage(BasePage):
    
    @allure.step('Заполнение данных заказа на первой странице заказа')
    def set_first_page_info(self, data):
        self.send_keys(OrderPageLocators.INPUT_NAME, data['name'])
        self.send_keys(OrderPageLocators.INPUT_LAST_NAME, data['last_name'])
        self.send_keys(OrderPageLocators.INPUT_ADDRESS, data['address'])
        self.send_keys(OrderPageLocators.INPUT_METRO, data['metro'])
        self.click_to_element(OrderPageLocators.CEL_STATION_NAME)
        self.send_keys(OrderPageLocators.INPUT_PHONE, data['phone'])
        self.click_to_element(OrderPageLocators.BTN_NEXT)

    @allure.step('Заполнение данных заказа на второй странице заказа')
    def set_second_page_info(self, data):
        self.send_keys(OrderPageLocators.INPUT_DATE_WHEN, data['date'])
        self.send_keys(OrderPageLocators.INPUT_DATE_WHEN, Keys.ENTER)
        self.click_to_element(OrderPageLocators.DROPDOWN_PERIOD)
        self.click_to_element(OrderPageLocators.CEL_PERIOD_2)
        self.click_to_element(OrderPageLocators.CHB_COLOUR_BLACK)
        self.send_keys(OrderPageLocators.INPUT_COMMENT, data['comment'])
        self.click_to_element(GeneralLocators.BTN_TO_ORDER_BOTTOM)
        self.click_to_element(OrderPageLocators.BTN_POPUP_YES)
        self.find_element_with_wait(OrderPageLocators.TXT_POPUP_ORDER_DONE)

    @allure.step('Заполнение данных заказа двух страниц заказа')
    def set_all_pages_info(self, data):
        self.set_first_page_info(data)
        self.set_second_page_info(data)

    def get_text_from_popup(self):
        return self.get_text(OrderPageLocators.TXT_POPUP_ORDER_DONE)
    