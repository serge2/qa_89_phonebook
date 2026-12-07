import uuid

from models.user import User
from pages.registration_page import RegistrationPage

INVALID_EMAIL = "ddd123145453463gmail.com"
INVALID_PASSWORD = "212"
VALID_PASSWORD = "Qwert12345!"

def test_registration_success(driver):
    page = RegistrationPage(driver)
    random_suffix = uuid.uuid4().hex[:8]
    user = User(f"test_{random_suffix}@gmail.com", "Password1234#")
    page.open_registration_form()
    page.fill_email(user.username)
    page.fill_password(user.password)
    page.submit_registration()
    assert page.is_registered() is True

def test_registration_with_invalid_email(driver):
    page = RegistrationPage(driver)
    random_suffix = uuid.uuid4().hex[:8]
    user = User(INVALID_EMAIL, VALID_PASSWORD)
    page.open_registration_form()
    page.fill_email(user.username)
    page.fill_password(user.password)
    page.submit_registration()
    assert 'Wrong email or password format' in page.get_alert_text()
    page.accept_alert()

def test_registration_with_invalid_password(driver):
    page = RegistrationPage(driver)
    random_suffix = uuid.uuid4().hex[:8]
    user = User(f"test_{random_suffix}@gmail.com", INVALID_PASSWORD)
    page.open_registration_form()
    page.fill_email(user.username)
    page.fill_password(user.password)
    page.submit_registration()
    assert 'Wrong email or password format' in page.get_alert_text()
    page.accept_alert()
