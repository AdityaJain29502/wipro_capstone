"""
testdata/create_testdata.py
Run this ONCE to generate the BankingTestData.xlsx file.
Usage: python testdata/create_testdata.py
"""

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
import os

OUTPUT_FILE = os.path.join(os.path.dirname(__file__), "BankingTestData.xlsx")


def style_header_row(ws, num_cols):
    """Apply blue bold header style to row 1."""
    header_fill = PatternFill("solid", fgColor="1F4E79")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    for col in range(1, num_cols + 1):
        cell = ws.cell(row=1, column=col)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")


wb = openpyxl.Workbook()

# ── Sheet 1: Login ────────────────────────────────────────────────────────────
ws_login = wb.active
ws_login.title = "Login"
ws_login.append(["username", "password", "expected", "description"])
ws_login.append(["john",       "demo",       "success", "Valid user login"])
ws_login.append(["wronguser",  "wrongpass",  "failure", "Invalid username/password"])
ws_login.append(["",           "",           "failure", "Empty credentials"])
ws_login.append(["john",       "wrongpass",  "failure", "Valid user, wrong password"])
style_header_row(ws_login, 4)

# ── Sheet 2: Loans ────────────────────────────────────────────────────────────
ws_loans = wb.create_sheet("Loans")
ws_loans.append(["amount", "down_payment", "expected_status", "description"])
ws_loans.append(["1000",    "100",  "Approved", "Standard personal loan"])
ws_loans.append(["500",     "50",   "Approved", "Small loan"])
ws_loans.append(["200",     "20",   "Approved", "Micro loan"])
ws_loans.append(["999999999", "10", "Denied",   "Unrealistically high loan"])
ws_loans.append(["9999999",  "1",   "Denied",   "Very high loan with minimal down payment"])
style_header_row(ws_loans, 4)

# ── Sheet 3: Transfers ────────────────────────────────────────────────────────
ws_transfer = wb.create_sheet("Transfers")
ws_transfer.append(["amount", "from_index", "to_index", "expected_result", "description"])
ws_transfer.append(["100", "0", "1", "Transfer Complete", "Normal transfer"])
ws_transfer.append(["50",  "0", "1", "Transfer Complete", "Small transfer"])
ws_transfer.append(["200", "0", "1", "Transfer Complete", "Medium transfer"])
style_header_row(ws_transfer, 5)

# ── Sheet 4: Transactions ─────────────────────────────────────────────────────
ws_tx = wb.create_sheet("Transactions")
ws_tx.append(["account_index", "activity_type", "expected_display", "description"])
ws_tx.append(["0", "All",    "visible", "View all transactions"])
ws_tx.append(["0", "Credit", "visible", "View credit transactions"])
ws_tx.append(["0", "Debit",  "visible", "View debit transactions"])
style_header_row(ws_tx, 4)

wb.save(OUTPUT_FILE)
print(f"✅ Test data file created: {OUTPUT_FILE}")
