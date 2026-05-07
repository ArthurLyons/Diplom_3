from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.common import TimeoutException
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver import ActionChains
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 12 #задержка для прогрузки мозилы
        self.wait = WebDriverWait(self.driver, self.timeout)

    @allure.step("Открываем страницу {url}")
    def go_to_url(self, url):
        self.driver.get(url)

    @allure.step("Кликаем по элементу {locator}")
    def click_to_element(self, locator):
        self.wait.until(expected_conditions.element_to_be_clickable(locator)).click()

    @allure.step("Вводим текст '{text}' в элемент {locator}")
    def add_text(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    @allure.step("Получаем текст из элемента {locator}")
    def get_text(self, locator):
        return self.find_element_with_wait(locator).text

    def find_element_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    def wait_until_invisible(self, locator):
        return self.wait.until(expected_conditions.invisibility_of_element_located(locator))

    @allure.step("Безопасный клик по элементу {click_locator}")
    def safe_click(self, click_locator, overlay_locator=None, retries=2):
        last_exception = None
        for attempt in range(retries):
            try:
                if overlay_locator:
                    self.wait.until(
                        expected_conditions.invisibility_of_element_located(overlay_locator)
                    )
                element = self.find_element_with_wait(click_locator)

                if self.driver.capabilities.get("browserName") == "firefox":
                    # Для Firefox сразу жмем через JS
                    self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                    self.driver.execute_script("arguments[0].click();", element)
                else:
                    # Для Chrome оставляем ActionChains
                    ActionChains(self.driver).move_to_element(element).click().perform()

                return True
            except Exception as e:
                last_exception = e
        raise TimeoutException(f"Ошибка клика на элемент {click_locator}") from last_exception

    def wait_change_text_in_element(self, locator, text):
        try:
            self.wait.until_not(expected_conditions.text_to_be_present_in_element(locator, text))
            return True
        except TimeoutException:
            return False

    def wait_text_in_element(self, locator, text):
        try:
            self.wait.until(expected_conditions.text_to_be_present_in_element(locator, text))
            return True
        except TimeoutException:
            return False

    def drag_and_drop(self, source, target):
        js_code = """
            const sourceNode = arguments[0];
            const destinationNode = arguments[1];

            if (!(sourceNode instanceof HTMLElement) || !(destinationNode instanceof HTMLElement)) {
                throw new Error("One or both arguments are not DOM elements");
            }

            const dataTransfer = new DataTransfer();

            const dragStartEvent = new DragEvent('dragstart', {
                bubbles: true,
                cancelable: true,
                dataTransfer
            });
            sourceNode.dispatchEvent(dragStartEvent);

            const dropEvent = new DragEvent('drop', {
                bubbles: true,
                cancelable: true,
                dataTransfer
            });
            destinationNode.dispatchEvent(dropEvent);

            const dragEndEvent = new DragEvent('dragend', {
                bubbles: true,
                cancelable: true,
                dataTransfer
            });
            sourceNode.dispatchEvent(dragEndEvent);
        """
        source = self.driver.find_element(*source)
        target = self.driver.find_element(*target)
        self.driver.execute_script(js_code, source, target)