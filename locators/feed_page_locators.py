from selenium.webdriver.common.by import By


ALL_TIME_ORDERS_COUNTER = [By.XPATH, '//p[contains(text(),"все время")]/following-sibling::p']
TODAY_ORDERS_COUNTER = [By.XPATH, '//p[contains(text(),"сегодня")]/following-sibling::p']
TOP_ORDER = [By.XPATH, '(//a[contains(@href, "/feed/")])[1]']
TOP_ORDER_NUMBER = [By.XPATH, '(//a[contains(@href, "/feed/")])[1]/descendant::p[contains(text(),"#")]']
ORDER_INFO_LABEL = [By.XPATH, '//p[contains(text(),"Cостав")]']
ORDER_IN_PROGRESS = [By.XPATH, '//ul[contains(@class, "Ready")]/child::li']
