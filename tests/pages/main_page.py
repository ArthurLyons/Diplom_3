import allure
from tests.pages.base_page import BasePage
from tests.locators.header_locators import HeaderLocators as HL
from tests.locators.main_page_locators import MainPageLocators as MP
from urls import *

class MainPage(BasePage):

    @allure.step('Успешный логин, появилась кнопка создания заказа"')
    def check_login_user(self):
        return self.find_element_with_wait(MP.CREATE_ORDER_BTN)

    @allure.step('Клик на "Лента заказов"')
    def click_to_orders_list(self):
        self.safe_click(HL.ORDER_FEED_BTN, HL.OVERLAY_LOCATOR)

    @allure.step('Переход на вкладку на "Конструктор"')
    def check_transition_to_constructor_page(self):
        return self.find_element_with_wait(MP.CONSTRUCTOR_HEADER)

    @allure.step('Модальное окно отображается')
    def check_modal_window_ingredient_visibility(self):
        return self.find_element_with_wait(MP.INGREDIENT_MODAL_WINDOW)

    @allure.step('Закрытие модального окна')
    def close_modal_window_ingredient(self):
        self.safe_click(MP.CLOSE_MODAL_BTN)

    @allure.step('Модальное окно закрылось')
    def check_modal_window_ingredient_invisibility(self):
        return self.wait_until_invisible(MP.INGREDIENT_MODAL_WINDOW)

    @allure.step('Клик на ингредиент в конструкторе')
    def click_to_ingredient(self):
        self.safe_click(MP.INGREDIENT)

    @allure.step('Клик по кнопке "Оформить заказ"')
    def click_order_button(self):
        self.safe_click(MP.CREATE_ORDER_BTN, HL.OVERLAY_LOCATOR)

    @allure.step('Добавление ингредиента в заказ')
    def add_ingredient_to_basket(self):
        self.drag_and_drop(MP.INGREDIENT, MP.BASKET)

    @allure.step('Чек счётчика после добавления в заказ в конструкторе')
    def check_ingredient_counter_after_add_in_basket(self):
        self.wait_change_text_in_element(MP.INGREDIENT_COUNTER, '0')

        return self.get_text(MP.INGREDIENT_COUNTER)

    @allure.step('Создание заказа')
    def create_order(self):
        self.add_ingredient_to_basket()
        self.wait_until_invisible(HL.OVERLAY_LOCATOR)
        self.click_order_button()
        self.check_order_modal_window_visibility()
        self.wait_change_text_in_element(MP.ORDER_NUMBER, '9999')
        order_number = self.get_text(MP.ORDER_NUMBER)

        self.go_to_url(MAIN_PAGE_URL)
        return order_number

    @allure.step('Чек модального окна создания заказа')
    def check_order_modal_window_visibility(self):
        return self.find_element_with_wait(MP.ORDER_MODAL_WINDOW)