import allure

import locators.main_page_locators as MP
import locators.base_page_locators as BP
import locators.profile_page_locators as PP
from data.urls import Url
from pages.base_page import BasePage


class ProfilePage(BasePage):

    @allure.step("Открыть страницу профиля(Личный кабинет)")
    def open(self):
        self.open_url(Url.LOGIN_PAGE)

    @allure.step("Проверить, что страница профиля(Личный кабинет) открыта")
    def profile_page_is_opened(self):
        self.wait_for_element(PP.MENU_EXIT)
        return self.page_is_opened(Url.PROFILE_PAGE)

    @allure.step("Нажать кнопку История заказов")
    def orders_history_click(self):
        self.wait_divs_invisible()
        self.element_click(PP.MENU_ORDERS_HISTORY)

    @allure.step("Проверить, что история заказов открыта")
    def orders_history_is_opened(self):
        return self.page_is_opened(Url.ORDER_HISTORY)

    @allure.step("Нажать кнопку Выход")
    def exit_click(self):
        self.wait_divs_invisible()
        self.element_click(PP.MENU_EXIT)

    @allure.step("Проверить номер")
    def get_top_order_number(self):
        order_number = self.get_element_text(PP.LAST_ORDER_NUMBER).split('#0')[-1]
        return order_number
