import allure

from pages.main_page import MainPage
from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage


class TestFeedPage:

    @allure.title("Проверка открытия окна с деталями заказа при нажатии на заказ")
    def test_feed_page_open_order_details(self, browser):
        # Открыть ленту заказов
        feed_page = FeedPage(browser)
        feed_page.open()
        # Нажать на верхний заказ
        feed_page.top_order_click()
        # Проверить, что открылось окно с деталями заказа
        assert feed_page.order_details_opened()

    @allure.title("Проверка, что при создании нового заказа увеличиваются счётчики Выполнено за всё время и за сегодня")
    def test_feed_page_new_order_created_order_counters_increased(self, browser, new_user):
        # Открыть ленту заказов
        feed_page = FeedPage(browser)
        feed_page.open()
        # Зафиксировать количство заказов за все время и за сегодня
        all_time_orders_value = feed_page.get_all_time_orders_amount()
        today_orders_value = feed_page.get_today_orders_amount()
        # Залогиниться под пользователем
        login_page = LoginPage(browser)
        login_page.login_user(new_user)
        # Сделать заказ
        main_page = MainPage(browser)
        main_page.place_new_order_and_close_order_window()
        # Перейти в ленту заказов и зафиксировать новые значения счетчиков
        feed_page.open()
        new_all_time_value = feed_page.get_all_time_orders_amount()
        new_today_value = feed_page.get_today_orders_amount()
        # Проверить, что значения счетчиков увеличилось
        all_time_orders_value_increased = new_all_time_value > all_time_orders_value
        today_orders_value_increased = new_today_value > today_orders_value
        assert all_time_orders_value_increased and today_orders_value_increased

    @allure.title("Проверка появления номера заказа в работе после его оформления")
    def test_feed_page_order_placed_order_number_in_progress_list(self, browser, new_user):
        # Залогиниться под пользователем
        login_page = LoginPage(browser)
        login_page.login_user(new_user)
        # Сделать заказ и сохранить его номер
        main_page = MainPage(browser)
        order_number = main_page.place_new_order_and_close_order_window()
        # Перейти в ленту заказов
        feed_page = FeedPage(browser)
        feed_page.open()
        # Проверить, что заказ с созраненным номером в работе
        assert feed_page.new_order_is_in_progress(order_number)

    @allure.title("Проверка, что заказы пользователя из раздела «История заказов» отображаются в «Ленте заказов»")
    def test_feed_page_users_orders_is_in_feed_page_list(self, browser, new_user):
        # Залогиниться под пользователем
        login_page = LoginPage(browser)
        login_page.login_user(new_user)
        # Перейти в профиль
        login_page.profile_button_click()
        profile_page = ProfilePage(browser)
        # Перейти в историю заказов
        profile_page.orders_history_click()
        # Запомнить номер заказа
        order_number = profile_page.get_top_order_number()
        # Перейти в ленту заказов
        profile_page.feed_button_click()
        feed_page = FeedPage(browser)
        # Проверить, что номер заказа из истории есть в ленте
        assert feed_page.order_is_in_feed_list(order_number)
