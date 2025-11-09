from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.recovery_page import RecoveryPage
from pages.reset_password_page import ResetPasswordPage
from data.emails_and_passwords import *

import pytest
import allure


class TestPasswordRecovery:

    @allure.title("Проверка перехода на страницу восстановления пароля по кнопке «Восстановить пароль»")
    def test_password_recovery_link_click_page_opened(self, browser):
        # Перейти на страницу входа в аккаунт
        login_page = LoginPage(browser)
        login_page.open()
        # Нажать на ссылку Забыли пароль
        login_page.forgot_link_click()
        recovery_page = RecoveryPage(browser)
        # Проверить, что открылась страница восстановления пароля
        assert recovery_page.recovery_page_is_opened()

    @allure.title("Проверка открытия страницы ввода нового пароля после ввода почты и клика по кнопке «Восстановить»")
    def test_password_recovery_enter_email_recovery_button_click(self, browser):
        # Перейти на страницу восстановления пароля
        recovery_page = RecoveryPage(browser)
        recovery_page.open()
        # Заполнить почту
        recovery_page.fill_email(SOME_EMAIL)
        # Нажать кнопку Восстановить
        recovery_page.recover_button_click()
        reset_page = ResetPasswordPage(browser)
        # Проверить, что открылась страница сброса пароля
        assert reset_page.reset_page_is_opened()

    @allure.title("Проверка подсветки пароля при нажатии на 'Глаз'")
    def test_password_recovery_eye_click_shows_password(self, browser):
        # Открыть страницу восстанволения пароля
        recovery_page = RecoveryPage(browser)
        recovery_page.open()
        # Ввести почту и нажать кнопку Восстановить
        recovery_page.fill_email(SOME_EMAIL)
        recovery_page.recover_button_click()
        # Ввести новый пароль, на этом шаге пароль скрыт, у инпута тип password
        reset_page = ResetPasswordPage(browser)
        reset_page.fill_new_password(SOME_PASSWORD)
        # Нажать на "Глаз"
        reset_page.show_password_element_click()
        # Проверить, что пароль видимый(Тип инпута сменился на text)
        assert reset_page.new_password_is_visible()
