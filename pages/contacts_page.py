import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage


class ContactsPage(BasePage):
    CONTACTS_NAV_LINK = (By.CSS_SELECTOR, "a[href='/contacts']")
    # CONTACT_CARDS = (By.CSS_SELECTOR, ".contact-item_card__2SOIM")
    CONTACT_CARDS = (By.CLASS_NAME, "contact-item_card__2SOIM")
    EDIT_BUTTON = (By.XPATH, "//button[normalize-space()='Edit']")
    REMOVE_BUTTON = (By.XPATH, "//button[normalize-space()='Remove']")

    EDIT_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Name']")
    EDIT_LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Last Name']")
    EDIT_PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Phone']")
    EDIT_EMAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder='email']")
    EDIT_ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='Address']")
    EDIT_DESCRIPTION_INPUT = (By.CSS_SELECTOR, "input[placeholder='descr']")
    EDIT_SAVE_BUTTON = (By.XPATH, "//button[text()='Save']")

    def open_contacts_page(self):
        self.click(self.CONTACTS_NAV_LINK)
        WebDriverWait(self.driver, 5).until(
            expected_conditions.url_contains("/contacts")
        )

    def contact_card_count(self, phone):
        return len(self.driver.find_elements(By.XPATH, f"//h3[text()='{phone}']"))

    def total_contact_card_count(self):
        return len(self.driver.find_elements(*self.CONTACT_CARDS))

    def contact_card_visible(self, phone):
        locator = (By.XPATH, f"//h3[text()='{phone}']")
        element = WebDriverWait(self.driver, 5). until(
            expected_conditions.presence_of_element_located(locator)
        )
        return element.is_displayed()

    def open_contact_details_page(self, phone):
        locator = (By.XPATH, f"//h3[text()='{phone}']")
        element = WebDriverWait(self.driver, 5).until(
            expected_conditions.presence_of_element_located(locator)
        )
        self.click(locator)

    def open_edit_mode(self):
        self.click(self.EDIT_BUTTON)

    def set_edit_fill(self, locator, value):
        self.fill(locator, value)

    def submit_edit_mode(self):
        self.click(self.EDIT_SAVE_BUTTON)
        time.sleep(1)

    def contact_name_for_phone(self, phone):
        card = self.driver.find_element(By.XPATH, f"//h3[text()='{phone}']/..")
        return card.find_element(By.TAG_NAME, "h2").text

    def remove_curren_contact(self):
        self.click(self.REMOVE_BUTTON)
        count_before = self.total_contact_card_count()
        WebDriverWait(self.driver, 5).until(
            lambda driver: self.total_contact_card_count() == count_before - 1
        )

    def open_first_contact(self):
        cards = self.driver.find_elements(*self.CONTACT_CARDS)
        first_card = cards[0]
        first_card.click()

    def remove_all_contacts(self):
        while self.total_contact_card_count() > 0:
            self.open_first_contact()
            self.remove_curren_contact()
