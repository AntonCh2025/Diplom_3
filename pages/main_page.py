import allure

import locators.main_page_locators as MP
from data.urls import Url
from pages.base_page import BasePage
from helpers.helpers import *


class MainPage(BasePage):
    
    @allure.step("Открыть стартовую страницу")
    def open(self):
        self.open_url(Url.MAIN_PAGE)

    @allure.step("Проверить, что открыта главная страница")
    def main_page_is_opened(self):
        return self.page_is_opened(Url.MAIN_PAGE)

    @allure.step("Нажать на кнопку Войти в аккаунт")
    def enter_account_button_click(self):
        self.wait_divs_invisible()
        self.element_click(MP.LOGIN_BUTTON)

    @allure.step("Нажать на произвольный ингредиент")
    def random_ingredient_click(self):
        self.wait_divs_invisible()
        self.wait_for_element(INGREDIENT_TO_WAIT)
        some_ingredient = get_random_ingredient_locator()
        self.element_click(some_ingredient)

    @allure.step("Проверить, что открыто окно с информацией об ингредиенте")
    def ingredient_info_opened(self):
        return self.element_is_displayed(MP.INGREDIENT_DETAILS_HEADER)

    @allure.step("Проверить, что окно с информацией об ингредиенте закрыто")
    def ingredient_info_closed(self):
        return self.element_is_invisible(MP.INGREDIENT_DETAILS_HEADER)

    @allure.step("Нажать на крестик")
    def close_ingredient_details(self):
        self.element_click(MP.DETAILS_CLOSE_BUTTON)

    @allure.step("Добавить ингредиент в бургер")
    def add_ingredient_to_basket(self, ingredient):
        self.wait_for_element(ingredient)
        self.drag_and_drop_element(ingredient, MP.BASKET)

    @allure.step("Выбрать ингредиент для проверки")
    def choose_ingredient(self):
        # Метод предполагал выбор случайного ингредиента из имеющихся.
        # В метод должен был передаваться тип ингредиента: Булка, Соус, Начинка,
        # на выходе должен был быть случайный ингредиент(его локатор) указанного типа,
        # но возникли трудности при реализации, поэтому хардкод
        return get_random_ingredient_locator()

    @allure.step("Проверить счетчик выбранного ингредиента")
    def get_ingredients_counter(self, ingredient):
        return self.get_element_text(get_ingredient_counter_locator(ingredient))

    @allure.step("Добавить в корзину ингредиенты для создания бургера")
    def add_burger_to_basket(self):
        self.add_ingredient_to_basket(MP.BUN)
        self.add_ingredient_to_basket(MP.SAUCE)
        self.add_ingredient_to_basket(MP.FILLING)

    @allure.step("Нажать кнопку Оформить заказ")
    def place_an_order_button_click(self):
        self.element_click(MP.CREATE_ORDER_BUTTON)

    @allure.step("Проверить, что заказ создан")
    def check_is_order_created(self):
        self.wait_for_element_text(MP.ORDER_ID, '3')
        return self.element_is_displayed(MP.ORDER_ID)

    @allure.step("Закрыть окно с информацией о заказе")
    def return_order_number_and_close_new_order_window(self):
        self.wait_for_element_text(MP.ORDER_ID, '3')
        order_number = self.get_element_text(MP.ORDER_ID)
        self.element_click(MP.CLOSE_NEW_ORDER_WINDOW_BUTTON)
        return order_number

    def place_new_order_and_close_order_window(self):
        self.add_burger_to_basket()
        self.place_an_order_button_click()
        order_number = self.return_order_number_and_close_new_order_window()
        return order_number
