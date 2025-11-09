from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.reset_password_page import ResetPasswordPage
from data.emails_and_passwords import *

import pytest
import allure
import time

class TestProfilePage:

    @allure.title("Проверка входа в личный кабинет")
    def test_profile_page_correct_email_profile_opened(self, browser, new_user):
        # Открыть главную страницу
        main_page = MainPage(browser)
        main_page.open()
        # Нажать на кнопку Войти в аккаунт
        main_page.enter_account_button_click()
        # Ввести почту и пароль, нажать кнопку Войти
        login_page = LoginPage(browser)
        login_page.fill_email_and_password(new_user["email"], new_user["password"])
        login_page.enter_button_click()
        # Нажать на кнопку Личный кабинет
        main_page = MainPage(browser)
        main_page.profile_button_click()
        # Проверить, что открылся профиль
        profile_page = ProfilePage(browser)
        assert profile_page.profile_page_is_opened()

    @allure.title("Проверка открытия истории заказов")
    def test_profile_page_open_orders_history(self, browser, new_user):
        # Открыть главную страницу
        main_page = MainPage(browser)
        main_page.open()
        # Нажать на кнопку Войти в аккаунт
        main_page.enter_account_button_click()
        # Ввести почту и пароль, нажать кнопку Войти
        login_page = LoginPage(browser)
        login_page.fill_email_and_password(new_user["email"], new_user["password"])
        login_page.enter_button_click()
        # Нажать на кнопку Личный кабинет
        main_page = MainPage(browser)
        main_page.profile_button_click()
        profile_page = ProfilePage(browser)
        # Нажать на кнопку История заказов
        profile_page.orders_history_click()
        # Проверить, что открылась история заказов
        assert profile_page.orders_history_is_opened()

    @allure.title("Проверка выхода из аккаунта")
    def test_profile_page_exit_click(self, browser, new_user):
        # Открыть главную страницу
        main_page = MainPage(browser)
        main_page.open()
        # Нажать на кнопку Войти в аккаунт
        main_page.enter_account_button_click()
        # Ввести почту и пароль, нажать кнопку Войти
        login_page = LoginPage(browser)
        login_page.fill_email_and_password(new_user["email"], new_user["password"])
        login_page.enter_button_click()
        # Нажать на кнопку Личный кабинет
        main_page = MainPage(browser)
        main_page.profile_button_click()
        profile_page = ProfilePage(browser)
        # Нажать на кнопку Выход
        profile_page.exit_click()
        # Проверить, что открылась страница входа
        login_page = LoginPage(browser)
        assert login_page.login_page_is_opened()
