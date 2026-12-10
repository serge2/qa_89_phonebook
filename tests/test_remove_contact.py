from pages.contacts_page import ContactsPage


def test_remove_contact(ensure_min_contacts):
    page = ContactsPage(ensure_min_contacts)
    page.open_contacts_page()
    count_before = page.total_contact_card_count()
    page.open_first_contact()
    page.remove_curren_contact()
    count_after = page.total_contact_card_count()
    assert count_after == count_before - 1

def test_remove_all_contacts(ensure_min_contacts):
    page = ContactsPage(ensure_min_contacts)
    page.open_contacts_page()
    page.remove_all_contacts()
    assert page.total_contact_card_count() == 0
