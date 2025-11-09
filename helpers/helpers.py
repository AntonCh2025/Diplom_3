from selenium.webdriver.common.by import By


INGREDIENTS_LIST_XPATH = '//a[contains(@href,"/ingredient/")]'
INGREDIENTS_LIST_LOCATOR = [By.XPATH, INGREDIENTS_LIST_XPATH]
INGREDIENT_TO_WAIT = [By.XPATH, '//p[contains(text(),"плесенью")]']

def get_random_ingredient_locator():
    # Метод возвращает локатор конкретного ингредиента.
    # Можно доработать, чтобы выбирался действительно случайный ингредиент из имеющихся на странице.
    # При реализации возникли сложности, поэтому хардкод
    ingredient_locator = [By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa72"]']
    return ingredient_locator


def get_ingredient_counter_locator(locator):
    counter_locator = [locator[0]]
    new_xpath = f'{locator[1]}/div/p[contains(@class,"counter")]'
    counter_locator.append(new_xpath)
    return counter_locator


def get_feed_page_order_locator(number):
    xpath = f'//p[text()="#0{number}"]'
    return [By.XPATH, xpath]
