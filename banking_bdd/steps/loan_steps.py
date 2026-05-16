"""
steps/loan_steps.py
Step Definitions for loan.feature
"""

import pytest
from pytest_bdd import given, when, then, parsers, scenarios
from pages.login_page import LoginPage
from pages.loan_page import LoanPage

# ── Link to feature file ──────────────────────────────────────────────────────
scenarios("../features/loan.feature")


# ── Context storage (shared state between steps) ──────────────────────────────

@pytest.fixture
def loan_context():
    return {}


# ── Given Steps ───────────────────────────────────────────────────────────────

@given(parsers.parse('I am logged in as "{username}" with password "{password}"'))
def logged_in_user(browser, username, password):
    page = LoginPage(browser)
    page.navigate_to_login()
    page.login(username, password)
    assert page.is_login_successful(), \
        f"Login failed for user '{username}'"


@given("I navigate to the Request Loan page")
def navigate_to_loan(browser):
    page = LoanPage(browser)
    page.navigate_to_loan_page()


# ── When Steps ────────────────────────────────────────────────────────────────

@when(parsers.parse('I enter loan amount "{amount}" and down payment "{down_payment}"'))
def enter_loan_details(browser, amount, down_payment):
    page = LoanPage(browser)
    page.enter_loan_amount(amount)
    page.enter_down_payment(down_payment)


@when("I submit the loan application")
def submit_loan(browser):
    page = LoanPage(browser)
    page.select_from_account(0)
    page.click_apply()


# ── Then Steps ────────────────────────────────────────────────────────────────

@then(parsers.parse('the loan status should be "{expected_status}"'))
def verify_loan_status(browser, expected_status):
    page = LoanPage(browser)
    actual_status = page.get_loan_status()
    assert actual_status == expected_status, \
        f"Expected loan status '{expected_status}', got '{actual_status}'"


@then("the loan response page should be displayed")
def verify_loan_response_page(browser):
    page = LoanPage(browser)
    assert page.is_result_table_visible(), \
        "Loan result table not visible on page"
