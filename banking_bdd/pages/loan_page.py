"""
pages/loan_page.py
Page Object Model for Parabank Loan Application Page
URL: http://parabank.parasoft.com/parabank/requestloan.htm
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class LoanPage(BasePage):

    # ── Locators ─────────────────────────────────────────────────────────────

    REQUEST_LOAN_LINK = (By.LINK_TEXT,    "Request Loan")
    LOAN_AMOUNT       = (By.ID,           "amount")
    DOWN_PAYMENT      = (By.ID,           "downPayment")
    FROM_ACCOUNT      = (By.ID,           "fromAccountId")
    APPLY_BUTTON      = (By.CSS_SELECTOR, "input[value='Apply Now']")

    # Result elements
    LOAN_STATUS       = (By.ID,           "loanStatus")
    LOAN_PROVIDER     = (By.ID,           "loanProviderName")
    APPROVAL_AMOUNT   = (By.ID,           "approvedAmount")
    RESPONSE_DATE     = (By.ID,           "responseDate")
    RESULT_TABLE      = (By.CSS_SELECTOR, "#requestLoanResult")
    ERROR_MSG         = (By.CSS_SELECTOR, ".error")

    # ── Actions ───────────────────────────────────────────────────────────────

    def navigate_to_loan_page(self):
        self.click(*self.REQUEST_LOAN_LINK)

    def enter_loan_amount(self, amount: str):
        self.type_text(*self.LOAN_AMOUNT, amount)

    def enter_down_payment(self, down_payment: str):
        self.type_text(*self.DOWN_PAYMENT, down_payment)

    def select_from_account(self, index: int = 0):
        self.select_dropdown_by_index(*self.FROM_ACCOUNT, index)

    def click_apply(self):
        self.click(*self.APPLY_BUTTON)

    def apply_for_loan(self, amount: str, down_payment: str, account_index: int = 0):
        """Full loan application flow."""
        self.enter_loan_amount(amount)
        self.enter_down_payment(down_payment)
        self.select_from_account(account_index)
        self.click_apply()

    # ── Assertions / Getters ─────────────────────────────────────────────────

    def get_loan_status(self) -> str:
        """Wait for result and return Approved / Denied."""
        try:
            WebDriverWait(self.driver, 15).until(
                EC.visibility_of_element_located(self.LOAN_STATUS)
            )
            return self.driver.find_element(*self.LOAN_STATUS).text.strip()
        except Exception:
            return ""

    def is_result_table_visible(self) -> bool:
        return self.is_element_present(*self.RESULT_TABLE)

    def get_approved_amount(self) -> str:
        return self.get_element_text_safe(*self.APPROVAL_AMOUNT)

    def get_error_message(self) -> str:
        return self.get_element_text_safe(*self.ERROR_MSG)
