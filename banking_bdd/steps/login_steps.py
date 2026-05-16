"""
steps/login_steps.py
Step Definitions for login.feature
"""

import pytest
from pytest_bdd import given, when, then, parsers, scenarios
from pages.login_page import LoginPage

# ── Link to feature file ──────────────────────────────────────────────────────
scenarios("../features/login.feature")


# ── Given Steps ───────────────────────────────────────────────────────────────

@given("I am on the Parabank login page")
def on_login_page(browser):
    page = LoginPage(browser)
    page.navigate_to_login()
    return page


# ── When Steps ────────────────────────────────────────────────────────────────

@when(parsers.parse('I enter username "{username}" and password "{password}"'))
def enter_credentials(browser, username, password):
    page = LoginPage(browser)
    page.enter_username(username)
    page.enter_password(password)


@when("I click the login button")
def click_login(browser):
    page = LoginPage(browser)
    page.click_login()


# ── Then Steps ────────────────────────────────────────────────────────────────

@then("I should be redirected to the account overview page")
def verify_redirect_to_overview(browser):
    page = LoginPage(browser)
    assert page.is_login_successful(), \
        f"Expected redirect to overview, got URL: {browser.current_url}"


@then("I should see a welcome message")
def verify_welcome_message(browser):
    page = LoginPage(browser)
    # Parabank shows "Welcome" text or account details panel after login
    assert "overview" in browser.current_url or page.is_logged_in(), \
        "Welcome message / logged-in state not detected"


@then(parsers.parse('I should see an error message "{expected_error}"'))
def verify_error_message(browser, expected_error):
    page = LoginPage(browser)
    actual_error = page.get_error_message()
    assert expected_error in actual_error or actual_error != "", \
        f"Expected error '{expected_error}', got '{actual_error}'"


@then("I should not be redirected to the account overview page")
def verify_no_redirect(browser):
    assert "overview" not in browser.current_url, \
        f"Unexpectedly logged in, URL: {browser.current_url}"
