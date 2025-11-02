import pytest
import allure
from pages.main_page import MainPage
from data import AnswersData


class TestMainPage:

    @allure.title('Тесты на проверку ответов на главной')
    @pytest.mark.parametrize('num', [0, 1, 2, 3, 4, 5, 6, 7])
    def test_questions(self, driver, num):
        main_page = MainPage(driver)
        main_page.scroll_to_last_q()
        main_page.click_to_question(num)
        main_page.get_answer_text(num)
        assert main_page.check_answer(num, AnswersData.answers_data[num])
