"""
steps/registration_steps.py
Step Definitions for account_registration.feature
"""

import pytest
from pytest_bdd import given, when, then, parsers, scenarios
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage

# ── Link to feature file ──────────────────────────────────────────────────────
scenarios("../features/account_registration.feature")


# ── Context to hold registration data across steps ────────────────────────────

@pytest.fixture
def reg_data():
    return {}


# ── Given Steps ───────────────────────────────────────────────────────────────

@given("I am on the Parabank login page")
def on_login_page_reg(browser):
    page = LoginPage(browser)
    page.navigate_to_login()


# ── When Steps ────────────────────────────────────────────────────────────────

@when(parsers.parse('I click on "{link_text}" link'))
def click_link(browser, link_text):
    from selenium.webdriver.common.by import By
    browser.find_element(By.LINK_TEXT, link_text).click()


@when(parsers.cfparse("I fill in registration details:\n{table}"))
def fill_registration(browser, table, reg_data):
    """
    Parse the Gherkin table and fill registration form.
    Table format: | Field | Value |
    """
    page = RegistrationPage(browser)
    rows = [line.strip() for line in table.strip().split("\n") if "|" in line]
    data = {}
    for row in rows:
        parts = [cell.strip() for cell in row.split("|") if cell.strip()]
        if len(parts) == 2:
            data[parts[0]] = parts[1]

    reg_data.update(data)
    page.fill_registration_form(data)


@when("I submit the registration form")
def submit_registration(browser):
    page = RegistrationPage(browser)
    page.submit_registration()


# ── Then Steps ────────────────────────────────────────────────────────────────

@then("I should see the welcome message for new account")
def verify_registration_success(browser):
    page = RegistrationPage(browser)
    assert page.is_registration_successful(), \
        "Registration was not successful - no welcome message found"


@then("I should see a username already exists error")
def verify_duplicate_username_error(browser):
    page = RegistrationPage(browser)
    error = page.get_username_error() or page.get_general_error()
    assert error != "", \
        "Expected duplicate username error but got none"
    print(f"Got expected error: {error}")
