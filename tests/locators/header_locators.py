from selenium.webdriver.common.by import By

class HeaderLocators:
    CONSTRUCTOR_BTN = By.XPATH, "//a/p[text()='Конструктор']"
    ORDER_FEED_BTN = By.XPATH, "//a/p[text()='Лента Заказов']"
    OVERLAY_LOCATOR = By.XPATH, "//div[contains(@class, 'modal_overlay')]"