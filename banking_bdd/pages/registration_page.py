"""
pages/registration_page.py
Page Object Model for Parabank Customer Registration
URL: http://parabank.parasoft.com/parabank/register.htm
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegistrationPage(BasePage):

    # ── Locators ─────────────────────────────────────────────────────────────

    FIRST_NAME       = (By.ID, "customer.firstName")
    LAST_NAME        = (By.ID, "customer.lastName")
    ADDRESS          = (By.ID, "customer.address.street")
    CITY             = (By.ID, "customer.address.city")
    STATE            = (By.ID, "customer.address.state")
    ZIP_CODE         = (By.ID, "customer.address.zipCode")
    PHONE            = (By.ID, "customer.phoneNumber")
    SSN              = (By.ID, "customer.ssn")
    USERNAME         = (By.ID, "customer.username")
    PASSWORD         = (By.ID, "customer.password")
    CONFIRM_PASSWORD = (By.ID, "repeatedPassword")
    REGISTER_BUTTON  = (By.CSS_SELECTOR, "input[value='Register']")

    # Results
    WELCOME_HEADER   = (By.CSS_SELECTOR, "#rightPanel h1.title")
    ERROR_USERNAME   = (By.ID,           "customer.username.errors")
    GENERAL_ERROR    = (By.CSS_SELECTOR, ".error")

    # ── Actions ───────────────────────────────────────────────────────────────

    def navigate_to_register(self):
        self.open("register.htm")

    def fill_registration_form(self, data: dict):
        """
        Fill in all registration fields from a dictionary.
        Keys: first_name, last_name, address, city, state, zip,
              phone, ssn, username, password, confirm
        """
        fields = {
            "First Name":  self.FIRST_NAME,
            "Last Name":   self.LAST_NAME,
            "Address":     self.ADDRESS,
            "City":        self.CITY,
            "State":       self.STATE,
            "Zip Code":    self.ZIP_CODE,
            "Phone":       self.PHONE,
            "SSN":         self.SSN,
            "Username":    self.USERNAME,
            "Password":    self.PASSWORD,
            "Confirm":     self.CONFIRM_PASSWORD,
        }
        for label, locator in fields.items():
            if label in data:
                self.type_text(*locator, data[label])

    def submit_registration(self):
        self.click(*self.REGISTER_BUTTON)

    # ── Assertions / Getters ─────────────────────────────────────────────────

    def is_registration_successful(self) -> bool:
        text = self.get_element_text_safe(*self.WELCOME_HEADER, timeout=8)
        return "Welcome" in text or "Account Created" in text

    def get_username_error(self) -> str:
        return self.get_element_text_safe(*self.ERROR_USERNAME)

    def get_general_error(self) -> str:
        return self.get_element_text_safe(*self.GENERAL_ERROR)
