from selenium.webdriver.common.by import By
from tests.locators.header_locators import HeaderLocators as HL

class LoginPageLocators(HL):
    LOGIN_PAGE_HEADER = By.XPATH, "//h2[text()='Вход']"
    LOGIN_BTN = By.XPATH, "//button[text()='Войти']"
    EMAIL_INPUT = By.XPATH, "//input[@type='text']"
    PASSWORD_INPUT = By.XPATH, "//input[@type='password']"