"""
utils/api_utils.py
REST API Testing Utilities for Parabank backend validation.
Parabank REST API base: http://parabank.parasoft.com/parabank/services/bank
"""

import requests
from requests.auth import HTTPBasicAuth


class ParabankAPI:
    BASE_URL = "http://parabank.parasoft.com/parabank/services/bank"

    def __init__(self, username: str = "john", password: str = "demo"):
        self.auth = HTTPBasicAuth(username, password)
        self.session = requests.Session()
        self.session.auth = self.auth

    # ── Account Endpoints ─────────────────────────────────────────────────────

    def get_accounts(self, customer_id: str) -> dict:
        """GET /customers/{customerId}/accounts"""
        url = f"{self.BASE_URL}/customers/{customer_id}/accounts"
        response = self.session.get(url, headers={"Accept": "application/json"})
        return {
            "status_code": response.status_code,
            "data": self._safe_json(response)
        }

    def get_account_by_id(self, account_id: str) -> dict:
        """GET /accounts/{accountId}"""
        url = f"{self.BASE_URL}/accounts/{account_id}"
        response = self.session.get(url, headers={"Accept": "application/json"})
        return {
            "status_code": response.status_code,
            "data": self._safe_json(response)
        }

    # ── Transaction Endpoints ─────────────────────────────────────────────────

    def get_transactions_by_account(self, account_id: str) -> dict:
        """GET /accounts/{accountId}/transactions"""
        url = f"{self.BASE_URL}/accounts/{account_id}/transactions"
        response = self.session.get(url, headers={"Accept": "application/json"})
        return {
            "status_code": response.status_code,
            "data": self._safe_json(response)
        }

    def get_transaction_by_id(self, transaction_id: str) -> dict:
        """GET /transactions/{transactionId}"""
        url = f"{self.BASE_URL}/transactions/{transaction_id}"
        response = self.session.get(url, headers={"Accept": "application/json"})
        return {
            "status_code": response.status_code,
            "data": self._safe_json(response)
        }

    # ── Loan Endpoints ────────────────────────────────────────────────────────

    def request_loan(self, from_account_id: str, loan_amount: int, down_payment: int) -> dict:
        """POST /requestloan"""
        url = f"{self.BASE_URL}/requestloan"
        params = {
            "fromAccountId": from_account_id,
            "loanAmount": loan_amount,
            "downPayment": down_payment
        }
        response = self.session.post(url, params=params,
                                     headers={"Accept": "application/json"})
        return {
            "status_code": response.status_code,
            "data": self._safe_json(response)
        }

    # ── Fund Transfer ─────────────────────────────────────────────────────────

    def transfer_funds(self, from_account: str, to_account: str, amount: int) -> dict:
        """POST /transfer"""
        url = f"{self.BASE_URL}/transfer"
        params = {
            "fromAccountId": from_account,
            "toAccountId": to_account,
            "amount": amount
        }
        response = self.session.post(url, params=params)
        return {
            "status_code": response.status_code,
            "text": response.text
        }

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _safe_json(self, response):
        try:
            return response.json()
        except Exception:
            return response.text
