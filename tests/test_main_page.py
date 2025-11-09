import allure
import pytest

from pages.main_page import MainPage
from pages.feed_page import FeedPage
from pages.login_page import LoginPage


class TestMainPage:

    @allure.title("Проверка открытия ленты заказов при нажатии на кнопку Лента заказов")
    def test_main_page_order_list_open(self, browser):
        # Открыть главную страницу
        main_page = MainPage(browser)
        main_page.open()
        # Нажать на Ленту заказов
        main_page.feed_button_click()
        feed_page = FeedPage(browser)
        # Проверить, что открылась лента заказов
        assert feed_page.feed_page_is_opened()

    @allure.title("Проверка открытия конструктора при нажатии на кнопку Конструктор")
    def test_main_page_constructor_open(self, browser):
        # Перейти в ленту заказов
        feed_page = FeedPage(browser)
        feed_page.open()
        # Нажать на Конструктор
        feed_page.constructor_button_click()
        main_page = MainPage(browser)
        # Проверить, что открылся конструктор
        assert main_page.main_page_is_opened()

    @allure.title("Проверка открытия окна с информацией при нажатии на ингредиент")
    def test_main_page_ingredient_info_open(self, browser):
        # Открыть главную страницу
        main_page = MainPage(browser)
        main_page.open()
        # Нажать на ингредиент
        main_page.random_ingredient_click()
        # Проверить, что открылась информация об ингредиенте
        assert main_page.ingredient_info_opened()

    @allure.title("Проверка закрытия окна с информацией при нажатии на крестик")
    def test_main_page_ingredient_info_close(self, browser):
        # Открыть главную страницу
        main_page = MainPage(browser)
        main_page.open()
        # Нажать на ингредиент
        main_page.random_ingredient_click()
        # Нажать на кнопку закрытия информации об ингредиенте
        main_page.close_ingredient_details()
        # Проверить, что информация об ингредиенте закрылась
        assert main_page.ingredient_info_closed()

    @allure.title("Проверка увеличения счетчика при добавлении ингредиента в бургер")
    def test_main_page_add_ingredient_to_basket_counter_increased(self, browser):
        # Открыть главную страницу
        main_page = MainPage(browser)
        main_page.open()
        # Выбрать ингредиент и запомнить значение его счетчика
        ingredient = main_page.choose_ingredient()
        counter = int(main_page.get_ingredients_counter(ingredient))
        # Добавить ингредиент в корзину пару раз
        main_page.add_ingredient_to_basket(ingredient)
        main_page.add_ingredient_to_basket(ingredient)
        # Проверить, что значение счетчика ингредиента увеличилось на 2
        new_counter = int(main_page.get_ingredients_counter(ingredient))
        assert new_counter == counter + 2

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_main_page_user_can_place_order(self, browser, new_user):
        # Залогиниться под пользователем
        login_page = LoginPage(browser)
        login_page.login_user(new_user)
        # Добавить бургер в корзину
        main_page = MainPage(browser)
        main_page.add_burger_to_basket()
        # Нажать кнопку Оформить заказ
        main_page.place_an_order_button_click()
        # Проверить, что заказ создан
        assert main_page.check_is_order_created()
