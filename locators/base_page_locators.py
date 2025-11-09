from selenium.webdriver.common.by import By


PROFILE_BUTTON = [By.XPATH, '//a[@href="/account"]']
FEED_BUTTON = [By.XPATH, '//a[@href="/feed"]']
CONSTRUCTOR_BUTTON = [By.XPATH, '//p[text()="Конструктор"]/parent::a']
BURGER_LOGO = [By.XPATH, '//a[@class="active"]']

FIRST_MODAL_FAILS_SOME_ELEMENTS_CLICK = [By.XPATH, '(//div[contains(@class, "Modal_modal_overlay")])[1]']
SECOND_MODAL_THAT_FAILS_SOME_ELEMENTS_CLICK = [By.XPATH, '(//div[contains(@class, "Modal_modal_overlay")])[2]']
