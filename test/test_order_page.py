import pytest
import allure
from locators.general_locators import GeneralLocators
from pages.order_page import OrderPage
from data import OrderData


class TestOrderPage:

    @allure.title('Тесты на проверку заказа с двух кнопок "Заказать" на главной')
    @pytest.mark.parametrize('locator, order_data', 
                             [(GeneralLocators.BTN_TO_ORDER_TOP, OrderData.order_data_1),
                              (GeneralLocators.BTN_TO_ORDER_BOTTOM, OrderData.order_data_2)])
    def test_order_flow(self, driver, locator, order_data):
        order_page = OrderPage(driver)
        order_page.scroll_to_element(locator)
        order_page.click_to_element(locator)
        order_page.set_all_pages_info(order_data)
        txt_order_popup = order_page.get_text_from_popup()
        assert OrderData.order_done_text in txt_order_popup
