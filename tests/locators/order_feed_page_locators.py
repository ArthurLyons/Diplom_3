from selenium.webdriver.common.by import By
from tests.locators.header_locators import HeaderLocators as HL

class OrderFeedPageLocators(HL):
    ORDER_FEED_HEADER = By.XPATH, "//h1[text()='Лента заказов']"
    TOTAL_ORDER_COUNT = By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p"
    TODAY_ORDERS_COUNT = By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p"
    ORDER_IN_WORK_LIST_ITEM = By.XPATH, "//ul[contains(@class, 'orderListReady')]/li"