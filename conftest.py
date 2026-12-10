import random

import pytest
from faker import Faker
from selenium import webdriver

from models.contact import Contact
from pages.add_contact_page import AddContactPage
from pages.contacts_page import ContactsPage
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

@pytest.fixture
def ensure_min_contacts(authenticated_driver):
    page = ContactsPage(authenticated_driver)
    page.open_contacts_page()
    contact_page = AddContactPage(authenticated_driver)
    faker = Faker()
    while page.total_contact_card_count() < 3:
        random_suffix = random.randint(1, 1000000)
        contact = Contact(
            faker.first_name(),
            faker.last_name(),
            f"050222{random_suffix:06d}",
            faker.email(),
            faker.street_address(),
            faker.sentence(nb_words=5),
        )
        contact_page.create_contact(contact)
    return authenticated_driver
