import allure
from tests.pages.order_feed_page import OrderListPage

@allure.feature("Основная функциональность")
class TestMainFunctionality:

    @allure.story("Переход на страницу конструктора")
    @allure.title("Проверка перехода по кнопке 'Конструктор'")
    def test_click_and_check_transition_to_constructor(self, main_page_without_login):
        with allure.step("Клик на кнопку 'Лента заказов'"):
            main_page_without_login.click_to_orders_list()
        with allure.step("Переход в 'Конструктор'"):
            order_list_page = OrderListPage(main_page_without_login.driver)
            order_list_page.click_to_constructor()
        with allure.step("Проверка открытия конструктора"):
            assert main_page_without_login.check_transition_to_constructor_page()

    @allure.story("Модальное окно ингредиента")
    @allure.title("Проверка отображения модалки об ингредиенте")
    def test_click_to_ingredient_show_modal_ingredient_window(self, main_page_without_login):
        with allure.step("Клик по ингредиенту"):
            main_page_without_login.click_to_ingredient()
        with allure.step("Проверка отображения модального окна"):
            assert main_page_without_login.check_modal_window_ingredient_visibility()

    @allure.story("Модальное окно ингредиента")
    @allure.title("Проверка закрытия модального окна об ингредиенте")
    def test_close_modal_ingredient_window(self, main_page_without_login):
        with allure.step("Клик по ингредиенту"):
            main_page_without_login.click_to_ingredient()
        with allure.step("Закрытие модального окна"):
            main_page_without_login.close_modal_window_ingredient()
        with allure.step("Проверка закрытия модального окна"):
            assert main_page_without_login.check_modal_window_ingredient_invisibility()

    @allure.story("Счётчик ингредиентов")
    @allure.title("Изменение значения счётчика при перетаскивании в него ингредиента")
    def test_check_ingredient_counter_after_add_ingredient_in_basket(self, main_page_without_login):
        with allure.step("Добавление ингредиента в корзину"):
            main_page_without_login.add_ingredient_to_basket()
        with allure.step("Проверка изменения счётчика"):
            assert main_page_without_login.check_ingredient_counter_after_add_in_basket() == '2'