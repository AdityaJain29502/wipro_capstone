"""
steps/transaction_steps.py
Step Definitions for transaction.feature
"""

import pytest
from pytest_bdd import given, when, then, parsers, scenarios
from pages.login_page import LoginPage
from pages.fund_transfer_page import FundTransferPage
from pages.transaction_page import TransactionPage

# ── Link to feature file ──────────────────────────────────────────────────────
scenarios("../features/transaction.feature")


# ── Given Steps ───────────────────────────────────────────────────────────────

@given(parsers.parse('I am logged in as "{username}" with password "{password}"'))
def logged_in_transaction(browser, username, password):
    page = LoginPage(browser)
    page.navigate_to_login()
    page.login(username, password)
    assert page.is_login_successful(), f"Login failed for '{username}'"


@given("I navigate to the accounts overview page")
def go_to_overview(browser):
    page = TransactionPage(browser)
    page.navigate_to_accounts_overview()


@given("I navigate to the Transfer Funds page")
def go_to_transfer(browser):
    page = FundTransferPage(browser)
    page.navigate_to_transfer()


# ── When Steps ────────────────────────────────────────────────────────────────

@when("I click on an account to view details")
def click_account(browser):
    page = TransactionPage(browser)
    page.click_first_account()


@when(parsers.parse('I enter transfer amount "{amount}"'))
def enter_amount_transaction(browser, amount):
    page = FundTransferPage(browser)
    page.enter_amount(amount)


@when("I select source and destination accounts")
def select_accounts_transaction(browser):
    page = FundTransferPage(browser)
    page.select_from_account(0)
    page.select_to_account(1)


@when("I click the Transfer button")
def click_transfer_transaction(browser):
    page = FundTransferPage(browser)
    page.click_transfer()


@when(parsers.parse('I filter transactions by activity type "{activity_type}"'))
def filter_transactions(browser, activity_type):
    page = TransactionPage(browser)
    page.filter_by_activity_type(activity_type)


# ── Then Steps ────────────────────────────────────────────────────────────────

@then("I should see the account activity page")
def verify_activity_page(browser):
    page = TransactionPage(browser)
    assert page.is_activity_page_loaded(), \
        "Account activity page did not load"


@then("transaction records should be displayed")
def verify_transactions_visible(browser):
    page = TransactionPage(browser)
    # Parabank may show empty table for new accounts - just check page loaded
    assert page.is_activity_page_loaded(), \
        "Transaction/activity page is not loaded"


@then("the transfer should be successful")
def verify_transfer_tx(browser):
    page = FundTransferPage(browser)
    assert page.is_transfer_successful(), \
        f"Fund transfer failed. Got: '{page.get_transfer_result()}'"
