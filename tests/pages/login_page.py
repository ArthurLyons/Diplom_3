import allure
from tests.pages.base_page import BasePage
from tests.locators.login_page_locators import LoginPageLocators as LP

class LoginPage(BasePage):

    @allure.step('Войти в аккаунт')
    def login_user(self, email, password):
        self.find_element_with_wait(LP.LOGIN_PAGE_HEADER)
        self.add_text(LP.EMAIL_INPUT, email)
        self.add_text(LP.PASSWORD_INPUT, password)
        #Безопасно кликаем, т.к. оверлей наглухо перекрывает кнопку
        self.safe_click(LP.LOGIN_BTN)