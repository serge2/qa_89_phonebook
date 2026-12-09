from faker import Faker
from models.contact import Contact
from pages.add_contact_page import AddContactPage
from pages.contacts_page import ContactsPage

faker = Faker()

def test_edit_contact_name_update(authenticated_driver):
    add_contact_page = AddContactPage(authenticated_driver)
    contacts_page = ContactsPage(authenticated_driver)

    contact_example = Contact(
        faker.first_name(),
        faker.last_name(),
        faker.numerify("05########"), #faker.phone_number(),
        faker.email(),
        faker.street_address(),
        faker.sentence(nb_words=5),
    )

    add_contact_page.create_contact(contact_example)

    new_name = faker.first_name()
    contacts_page.open_contacts_page()
    contacts_page.open_contact_details_page(contact_example.phone)
    contacts_page.open_edit_mode()
    contacts_page.set_edit_fill(contacts_page.EDIT_NAME_INPUT, new_name)
    contacts_page.submit_edit_mode()

    assert contacts_page.contact_name_for_phone(contact_example.phone) == new_name

