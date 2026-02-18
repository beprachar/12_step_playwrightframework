# 🎭 Playwright Python Test Framework

> Enterprise-grade test automation framework built with Playwright + Python + pytest

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🏗️ Page Object Model | Organized, maintainable test code |
| ⚙️ Multi-Environment | dev, staging, prod configs |
| 📊 HTML Reports | Beautiful, shareable reports |
| 📸 Auto Screenshots | Captures screen on failure |
| 📝 Logging | Step-by-step test tracking |
| 🏷️ Test Markers | Filter tests (smoke, regression) |
| 📄 Data-Driven | JSON & CSV test data support |

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
playwright install
```

### 2. Run Tests
```bash
# Run all tests
pytest tests/ -v --headed

# Run smoke tests only
pytest -m smoke -v --headed

# Run on specific environment
pytest tests/ --env=staging -v
```

### 3. View Report
```bash
open reports/report_*.html
```

---

## 📁 Project Structure

```
├── data/                 # Test data & configs
│   ├── environments/     # Environment configs
│   ├── test_data.json    # JSON test data
│   └── login_data.csv    # CSV test data
├── pages/                # Page objects
├── tests/                # Test files
├── utils/                # Utilities
├── reports/              # HTML reports
├── logs/                 # Log files
└── screenshots/          # Failure screenshots
```

---

## 🏷️ Test Markers

```bash
pytest -m smoke           # Quick sanity tests
pytest -m regression      # Full test suite
pytest -m login           # Login-related tests
pytest -m "not slow"      # Skip slow tests
```

---

## ⚙️ Environments

```bash
pytest --env=dev          # Development (default)
pytest --env=staging      # Staging
pytest --env=prod         # Production
```

---

## 📚 Documentation

- [Initial Plan](docs/INITIAL_PLAN.md) - 12-step learning roadmap
- [Key Learnings](docs/KEY_LEARNINGS.md) - Concepts learned
- [Cheatsheet](docs/CHEATSHEET.md) - Quick reference

---

## 🎓 Built With

- **Playwright** - Browser automation
- **pytest** - Test framework
- **pytest-html** - HTML reports
- **PyYAML** - Config files

---

Made with ❤️ while learning Playwright!