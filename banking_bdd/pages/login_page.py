"""
pages/login_page.py
Page Object Model for Parabank Login Page
URL: http://parabank.parasoft.com/parabank/index.htm
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    # ── Locators ─────────────────────────────────────────────────────────────

    USERNAME_INPUT   = (By.NAME,       "username")
    PASSWORD_INPUT   = (By.NAME,       "password")
    LOGIN_BUTTON     = (By.CSS_SELECTOR, "input[value='Log In']")
    ERROR_MESSAGE    = (By.CSS_SELECTOR, ".error")
    WELCOME_MESSAGE  = (By.CSS_SELECTOR, "#leftPanel p.smallText")
    REGISTER_LINK    = (By.LINK_TEXT,  "Register")
    LOGOUT_LINK      = (By.LINK_TEXT,  "Log Out")

    # ── Actions ───────────────────────────────────────────────────────────────

    def navigate_to_login(self):
        self.open("index.htm")

    def enter_username(self, username: str):
        self.type_text(*self.USERNAME_INPUT, username)

    def enter_password(self, password: str):
        self.type_text(*self.PASSWORD_INPUT, password)

    def click_login(self):
        self.click(*self.LOGIN_BUTTON)

    def login(self, username: str, password: str):
        """Full login flow in one call."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def click_register(self):
        self.click(*self.REGISTER_LINK)

    # ── Assertions / Getters ─────────────────────────────────────────────────

    def is_login_successful(self) -> bool:
        return "overview" in self.get_current_url()

    def get_error_message(self) -> str:
        return self.get_element_text_safe(*self.ERROR_MESSAGE)

    def is_welcome_message_visible(self) -> bool:
        return self.is_element_present(*self.WELCOME_MESSAGE, timeout=5)

    def is_logged_in(self) -> bool:
        return self.is_element_present(*self.LOGOUT_LINK, timeout=5)
