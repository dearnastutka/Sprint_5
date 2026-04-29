import random
import pytest
from selenium import webdriver


@pytest.fixture
def email():
    email = f"test{random.randint(10,1000)}_{random.randint(10,1000)}@gmail.com"
    return email


@pytest.fixture
def password():
    password = 12345678
    return password


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()
