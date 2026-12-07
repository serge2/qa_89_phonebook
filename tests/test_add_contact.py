from models.contact import Contact
from pages.add_contact_page import AddContactPage


def test_add_contact_success_all_fields(authenticated_driver):
    page = AddContactPage(authenticated_driver)

    contact = Contact(
        "Anna",
        "Ansolis",
        "01234567890",
        "testanna@gmail.com",
        "Berlin",
        "QA"
    )

    page.open_add_contact_form()
    page.fill_contact_form(contact)
    page.submit_contact_form()

    assert page.contact_card_visible(contact.phone)