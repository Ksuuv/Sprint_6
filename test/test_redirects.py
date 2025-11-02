import allure
from pages.redirects_page import RedirectsPage
import urls


class TestRedirects:

    @allure.title('Тест на проверку редиректа на главную')
    def test_redirect_to_main_page(self, driver):
        redirects_page = RedirectsPage(driver)
        redirects_page.open_url(urls.order_page_url)
        redirects_page.find_title_on_order_page()
        redirects_page.click_to_logo_scooter()
        assert redirects_page.find_title_on_main_page()

    @allure.title('Тест на проверку редиректа на другую вкладку послке тапа на лого Яндекс')
    def test_redirect_yandex_image(self, driver):
        redirects_page = RedirectsPage(driver)
        redirects_page.click_to_logo_yandex()
        redirects_page.switch_to_last_window()
        assert redirects_page.find_search_btn_on_yandex_page()
