"""
utils/excel_utils.py
Read test data from Excel / CSV files for data-driven testing.
"""

import os
import openpyxl


class ExcelUtils:
    DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "testdata")

    @staticmethod
    def read_excel(filename: str, sheet_name: str = "Sheet1") -> list[dict]:
        """
        Reads an Excel sheet and returns a list of dicts.
        First row = headers, rest = data rows.

        Returns:
            [{"col1": val1, "col2": val2, ...}, ...]
        """
        filepath = os.path.join(ExcelUtils.DATA_DIR, filename)
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Test data file not found: {filepath}")

        wb = openpyxl.load_workbook(filepath)
        ws = wb[sheet_name]

        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            return []

        headers = [str(h).strip() for h in rows[0]]
        data = []
        for row in rows[1:]:
            if any(cell is not None for cell in row):
                data.append({headers[i]: row[i] for i in range(len(headers))})

        return data

    @staticmethod
    def get_login_data() -> list[dict]:
        """Returns login test data from Excel."""
        try:
            return ExcelUtils.read_excel("BankingTestData.xlsx", "Login")
        except FileNotFoundError:
            # Fallback static data if Excel not found
            return [
                {"username": "john", "password": "demo", "expected": "success"},
                {"username": "wrong", "password": "wrong", "expected": "failure"},
            ]

    @staticmethod
    def get_loan_data() -> list[dict]:
        """Returns loan test data from Excel."""
        try:
            return ExcelUtils.read_excel("BankingTestData.xlsx", "Loans")
        except FileNotFoundError:
            return [
                {"amount": "1000", "down_payment": "100", "expected_status": "Approved"},
                {"amount": "999999999", "down_payment": "10", "expected_status": "Denied"},
            ]

    @staticmethod
    def get_transfer_data() -> list[dict]:
        """Returns fund transfer test data from Excel."""
        try:
            return ExcelUtils.read_excel("BankingTestData.xlsx", "Transfers")
        except FileNotFoundError:
            return [
                {"amount": "100", "from_index": "0", "to_index": "1"},
                {"amount": "50",  "from_index": "0", "to_index": "1"},
            ]
