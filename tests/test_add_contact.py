import random

from faker import Faker

from models.contact import Contact
from pages.add_contact_page import AddContactPage

faker = Faker()


def test_add_contact_success_all_fields(authenticated_driver):
    page = AddContactPage(authenticated_driver)
    random_suffix = random.randint(1, 1000000)

    contact = Contact(
        faker.first_name(),
        faker.last_name(),
        f"050222{random_suffix:06d}",
        faker.email(),
        faker.street_address(),
        faker.sentence(nb_words=5),
    )

    page.open_add_contact_form()
    page.fill_contact_form(contact)
    page.submit_contact_form()

    assert page.contact_card_visible(contact.phone)



def test_add_contact_success_req_fields(authenticated_driver):
    page = AddContactPage(authenticated_driver)
    random_suffix = random.randint(1, 1000000)

    contact = Contact(
        faker.first_name(),
        faker.last_name(),
        f"050222{random_suffix:06d}",
        "",
        faker.street_address(),
        "",
    )

    page.open_add_contact_form()
    page.fill_contact_form(contact)
    page.submit_contact_form()

    assert page.contact_card_visible(contact.phone)