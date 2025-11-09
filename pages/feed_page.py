import allure

import locators.feed_page_locators as FP
from data.urls import Url
from pages.base_page import BasePage
from helpers.helpers import get_feed_page_order_locator


class FeedPage(BasePage):

    @allure.step("Открыть страницу Лента заказов")
    def open(self):
        self.open_url(Url.FEED_PAGE)

    @allure.step("Проверить количество заказов за все время")
    def get_all_time_orders_amount(self):
        return int(self.get_element_text(FP.ALL_TIME_ORDERS_COUNTER))

    @allure.step("Проверить количество заказов за сегодня")
    def get_today_orders_amount(self):
        return int(self.get_element_text(FP.TODAY_ORDERS_COUNTER))

    @allure.step("Проверить что открылась лента заказов")
    def feed_page_is_opened(self):
        return self.page_is_opened(Url.FEED_PAGE)

    @allure.step("Нажать на верхний заказ в списке")
    def top_order_click(self):
        self.element_click(FP.TOP_ORDER)

    @allure.step("Проверить, что открылось окно с информацией о заказе")
    def order_details_opened(self):
        return self.element_is_displayed(FP.ORDER_INFO_LABEL)

    @allure.step("Проверить, что новый заказ в работе")
    def new_order_is_in_progress(self, order):
        self.wait_for_element_text(FP.ORDER_IN_PROGRESS, order)
        return order in self.get_element_text(FP.ORDER_IN_PROGRESS)

    def order_is_in_feed_list(self, order):
        locator = get_feed_page_order_locator(order)
        return self.element_is_displayed(locator)

