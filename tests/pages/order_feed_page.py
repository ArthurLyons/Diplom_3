import allure
from tests.pages.base_page import BasePage
from tests.locators.header_locators import HeaderLocators as HL
from tests.locators.order_feed_page_locators import OrderFeedPageLocators as OL

class OrderListPage(BasePage):

    @allure.step('Клик на "Конструктор"')
    def click_to_constructor(self):
        self.safe_click(HL.CONSTRUCTOR_BTN)

    @allure.step('Чек верного перехода в "Ленту заказов"')
    def check_transition_to_orders_list_page(self):
        return self.find_element_with_wait(OL.ORDER_FEED_HEADER)

    @allure.step('Чек, что заказ поступил в работу')
    def check_order_in_work(self, order):
        return self.wait_text_in_element(OL.ORDER_IN_WORK_LIST_ITEM, f'0{order}')

    @allure.step('Получаем кол-во заказов всего')
    def get_total_orders_count(self):
        return self.get_text(OL.TOTAL_ORDER_COUNT)

    @allure.step('ППолучаем кол-во заказов за сегодня')
    def get_today_orders_count(self):
        return self.get_text(OL.TODAY_ORDERS_COUNT)