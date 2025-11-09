import allure

import locators.login_page_locators as LP
from data.urls import Url
from pages.base_page import BasePage
from data.emails_and_passwords import CORRECT_EMAIL, CORRECT_PASSWORD


class LoginPage(BasePage):
    
    @allure.step("Открыть страницу входа в аккаунт")
    def open(self):
        self.open_url(Url.LOGIN_PAGE)

    @allure.step("Нажать ссылку Восстановить пароль")
    def forgot_link_click(self):
        self.wait_divs_invisible()
        self.element_click(LP.FORGOT_LINK)

    def fill_email(self, email):
        self.fill_input(LP.EMAIL_INPUT, email)
    
    def fill_password(self, password):
        self.fill_input(LP.PASSWORD_INPUT, password)

    @allure.step("Ввести почту и пароль")
    def fill_email_and_password(self, email, password):
        self.fill_email(email)
        self.fill_password(password)

    @allure.step("Нажать кнопку Войти")
    def enter_button_click(self):
        self.wait_divs_invisible()
        self.element_click(LP.ENTER_BUTTON)

    @allure.step("Проверить, что открыта страница входа")
    def login_page_is_opened(self):
        self.wait_for_element(LP.ENTER_BUTTON)
        return self.page_is_opened(Url.LOGIN_PAGE)

    @allure.step("Залогинить пользователя")
    def login_user(self, user):
        self.open()
        self.fill_email_and_password(user["email"], user["password"])
        self.enter_button_click()
