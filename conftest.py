import pytest
from selenium import webdriver
from pages.basee_page import BasePage
from locators.general_locators import GeneralLocators
import urls


@pytest.fixture(scope='function')
def driver():
    driver = webdriver.Firefox()
    driver.get(urls.main_page_url)
    cookies = BasePage(driver)
    cookies.click_to_cookies_btn()
    yield driver
    driver.quit()
