"""
pages/transaction_page.py
Page Object Model for Transaction History and Account Activity
URL: http://parabank.parasoft.com/parabank/activity.htm
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class TransactionPage(BasePage):

    # ── Locators ─────────────────────────────────────────────────────────────

    ACCOUNTS_OVERVIEW  = (By.LINK_TEXT,    "Accounts Overview")
    ACCOUNT_LINKS      = (By.CSS_SELECTOR, "table#accountTable tbody tr td:first-child a")
    ACCOUNT_TABLE      = (By.ID,           "accountTable")

    # Account Activity Page
    ACTIVITY_HEADER    = (By.CSS_SELECTOR, "#rightPanel h1.title")
    TRANSACTION_TABLE  = (By.ID,           "transactionTable")
    TRANSACTION_ROWS   = (By.CSS_SELECTOR, "#transactionTable tbody tr")
    NO_TRANSACTIONS    = (By.CSS_SELECTOR, "#noTransactions")

    # Activity filter
    ACTIVITY_TYPE      = (By.ID,           "transactionType")
    FIND_BUTTON        = (By.CSS_SELECTOR, "input[value='Find Transactions']")

    # ── Actions ───────────────────────────────────────────────────────────────

    def navigate_to_accounts_overview(self):
        self.click(*self.ACCOUNTS_OVERVIEW)

    def click_first_account(self):
        """Click on the first account in the overview table."""
        WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(self.ACCOUNT_LINKS)
        )
        links = self.driver.find_elements(*self.ACCOUNT_LINKS)
        if links:
            links[0].click()

    def filter_by_activity_type(self, activity_type: str):
        """Filter transactions: All, Credit, Debit, etc."""
        try:
            element = self.wait_for_element(*self.ACTIVITY_TYPE)
            Select(element).select_by_visible_text(activity_type)
            self.click(*self.FIND_BUTTON)
        except Exception as e:
            print(f"Filter failed: {e}")

    # ── Assertions / Getters ─────────────────────────────────────────────────

    def is_account_table_visible(self) -> bool:
        return self.is_element_present(*self.ACCOUNT_TABLE)

    def is_activity_page_loaded(self) -> bool:
        return self.is_element_present(*self.ACTIVITY_HEADER, timeout=10)

    def get_transaction_count(self) -> int:
        try:
            rows = self.driver.find_elements(*self.TRANSACTION_ROWS)
            return len(rows)
        except Exception:
            return 0

    def are_transactions_displayed(self) -> bool:
        """Returns True if transaction table has rows."""
        if self.is_element_present(*self.TRANSACTION_TABLE, timeout=8):
            return self.get_transaction_count() > 0
        return False

    def get_all_transaction_amounts(self) -> list:
        """Extract all transaction amounts from the table."""
        amounts = []
        try:
            rows = self.driver.find_elements(*self.TRANSACTION_ROWS)
            for row in rows:
                cells = row.find_elements(By.TAG_NAME, "td")
                if len(cells) >= 4:
                    amounts.append(cells[3].text.strip())
        except Exception:
            pass
        return amounts
