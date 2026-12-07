from pages.login_page import LoginPage

VALID_EMAIL = "manuel@gmail.com"
VALID_PASSWORD = "Manuel12345$"
INVALID_EMAIL = "ddd123145453463gmail.com"
INVALID_PASSWORD = "Manuel1234521212"
UNREGISTERED_EMAIL = "ddd123145453463@gmail.com"

def test_login_success(driver):
    login_page = LoginPage(driver)
    login_page.open_login_form()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()
    assert login_page.is_logged() is True

def test_login_with_wrong_email(driver):
    login_page = LoginPage(driver)
    login_page.open_login_form()
    login_page.fill_email(INVALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()
    assert login_page.get_alert_text() == 'Wrong email or password'
    login_page.accept_alert()

def test_login_with_wrong_password(driver):
    login_page = LoginPage(driver)
    login_page.open_login_form()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(INVALID_PASSWORD)
    login_page.submit_login()
    assert login_page.get_alert_text() == 'Wrong email or password'
    login_page.accept_alert()

def test_login_with_unregistered(driver):
    login_page = LoginPage(driver)
    login_page.open_login_form()
    login_page.fill_email(UNREGISTERED_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()
    assert login_page.get_alert_text() == 'Wrong email or password'
    login_page.accept_alert()

