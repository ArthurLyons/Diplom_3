import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from generator import Generator
from tests.pages.login_page import LoginPage
from tests.pages.main_page import MainPage
from urls import *
import allure

@pytest.fixture(params = ["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        options = ChromeOptions()
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--window-size=1920,1080')
        driver = webdriver.Chrome(options=options)
    else:
        options = FirefoxOptions()
        options.add_argument('--width=1920')
        options.add_argument('--height=1080')
        driver = webdriver.Firefox(options=options)
    yield driver
    driver.quit()

@pytest.fixture()
def create_user():
    with allure.step("Генерация тестового пользователя"):
        user_data = Generator.generate_user_data()
    with allure.step("Регистрация пользователя через API"):
        response = requests.post(f'{MAIN_PAGE_URL}/api{AUTH_API_URL}/register', json=user_data)
        token = response.json()['accessToken']
    yield user_data["email"], user_data["password"]
    with allure.step("Удаление пользователя через API"):
        requests.delete(f'{MAIN_PAGE_URL}/api{AUTH_API_URL}/user', headers={'Authorization': f'{token}'})

@pytest.fixture()
def login_user(create_user, driver):
    login_page = LoginPage(driver)
    login_page.go_to_url(LOGIN_PAGE_URL)
    email, password = create_user
    login_page.login_user(email, password)
    return login_page

@pytest.fixture()
def main_page_with_login(login_user):
    page = MainPage(login_user.driver)
    page.check_login_user()
    return page

@pytest.fixture()
def main_page_without_login(driver):
    page = MainPage(driver)
    page.go_to_url(MAIN_PAGE_URL)
    return page

@pytest.fixture()
def login_page(driver):
    page = LoginPage(driver)
    return page