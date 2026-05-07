import allure
from tests.pages.order_feed_page import OrderListPage
from urls import *

@allure.feature("Функциональность ленты заказов")
class TestOrderFeedFunctionality:

    @allure.story("Переход на страницу ленты заказов")
    @allure.title("Переход на страницу ленты по кнопке 'Лента заказов'")
    def test_click_and_check_transition_to_orders_list(self, main_page_without_login):
        with allure.step("Клик на кнопку 'Лента заказов'"):
            main_page_without_login.click_to_orders_list()
        with allure.step("Проверка перехода на страницу ленты заказов"):
            order_list_page = OrderListPage(main_page_without_login.driver)
            assert order_list_page.check_transition_to_orders_list_page()

    @allure.story("Счётчики заказов")
    @allure.title("После оформления заказа, увеличивается счётчик за всё время")
    def test_total_orders_count_updates_after_order_created(self, main_page_with_login):
        with allure.step("Переход в ленту заказов и получение текущего счётчика"):
            main_page_with_login.click_to_orders_list()
            orders_list = OrderListPage(main_page_with_login.driver)
            total_orders_count_before_order = orders_list.get_total_orders_count()
        with allure.step("Создание нового заказа"):
            orders_list.click_to_constructor()
            main_page_with_login.create_order()
        with allure.step("Проверка увеличения счётчика"):
            main_page_with_login.click_to_orders_list()
            total_orders_count_after_order = orders_list.get_total_orders_count()
            assert total_orders_count_before_order < total_orders_count_after_order

    @allure.story("Счётчики заказов")
    @allure.title("После оформления заказа, увеличивается счётчик за сегодня")
    def test_today_orders_count_updates_after_order_created(self, main_page_with_login):
        with allure.step("Переход в ленту заказов и получение текущего счётчика"):
            main_page_with_login.click_to_orders_list()
            orders_list = OrderListPage(main_page_with_login.driver)
            today_orders_count_before_order = orders_list.get_today_orders_count()
        with allure.step("Создание нового заказа"):
            orders_list.click_to_constructor()
            main_page_with_login.create_order()
        with allure.step("Проверка увеличения счётчика"):
            main_page_with_login.click_to_orders_list()
            today_orders_count_after_order = orders_list.get_today_orders_count()
            assert today_orders_count_before_order < today_orders_count_after_order

    @allure.story("Отображение заказов в работе")
    @allure.title("После оформления заказа, номер заказа появился в списке заказов в работе")
    def test_new_order_added_to_in_progress_orders_list(self, main_page_with_login):
        with allure.step("Создание нового заказа"):
            order = main_page_with_login.create_order()
        with allure.step("Переход в ленту заказов"):
            order_page = OrderListPage(main_page_with_login.driver)
            order_page.go_to_url(ORDERS_FEED_PAGE)
        with allure.step("Проверка отображения заказа в разделе 'В работе'"):
            assert order_page.check_order_in_work(order)