from selenium.webdriver.common.by import By


MENU_PROFILE = [By.XPATH, '//a[text()="Профиль"]']
MENU_ORDERS_HISTORY = [By.XPATH, '//a[text()="История заказов"]']
MENU_EXIT = [By.XPATH, '//button[text()="Выход"]']
LAST_ORDER_NUMBER = [By.XPATH, '(//a[contains(@href, "history/")])[last()]/descendant::p[contains(text(),"#")]']
