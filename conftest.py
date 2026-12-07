import pytest
from selenium import webdriver

from pages.login_page import LoginPage
from tests.test_login import VALID_EMAIL, VALID_PASSWORD


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://telranedu.pages.dev/home")
    yield driver
    driver.quit()

@pytest.fixture
def authenticated_driver(driver):
    page = LoginPage(driver)
    page.open_login_form()
    page.fill_email(VALID_EMAIL)
    page.fill_password(VALID_PASSWORD)
    page.submit_login()
    return driver