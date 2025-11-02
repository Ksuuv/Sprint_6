import pytest
from selenium import webdriver
import urls


@pytest.fixture(scope='function')
def driver():
    driver = webdriver.Firefox()
    driver.get(urls.main_page_url)
    yield driver
    driver.quit()
