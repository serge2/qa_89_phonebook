from faker import Faker

from pages.registration_page import RegistrationPage

NEW_PASSWORD = "Qwert12345!"
EXISTING_EMAIL = "manuel@gmail.com"
EXISTING_PASSWORD = "Manuel12345$"
INVALID_EMAIL = "ddd123145453463gmail.com"
INVALID_PASSWORD = "212"

faker = Faker()

def test_registration_success(driver):
    page = RegistrationPage(driver)
    page.open_registration_form()
    page.fill_email(faker.email())
    page.fill_password(NEW_PASSWORD)
    page.submit_registration()
    assert page.is_registered() is True

def test_registration_with_invalid_email(driver):
    page = RegistrationPage(driver)
    page.open_registration_form()
    page.fill_email(INVALID_EMAIL)
    page.fill_password(NEW_PASSWORD)
    page.submit_registration()
    assert 'Wrong email or password format' in page.get_alert_text()
    page.accept_alert()


def test_registration_with_invalid_password(driver):
    page = RegistrationPage(driver)
    page.open_registration_form()
    page.fill_email(faker.email())
    page.fill_password(INVALID_PASSWORD)
    page.submit_registration()
    assert 'Wrong email or password format' in page.get_alert_text()
    page.accept_alert()


def test_registration_with_already_exist_user(driver):
    page = RegistrationPage(driver)
    page.open_registration_form()
    page.fill_email(EXISTING_EMAIL)
    page.fill_password(EXISTING_PASSWORD)
    page.submit_registration()
    assert  page.get_alert_text() == "User already exist"
    page.accept_alert()
