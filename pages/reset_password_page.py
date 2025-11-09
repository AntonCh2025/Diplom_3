import allure

import locators.reset_password_page_locators as RP
from data.urls import Url
from pages.base_page import BasePage


class ResetPasswordPage(BasePage):

    @allure.step("Открыть страницу восстановления пароля - ввод нового пароляи кода из письма")
    def open(self):
        self.open_url(Url.RESET_PAGE)

    @allure.step("Ввести новый пароль")
    def fill_new_password(self, new_password):
        self.fill_input(RP.PASSWORD_INPUT, new_password)

    @allure.step("Ввести код из письма")
    def fill_code(self, code):
        self.fill_input(RP.CODE_INPUT, code)

    @allure.step("Нажать кнопку Сохранить")
    def save_button_click(self):
        self.element_click(RP.SAVE_BUTTON)

    @allure.step("Нажать элемент Показать пароль")
    def show_password_element_click(self):
        self.wait_divs_invisible()
        self.element_click(RP.SHOW_PASSWORD_EYE)

    @allure.step("Проверить, что открылась страница установки нового пароля")
    def reset_page_is_opened(self):
        self.wait_for_element(RP.CODE_INPUT)
        current_url = self.get_current_url()
        return current_url == Url.RESET_PAGE

    @allure.step("Проверить, что пароль стал видимым")
    def new_password_is_visible(self):
        return self.input_type_is_text(RP.PASSWORD_INPUT)
