import allure
import time

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains

import locators.base_page_locators as BP


class BasePage:

    def __init__(self, driver):
        self.driver = driver
    
    def wait_divs_invisible(self):
        try:
            self.wait_for_element_invisible(BP.FIRST_MODAL_FAILS_SOME_ELEMENTS_CLICK)
            self.wait_for_element_invisible(BP.SECOND_MODAL_THAT_FAILS_SOME_ELEMENTS_CLICK)
        except TimeoutException:
            pass

    def element_click(self, locator):
        WebDriverWait(self.driver, 3).until(EC.element_to_be_clickable(locator))
        self.driver.find_element(*locator).click()

    def fill_input(self, locator, text):
        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))
        self.driver.find_element(*locator).send_keys(text)

    def scroll_to_page_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_element_into_view(self, locator):
        self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", self.driver.find_element(*locator))

    def open_url(self, url):
        self.driver.get(url)

    def get_current_url(self):
        return self.driver.current_url

    def get_element_text(self, locator):
        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator).text
    
    def element_is_displayed(self, locator):
        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator).is_displayed()

    def element_is_invisible(self, locator):
        WebDriverWait(self.driver, 5).until(EC.invisibility_of_element_located(locator))
        return not self.driver.find_element(*locator).is_displayed()
    
    def element_text_matches(self, locator, text):
        return self.get_element_text(locator) == text
    
    def switch_to_new_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[1])
    
    def page_is_opened(self, url):
        current_url = self.get_current_url()
        return current_url == url

    def wait_for_element(self, locator):
        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))

    def wait_for_element_invisible(self, locator):
        WebDriverWait(self.driver, 5).until(EC.invisibility_of_element(locator))

    def wait_for_element_text(self, locator, text):
        WebDriverWait(self.driver, 5).until(EC.text_to_be_present_in_element(locator, text))

    def input_type_is_text(self, locator):
        input_type = self.driver.find_element(*locator).get_property("type")
        return input_type == 'text'

    @allure.step("Нажать на кнопку Конструктор")
    def constructor_button_click(self):
        self.wait_divs_invisible()
        self.element_click(BP.CONSTRUCTOR_BUTTON)

    @allure.step("Нажать на кнопку Лента заказов")
    def feed_button_click(self):
        self.wait_divs_invisible()
        self.element_click(BP.FEED_BUTTON)

    @allure.step("Нажать на логотип Бургер")
    def burger_logo_click(self):
        self.element_click(BP.BURGER_LOGO)

    @allure.step("Нажать на кнопку Личный кабинет")
    def profile_button_click(self):
        self.wait_divs_invisible()
        self.element_click(BP.PROFILE_BUTTON)

    @allure.step("Перетащить ингредиент в корзину")
    def drag_and_drop_element(self, element, drop_to):
        
        def drag_and_drop_js(driver, source, target):
            js_script = """
            function simulateDragDrop(sourceNode, destinationNode) {
                var EVENT_TYPES = {
                    DRAG_END: 'dragend',
                    DRAG_START: 'dragstart',
                    DROP: 'drop'
                }

                function createCustomEvent(type) {
                    var event = new CustomEvent("CustomEvent")
                    event.initCustomEvent(type, true, true, null)
                    event.dataTransfer = {
                        data: {
                        },
                        setData: function(type, val) {
                            this.data[type] = val
                        },
                        getData: function(type) {
                            return this.data[type]
                        }
                    }
                    return event
                }

                function dispatchEvent(node, type, event) {
                    if (node.dispatchEvent) {
                        return node.dispatchEvent(event)
                    }
                    if (node.fireEvent) {
                        return node.fireEvent("on" + type, event)
                    }
                }

                var event = createCustomEvent(EVENT_TYPES.DRAG_START)
                dispatchEvent(sourceNode, EVENT_TYPES.DRAG_START, event)

                var dropEvent = createCustomEvent(EVENT_TYPES.DROP)
                dropEvent.dataTransfer = event.dataTransfer
                dispatchEvent(destinationNode, EVENT_TYPES.DROP, dropEvent)

                var dragEndEvent = createCustomEvent(EVENT_TYPES.DRAG_END)
                dragEndEvent.dataTransfer = event.dataTransfer
                dispatchEvent(sourceNode, EVENT_TYPES.DRAG_END, dragEndEvent)
            }

            simulateDragDrop(arguments[0], arguments[1]);
            """
            
            driver.execute_script(js_script, source, target)

        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(element))
        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(drop_to))
        source = self.driver.find_element(*element)
        target = self.driver.find_element(*drop_to)

        drag_and_drop_js(driver=self.driver,source=source, target=target)
