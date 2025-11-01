import allure
from pages.basee_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    
    @allure.step('Клик на вопрос')
    def click_to_question(self, num):
        formated_q_locator = self.format_locators(MainPageLocators.ACCORDION_HEAD, num)
        self.click_to_element(formated_q_locator)

    @allure.step('Получение текста ответа на вопрос')
    def get_answer_text(self, num):
        formated_a_locator = self.format_locators(MainPageLocators.ACCORDION_PANEL, num)
        return self.get_text(formated_a_locator)

    @allure.step('Проверка корректности ответа')
    def check_answer(self, num, my_text):
        text = self.get_answer_text(num)
        return text == my_text
    
    @allure.step('Скролл к вопросу номер 8')
    def scroll_to_last_q(self):
        element = self.driver.find_element(*MainPageLocators.ACCORDION_HEAD_8)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)