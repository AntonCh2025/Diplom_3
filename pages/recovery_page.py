import allure

import locators.recovery_page_locators as RP
from data.urls import Url
from pages.base_page import BasePage


class RecoveryPage(BasePage):
    
    @allure.step("Открыть страницу восстановления пароля")
    def open(self):
        self.open_url(Url.RECOVERY_PAGE)

    @allure.step("Ввести почту")
    def fill_email(self, email):
        self.fill_input(RP.EMAIL_INPUT, email)

    @allure.step("Нажать кнопку Восстановить")
    def recover_button_click(self):
        self.wait_divs_invisible()
        self.element_click(RP.RECOVER_BUTTON)

    @allure.step("Нажать ссылку Войти")
    def enter_link_click(self):
        self.element_click(RP.ENTER_LINK)

    @allure.step("Проверить, что открылась страница восстановления пароля")
    def recovery_page_is_opened(self):
        current_url = self.get_current_url()
        return current_url == Url.RECOVERY_PAGE
