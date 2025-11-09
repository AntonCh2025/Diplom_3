from selenium.webdriver.common.by import By


PASSWORD_INPUT = [By.XPATH, '//input[@name="Введите новый пароль"]']
CODE_INPUT = [By.XPATH, '//label[text()="Введите код из письма"]/following-sibling::input']
SAVE_BUTTON = [By.XPATH, '//button[text()="Сохранить"]']

SHOW_PASSWORD_EYE = [By.XPATH, '//div[contains(@class,"input__icon")]/child::*']
