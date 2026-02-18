# 📋 Playwright Python Cheatsheet

> Quick reference for commands and patterns I've learned.
> This grows as we progress through the 12 prompts.

---

## 🚀 Setup Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install

# Run all tests
pytest -v

# Run with visible browser
pytest --headed

# Run slow (for learning)
pytest --headed --slowmo=500
```

---

## 📁 Project Structure (After Prompt 3)

```
steps_FW_PP_fromV3/
├── data/
│   └── config.yaml        ← Settings file
├── pages/
│   ├── __init__.py
│   ├── base_page.py       ← Parent class (template)
│   └── home_page.py       ← Page object
├── tests/
│   └── test_basic.py      ← Tests
├── utils/
│   ├── __init__.py
│   └── config_reader.py   ← Reads YAML config
├── conftest.py            ← Python path setup
├── pytest.ini             ← Pytest settings
└── requirements.txt       ← Dependencies
```

---

## 🎭 Playwright Basics (Prompt 1)

```python
from playwright.sync_api import Page, expect

def test_example(page: Page):
    # Go to website
    page.goto("https://example.com")
    
    # Check title
    expect(page).to_have_title("Example")
```

---

## 🧪 Pytest Basics

```python
# Test function must start with "test_"
def test_something(page: Page):
    pass

# page is a "fixture" - auto-created by pytest-playwright
```

---

## 🏗️ Page Object Model (Prompt 2)

```python
# pages/base_page.py - Template for all pages
class BasePage:
    def __init__(self, page: Page):
        self.page = page
    
    def navigate(self, url):
        self.page.goto(url)
```

```python
# pages/home_page.py - Specific page
class HomePage(BasePage):
    def open(self):
        self.navigate("https://...")
```

```python
# tests/test_basic.py - Using page object
def test_example(page: Page):
    home_page = HomePage(page)
    home_page.open()
```

---

## ⚙️ Configuration (Prompt 3)

```yaml
# data/config.yaml
base_url: "https://the-internet.herokuapp.com"
browser:
  type: "chromium"
  headless: false
```

```python
# Reading config
from utils.config_reader import ConfigReader

config = ConfigReader()
config.get("base_url")        # → "https://..."
config.get("browser.type")    # → "chromium" (dot notation)
```

---

## 📄 JSON Test Data (Prompt 4)

```json
// data/test_data.json
{
    "login": {
        "valid_user": {
            "username": "tomsmith"
        }
    }
}
```

```python
# Reading JSON data
from utils.data_reader import DataReader

data = DataReader()
data.get("login.valid_user.username")  # → "tomsmith"
```

---

## 🎯 Locators (Finding Elements)

```python
# By ID
"#username"              # id="username"

# By CSS
"button[type='submit']"  # <button type="submit">

# By class
".flash.success"         # class="flash success"
```

---

## 🖱️ Playwright Actions

```python
page.fill("#username", "tom")    # Type text
page.click("button")              # Click
page.goto("https://...")          # Navigate

# Assertions
expect(page).to_have_title("...")
expect(locator).to_contain_text("...")
```

---

## 🐛 Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError: No module named 'pages'` | Python can't find your folders | Add `conftest.py` with sys.path |
| `greenlet build error` | Old package + new Python 3.13 | Use `playwright>=1.44.0` |

---

## 🏷️ Test Markers (Prompt 10)

### Register Markers in pytest.ini
```ini
[pytest]
markers =
    smoke: Quick tests to verify basic functionality
    regression: Full regression test suite
    login: Tests related to login functionality
    slow: Tests that take a long time
```

### Apply Markers to Tests
```python
@pytest.mark.smoke
@pytest.mark.login
def test_login_page_loads():
    ...

@pytest.mark.regression
@pytest.mark.slow
def test_full_workflow():
    ...
```

### Run by Marker
```bash
pytest -m smoke                    # Only smoke tests
pytest -m login                    # Only login tests
pytest -m "not slow"               # Skip slow tests
pytest -m "smoke and login"        # Both markers
pytest -m "smoke or regression"    # Either marker
pytest -m "regression and not slow"  # Combine
```

### Skip Tests
```python
# Always skip
@pytest.mark.skip(reason="Bug #123")
def test_broken():
    ...

# Skip if condition
@pytest.mark.skipif(sys.platform == "win32", reason="Windows only")
def test_unix_only():
    ...
```

### Useful Commands
```bash
pytest --markers           # List all markers
pytest -m smoke --collect-only  # See what would run
```

---

## 📝 Useful Commands

| Command | What it does |
|---------|--------------|
| `pytest -v` | Verbose output |
| `pytest -s` | Show print statements |
| `pytest --headed` | Show browser |
| `pytest --headed --slowmo=500` | Slow + visible |
| `pytest -k "test_name"` | Run specific test |
| `pip list` | Show installed packages |
| `pip install -r requirements.txt` | Install from list |

---

## 💡 Key Concepts

| Concept | One-Line Explanation |
|---------|---------------------|
| **pip** | App Store for Python |
| **pytest.ini** | Instructions for pytest |
| **Fixture** | Auto-setup (like `page`) |
| **POM** | One class per page |
| **Inheritance** | Child gets parent methods |
| **config.yaml** | Settings in ONE file |

---

## 📊 HTML Reports (Prompt 11)

### Generate Report
```bash
# Auto-generate with timestamp
pytest tests/ -v

# Specify report path
pytest tests/ --html=reports/my_report.html
```

### Key Hooks in conftest.py
```python
# Before tests - setup
def pytest_configure(config):
    reports_dir.mkdir(exist_ok=True)
    config._metadata = {"Project": "...", "Environment": "dev"}

# Set report title
def pytest_html_report_title(report):
    report.title = "🎭 Playwright Test Report"

# After each test - capture screenshot on failure
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed:
        # Take and embed screenshot
```

### Open Report
```bash
open reports/report_*.html
```

---
