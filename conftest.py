import pytest
from selenium import webdriver

from data.urls import Url
from browser_factory.browser_factory import BrowserFactory
from api.user import register_new_user_and_return_email_password, delete_user


@pytest.fixture(params=['chrome', 'firefox'])
def browser(request):
    driver = BrowserFactory.get_driver(request.param, headless=True)
    driver.set_window_size(1920, 1080)
    driver.get(Url.MAIN_PAGE)
    yield driver
    driver.quit()

@pytest.fixture(scope='session')
def new_user():
    new_user = register_new_user_and_return_email_password()
    token = new_user["accessToken"]
    yield new_user
    delete_user(token=token)
