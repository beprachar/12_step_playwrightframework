# 🧠 Key Learnings

> Quick reference of what I learned

---

## Session 1 - February 14, 2026

### 1. pip = App Store for Python
```bash
pip install playwright          # Install one package
pip install -r requirements.txt # Install from list
```

### 2. Use `>=` for Newer Python
```txt
playwright>=1.44.0   # ✅ Works with Python 3.13
playwright==1.40.0   # ❌ May fail on new Python
```

### 3. See the Browser
```bash
pytest                        # Invisible (headless)
pytest --headed               # Visible
pytest --headed --slowmo=1000 # Visible + slow
```

### 4. How pytest Works
```
pytest.ini → Find tests → Prepare fixtures → Run → Report
```

### 5. Fixtures = Auto-Setup
```python
def test_example(page: Page):  # page is given to you automatically!
```
pytest-playwright opens browser and gives you `page`.

### 6. Importing Your Own Code vs Installed Packages
```python
from playwright.sync_api import Page  # ✅ Installed package (pip knows)
from pages.home_page import HomePage  # ❌ Your folder (Python doesn't know!)
```

**Fix:** Create `conftest.py` to tell Python where to look:
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
```

**Analogy:** 
- Installed packages = "Buy Coca-Cola" (everyone knows where)
- Your folders = "Mom's cookies" (need to say "in MY kitchen!")

---

## Session 1 (continued) - Prompt 2

### 7. Page Object Model (POM)
**Problem:** URL repeated in every test.
**Solution:** One class (HomePage) stores URL, tests just call methods.
```python
# Before ❌
page.goto("https://...")

# After ✅
home_page.open()
```

### 8. Inheritance
```python
class HomePage(BasePage):  # Gets BasePage methods for free
```

### 9. Configuration File (YAML)
**Problem:** Settings hardcoded in Python files.
**Solution:** Store in `config.yaml`, read with ConfigReader.

```yaml
# data/config.yaml
base_url: "https://the-internet.herokuapp.com"
```

```python
# Usage
config = ConfigReader()
url = config.get("base_url")          # Simple value
browser = config.get("browser.type")  # Nested value (dot notation)
```

**Benefit:** Change settings without touching Python code!

---

### 10. JSON Test Data (Prompt 4)
**Problem:** Test data (usernames, passwords) hardcoded in tests.
**Solution:** Store in `test_data.json`, read with DataReader.

```json
{
    "login": {
        "valid_user": {
            "username": "tomsmith",
            "password": "SuperSecretPassword!"
        }
    }
}
```

```python
data = DataReader()
data.get("login.valid_user.username")  # → "tomsmith"
```

### 11. Locators
**What:** How to find elements on a page.
```python
USERNAME_INPUT = "#username"      # id="username"
LOGIN_BUTTON = "button[type='submit']"  # button element
```

### 12. Playwright Actions
```python
page.fill("#username", "tom")     # Type into input
page.click("button")              # Click element
expect(locator).to_contain_text() # Verify text
```

### 13. CSV Test Data (Prompt 5)
**Problem:** JSON gets messy with many similar test cases.
**Solution:** Use CSV for table-like test data.

```csv
username,password,expected_result
tom,pass1,success
jane,wrongpass,failure
```

```python
reader = CSVReader("login_test_data.csv")
rows = reader.get_all_rows()  # → List of dictionaries
# [{"username": "tom", "password": "pass1"}, ...]
```

### 14. JSON vs CSV - When to Use?
| Use Case | Choose |
|----------|--------|
| Settings/Config | JSON or YAML |
| Many similar test cases | CSV |
| Nested/complex data | JSON |
| Easy Excel editing | CSV |

### 15. Loop = 1 Test (Not Multiple)
```python
def test_login_from_csv(page):   # ← 1 test
    for row in test_cases:        # ← Loop inside
        login(...)                # pytest counts this as 1 test!
```
**Next:** Prompt 6 will teach parameterized tests (1 row = 1 test)

---

## Session 1 (continued) - Prompt 6

### 16. Parameterized Tests (Prompt 6)
**Problem:** Loop inside test = 1 test (can't see which row failed).
**Solution:** `@pytest.mark.parametrize` makes each row a separate test.

```python
@pytest.mark.parametrize("test_case", test_data)
def test_login(page, test_case):
    # Runs ONCE per CSV row!
```

**Result:**
```
test_login[row1] PASSED
test_login[row2] PASSED
test_login[row3] FAILED  ← Know exactly which failed!
```

### 17. Custom Test IDs
**Problem:** Default names like `test_case0` are unclear.
**Solution:** Use `ids` parameter.

```python
def get_test_id(tc):
    return f"{tc['username']}-{tc['expected_result']}"

@pytest.mark.parametrize("test_case", test_data, ids=[get_test_id(tc) for tc in test_data])
```

**Result:** `test_login[tomsmith-success]` instead of `test_login[test_case0]`

---

### 18. Multi-Environment Setup (Prompt 7)
**Problem:** Same tests need to run on different environments (dev, staging, prod).
**Solution:** Separate config files + `--env` command line option.

### 19. How Multi-Environment Components Connect

**The 5 Pieces:**

| Component | File | Purpose |
|-----------|------|---------|
| Environment Files | `data/environments/*.yaml` | Store settings per env |
| ConfigReader | `utils/config_reader.py` | Read correct YAML file |
| pytest_addoption | `conftest.py` | Accept `--env` option |
| config fixture | `conftest.py` | Create & share ConfigReader |
| base_url fixture | `conftest.py` | Quick URL access |

### 20. The Flow When You Run `pytest --env=staging`

```
Step 1: pytest starts
        ↓
Step 2: conftest.py loads automatically
        ↓
Step 3: pytest_addoption registers --env option
        pytest sees: --env=staging → stores "staging"
        ↓
Step 4: pytest finds test
        test_homepage_title(page, base_url)
        "I need 'page' and 'base_url' fixtures!"
        ↓
Step 5: base_url fixture needs config fixture
        ↓
Step 6: config fixture runs
        env = request.config.getoption("--env")  → "staging"
        return ConfigReader("staging")
        ↓
Step 7: ConfigReader reads staging.yaml
        base_url: "https://the-internet.herokuapp.com"
        ↓
Step 8: base_url fixture runs
        return config.get("base_url")
        ↓
Step 9: Test runs with staging URL!
```

### 21. Key Code Pieces

**1. Register --env option:**
```python
def pytest_addoption(parser):
    parser.addoption("--env", default="dev")
```

**2. Create config from --env:**
```python
@pytest.fixture
def config(request):
    env = request.config.getoption("--env")
    return ConfigReader(env)
```

**3. Get URL from config:**
```python
@pytest.fixture
def base_url(config):
    return config.get("base_url")
```

**4. Test uses base_url:**
```python
def test_example(page, base_url):
    home_page = HomePage(page, base_url)
```

### 22. Restaurant Analogy 🍽️

| Step | Restaurant | Your Test |
|------|------------|-----------|
| 1 | "Table for staging" | `--env=staging` |
| 2 | Host checks reservations | `pytest_addoption` |
| 3 | Seated at staging table | `config` fixture |
| 4 | Waiter brings staging menu | `ConfigReader` reads staging.yaml |
| 5 | Waiter brings drink | `base_url` fixture |
| 6 | You eat! | Test runs! |

---

_Last Updated: Session 1 - Prompt 7_

---

## Session 1 (continued) - Prompt 8

### 23. Pytest Fixtures (Prompt 8)
**Problem:** Repeated setup code in every test.
**Solution:** Create fixtures that do the setup for you.

```python
# BEFORE (repeated in every test)
def test_login(page, base_url):
    login_page = LoginPage(page, base_url)  # Manual setup
    login_page.open()                        # Manual open
    login_page.login(...)

# AFTER (fixture does it)
def test_login(login_page):
    login_page.open()
    login_page.login(...)
```

### 24. Fixture = Kitchen Staff 🍳
| Without Fixtures | With Fixtures |
|------------------|---------------|
| You cook your own food | Chef cooks for you |
| You set the table | Waiter sets table |
| You clean up after | Staff cleans up |

### 25. Fixture Scope
| Scope | When It Runs | Use Case |
|-------|--------------|----------|
| `function` | Once per test | Fresh page each test |
| `class` | Once per class | Shared setup |
| `session` | Once for ALL tests | Config, DB connection |

```python
@pytest.fixture(scope="function")  # Default - each test
def login_page(page):
    ...

@pytest.fixture(scope="session")   # Once for all tests
def config():
    ...
```

### 26. Creating Page Object Fixtures

```python
# In conftest.py

@pytest.fixture
def home_page(page, base_url):
    """Fixture provides ready HomePage."""
    return HomePage(page, base_url)

@pytest.fixture
def login_page(page, base_url):
    """Fixture provides ready LoginPage."""
    return LoginPage(page, base_url)

@pytest.fixture
def logged_in_page(login_page):
    """Fixture provides ALREADY logged in page!"""
    login_page.open()
    login_page.login("tomsmith", "SuperSecretPassword!")
    return login_page
```

### 27. Using Fixtures in Tests

```python
# Just ask for what you need!
def test_homepage(home_page):        # ← Gets HomePage
    home_page.open()

def test_login(login_page):          # ← Gets LoginPage
    login_page.open()

def test_after_login(logged_in_page): # ← Already logged in!
    logged_in_page.verify_success_message("secure")
```

### 28. Fixtures Can Use Other Fixtures

```
page (from pytest-playwright)
  ↓
base_url (uses config)
  ↓
login_page (uses page + base_url)
  ↓
logged_in_page (uses login_page)
```

**Fixtures chain together automatically!**

---

_Last Updated: Session 1 - Prompt 8_

---

## Session 1 (continued) - Prompt 9

### 29. Logging & Screenshots (Prompt 9)
**Problem:** When test fails, you don't know what happened or what screen looked like.
**Solution:** Logging records steps, screenshots capture the screen.

### 30. Python Logging Basics
```python
import logging

logger = setup_logger("test_name")
logger.info("Starting test...")      # Normal info
logger.warning("Something odd...")   # Warning
logger.error("Test failed!")         # Error
```

**Output in logs/test_2026-02-16.log:**
```
2026-02-16 10:30:15 | INFO     | Starting test...
2026-02-16 10:30:16 | WARNING  | Something odd...
2026-02-16 10:30:17 | ERROR    | Test failed!
```

### 31. Screenshot - 3 Ways to Use

| Method | When to Use | Code |
|--------|-------------|------|
| Automatic | On test failure | Hook does it |
| Explicit | Specific moment | `take_screenshot(page, "name")` |
| Page Object | After actions | `login_page.take_screenshot("name")` |

```python
# Method 1: Automatic (in conftest.py hook)
# No code needed - happens on failure!

# Method 2: Explicit in test
from utils.screenshot import take_screenshot
take_screenshot(page, "before_login")

# Method 3: From page object
login_page.take_screenshot("after_login")
```

### 32. pytest Hook Explained

```python
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield              # Wait for test
    report = outcome.get_result() # Get result
    
    if report.when == "call" and report.failed:
        take_screenshot(...)      # Capture on failure!
```

| Part | Meaning |
|------|---------|
| `@pytest.hookimpl` | "This is a pytest hook" |
| `hookwrapper=True` | "Run before AND after test" |
| `yield` | "Wait for test to finish" |
| `report.when == "call"` | "Actual test (not setup)" |
| `report.failed` | "Did test fail?" |

### 33. Security Guard Analogy 🔒

```
Hook = Security Guard
─────────────────────
1. Guard watches entrance (hookwrapper)
2. Person enters (test runs)
3. Guard checks: "Alarm?" (report.failed)
4. If yes → Take photo! (screenshot)
```

---

_Last Updated: Session 1 - Prompt 9_

---

## Session 1 (continued) - Prompt 10

### 34. Test Markers (Prompt 10)
**Problem:** 50 tests, but sometimes you only want to run some.
**Solution:** Add labels (markers) to tests, then filter by label.

### 35. Clothing Tag Analogy 🏷️
| Marker | Like Clothing Tag |
|--------|-------------------|
| `@pytest.mark.smoke` | 👔 "Formal" tag |
| `@pytest.mark.slow` | 🧥 "Winter" tag |
| `@pytest.mark.login` | 👗 "Party" tag |

**Filter your closet (tests) by tags!**

### 36. Register Markers in pytest.ini
```ini
[pytest]
markers =
    smoke: Quick tests
    regression: Full tests
    login: Login tests
    slow: Slow tests
```

**Why register?** Avoids "Unknown marker" warning!

### 37. Apply Markers to Tests
```python
@pytest.mark.smoke        # One marker
@pytest.mark.login        # Multiple markers OK!
def test_login_loads():
    ...
```

### 38. Run Tests by Marker
```bash
pytest -m smoke              # Only smoke
pytest -m "not slow"         # Skip slow
pytest -m "smoke and login"  # Both required
pytest -m "smoke or login"   # Either one
```

### 39. Skip Tests
```python
# Always skip (broken feature)
@pytest.mark.skip(reason="Bug #123")
def test_broken():
    ...

# Skip based on condition
@pytest.mark.skipif(
    condition=True,
    reason="Only on Linux"
)
def test_linux_only():
    ...
```

### 40. Common Marker Categories

| Category | Purpose | When to Run |
|----------|---------|-------------|
| `smoke` | Quick sanity check | Every deploy |
| `regression` | Full test suite | Nightly |
| `slow` | Time-consuming | Weekly |
| `login` / `homepage` | Feature-specific | When feature changes |

---

_Last Updated: Session 1 - Prompt 10_

---

## Session 1 (continued) - Prompt 11

### 41. HTML Reports (Prompt 11)
**Problem:** Terminal output is hard to share with team/managers.
**Solution:** Generate beautiful HTML reports with pytest-html.

### 42. Report Card Analogy 📺
| Terminal Output | HTML Report |
|-----------------|-------------|
| Quick text results | Pretty report card |
| Only you see it | Share with managers |
| No pictures | Has charts & screenshots |

### 43. The 5 Report Components

| # | Component | Where | Purpose |
|---|-----------|-------|---------|
| 1 | pytest-html plugin | Installed package | Creates HTML |
| 2 | pytest_configure | conftest.py | Setup before tests |
| 3 | pytest_metadata | conftest.py | Add info to report |
| 4 | pytest_runtest_makereport | conftest.py | Capture screenshots |
| 5 | pytest_html_report_title | conftest.py | Set report title |

### 44. How Report Generation Works

```
TIME →
─────────────────────────────────────────────────────────────→

1. pytest starts
   │
2. │ pytest_configure (BEFORE tests)
   │    ├── Create reports/ folder
   │    ├── Set filename: report_20260217_192020.html
   │    └── Add metadata (Project, Environment)
   │
3. │ Tests run...
   │    │
   │    ├── test_1 → PASSED ✅
   │    │   └── pytest_runtest_makereport (no screenshot)
   │    │
   │    ├── test_2 → FAILED ❌
   │    │   └── pytest_runtest_makereport
   │    │       ├── Take screenshot
   │    │       └── Embed in report (base64)
   │    │
   │    └── test_3 → SKIPPED ⏭️
   │
4. │ pytest-html generates report.html
   │
5. DONE! Open in browser 🎉
```

### 45. Key Hook Functions

**pytest_configure (Before ALL tests):**
```python
def pytest_configure(config):
    # Create reports folder
    reports_dir.mkdir(exist_ok=True)
    
    # Set report filename with timestamp
    config.option.htmlpath = "reports/report_20260217.html"
    
    # Add metadata
    config._metadata = {"Project": "...", "Environment": "dev"}
```

**pytest_runtest_makereport (After EACH test):**
```python
if report.failed:
    # Take screenshot
    screenshot_path = take_screenshot(page, item.name)
    
    # Embed in report
    screenshot_data = base64.b64encode(image)
    extras.append(html_extras.image(screenshot_data))
```

### 46. Run and Generate Report

```bash
# Run tests (report auto-generated)
pytest tests/test_with_markers.py -v

# Open report
open reports/report_*.html
```

### 47. What's in the Report

```
┌─────────────────────────────────────────────────────┐
│  🎭 Playwright Test Report                          │
├─────────────────────────────────────────────────────┤
│  Environment: dev                                   │
│  Timestamp: 2026-02-17 19:20:20                    │
├─────────────────────────────────────────────────────┤
│  5 Passed | 0 Failed | 2 Skipped                   │
├─────────────────────────────────────────────────────┤
│  ✅ test_homepage_loads         00:00:02           │
│  ✅ test_login_page_loads       00:00:01           │
│  ✅ test_valid_login            00:00:03           │
│  ⏭️ test_broken_feature (Bug #123)                 │
└─────────────────────────────────────────────────────┘
```

---

_Last Updated: Session 1 - Prompt 11_
