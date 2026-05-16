# 🏦 Banking Automation — Pytest-BDD + Selenium

**Capstone Project 2: Banking Loan & Financial Transaction Automation Testing**  
Framework: **Python + Selenium + Pytest-BDD**  
Test App: **Parabank** — http://parabank.parasoft.com

---

## 📁 Project Structure

```
banking_bdd/
│
├── features/                        ← Gherkin .feature files
│   ├── login.feature
│   ├── loan.feature
│   ├── fund_transfer.feature
│   ├── transaction.feature
│   └── account_registration.feature
│
├── steps/                           ← BDD step definitions
│   ├── login_steps.py
│   ├── loan_steps.py
│   ├── fund_transfer_steps.py
│   ├── transaction_steps.py
│   └── registration_steps.py
│
├── pages/                           ← Page Object Model (POM)
│   ├── base_page.py                 ← Base class with common helpers
│   ├── login_page.py
│   ├── loan_page.py
│   ├── fund_transfer_page.py
│   ├── transaction_page.py
│   └── registration_page.py
│
├── utils/
│   ├── api_utils.py                 ← REST API helpers (requests library)
│   ├── excel_utils.py               ← Read Excel test data (openpyxl)
│   └── report_utils.py             ← Custom HTML report generator
│
├── tests/
│   └── test_loan_api.py            ← Standalone REST API tests (pytest)
│
├── testdata/
│   ├── create_testdata.py           ← Run once to generate Excel file
│   └── BankingTestData.xlsx         ← Generated test data
│
├── reports/                         ← Auto-generated HTML reports + screenshots
├── conftest.py                      ← Global fixtures, hooks, screenshot on failure
├── pytest.ini                       ← Pytest configuration
└── requirements.txt
```

---

## ⚙️ Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Excel test data
```bash
python testdata/create_testdata.py
```

### 3. Create reports folder
```bash
mkdir -p reports
```

---

## ▶️ Running Tests

### Run all BDD tests
```bash
pytest steps/ -v
```

### Run specific feature
```bash
pytest steps/login_steps.py -v
pytest steps/loan_steps.py -v
pytest steps/fund_transfer_steps.py -v
pytest steps/transaction_steps.py -v
```

### Run API tests
```bash
pytest tests/test_loan_api.py -v
```

### Run on Firefox
```bash
pytest steps/ --browser=firefox -v
```

### Run in parallel (4 workers)
```bash
pytest steps/ -n 4 -v
```

### Run by marker
```bash
pytest steps/ -m login -v
pytest steps/ -m loan -v
```

### Generate HTML report
```bash
pytest steps/ --html=reports/report.html --self-contained-html
```

---

## 🌐 Parabank Test Credentials

| Field    | Value |
|----------|-------|
| URL      | http://parabank.parasoft.com/parabank/index.htm |
| Username | john  |
| Password | demo  |

> ⚠️ Parabank is a shared demo site. If tests fail intermittently, the site may be overloaded or reset. Re-register a fresh account if needed.

---

## 🔑 Key Concepts Used

| Concept | Where Used |
|---------|-----------|
| Gherkin BDD syntax | `features/*.feature` |
| `@given/@when/@then` | `steps/*.py` |
| `parsers.parse()` | Parameterized steps |
| `Scenario Outline + Examples` | Data-driven in `.feature` |
| Page Object Model | `pages/*.py` |
| Implicit + Explicit waits | `base_page.py` |
| `ThreadLocal`-style fixtures | `conftest.py` |
| Screenshot on failure | `pytest_bdd_step_error` hook |
| REST API testing | `utils/api_utils.py`, `tests/test_loan_api.py` |
| Excel data | `utils/excel_utils.py` |
| Parallel execution | `pytest-xdist` (`-n 4`) |
| HTML reports | `pytest-html` |

---

## 📊 Test Coverage

| Module | Scenarios |
|--------|-----------|
| Login | Valid, Invalid, Empty, Outline multi-user |
| Loan  | Approve, Deny, Zero-down, Data-driven outline |
| Fund Transfer | Success, Balance update, Small amount |
| Transactions | View history, Post-transfer verify, Filter |
| Registration | New user, Duplicate username |
| API | Accounts, Transactions, Loan, Transfer |

---

## 🐛 Troubleshooting

**ChromeDriver version mismatch**  
`webdriver-manager` auto-installs the correct version. If issues occur:
```bash
pip install --upgrade webdriver-manager
```

**Parabank site down/slow**  
Add explicit waits already in `base_page.py`. Increase timeout if needed:
```python
self.wait = WebDriverWait(driver, 30)  # increase from 15
```

**Step not found error**  
Make sure `scenarios("../features/xxx.feature")` path is correct relative to `steps/` folder.
