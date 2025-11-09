from selenium.webdriver.common.by import By


LOGIN_BUTTON = [By.XPATH, '//button[text()="Войти в аккаунт"]']
CREATE_ORDER_BUTTON = [By.XPATH, '//button[text()="Оформить заказ"]']
INGREDIENT_DETAILS_HEADER = [By.XPATH, '//h2[text()="Детали ингредиента"]']
DETAILS_CLOSE_BUTTON = [By.XPATH, '//section[contains(@class, "modal_opened")]/descendant::button']
BASKET = [By.XPATH, '//span[contains(text(),"верх")]']

BUN = [By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa6c"]']
SAUCE = [By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa72"]']
FILLING = [By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa70"]']

ORDER_ID = [By.XPATH, '//p[text()="идентификатор заказа"]/preceding-sibling::h2']
CLOSE_NEW_ORDER_WINDOW_BUTTON = [By.XPATH, '//button[@type="button"]']
ELEMENT = [By.XPATH, '//section[contains(@class,"_opened_")]/following-sibling::div']
