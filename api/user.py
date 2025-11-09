import requests
import random
import string
from data.urls import Url


def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for _ in range(length))
    return random_string

def random_domain():
    domains = ['@mail.ru', '@yandex.ru', '@gmail.com', '@git.hub']
    return random.choice(domains)

def generate_random_email():
    return f'{generate_random_string(10)}{random_domain()}'

def new_user_data():
    user_data = {
        "email": generate_random_email(),
        "name": generate_random_string(15),
        "password": generate_random_string(20)
    }
    return user_data

def register_new_user_and_return_email_password():
    # гененрируем емейл, имя и пароль для регистрации нового пользователя
    user_data = new_user_data()
    # отправляем запрос на регистрацию
    url = Url.API_BASE_URL + Url.API_REGISTER_URL
    response = requests.post(url=url, data=user_data)
    if response.status_code == 200:
        user_data["accessToken"] = response.json()["accessToken"]
        return user_data
    else: 
        # Если не получилось зарегистрировать нового пользователя, то вернем существующего
        return {
            "email": "anton2025@ya.ru",
            "name": "Anton2025",
            "password": "Anton2025"
        }
    
def delete_user(email=None, password=None, token=None):
    # аккаунт anton2025@ya.ru не удаляем, если он дошел до этого места    
    if (email is not None) and (password is not None) and (email != "anton2025@ya.ru"):
        url = Url.API_BASE_URL + Url.API_LOGIN_URL    
        payload = {
            "email": email,
            "password": password
        }
        response = requests.post(url=url, data=payload)
        if response.status_code == 200:
            token = response.json()["accessToken"]
    
    if token is not None:
        url = Url.API_BASE_URL + Url.API_USER_URL
        headers = {
            "Authorization": token
        }
        response = requests.delete(url=url, headers=headers)
        