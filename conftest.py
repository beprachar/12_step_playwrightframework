"""
Pytest configuration file.

Features:
- Environment selection (--env)
- Page object fixtures
- Logging
- Screenshot on failure
- HTML report generation
"""

import sys
import base64
from pathlib import Path
from datetime import datetime

import pytest

# Add project root to Python path
sys.path.insert(0, str(Path(__file__).parent))

from utils.config_reader import ConfigReader
from utils.logger import setup_logger
from utils.screenshot import take_screenshot
from pages.home_page import HomePage
from pages.login_page import LoginPage


# ============================================
# Command Line Options
# ============================================

def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="Environment to run tests against: dev, staging, prod"
    )


# ============================================
# Report Configuration
# ============================================

def pytest_configure(config):
    """
    Hook: Runs before tests start.
    Sets up reports folder and metadata.
    """
    # Create reports folder
    reports_dir = Path(__file__).parent / "reports"
    reports_dir.mkdir(exist_ok=True)
    
    # Auto-generate report filename with timestamp
    if config.option.htmlpath is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        config.option.htmlpath = str(reports_dir / f"report_{timestamp}.html")
    
    # Add metadata to report
    config._metadata = {
        "Project": "Playwright Framework",
        "Environment": config.getoption("--env", default="dev"),
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def pytest_html_report_title(report):
    """Set custom report title."""
    report.title = "🎭 Playwright Test Report"


@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    """Clean up metadata - remove unnecessary items."""
    metadata.pop("Packages", None)
    metadata.pop("Plugins", None)


# ============================================
# Config Fixtures (session scope)
# ============================================

@pytest.fixture(scope="session")
def config(request):
    """Provides config for the selected environment."""
    env = request.config.getoption("--env")
    return ConfigReader(env)


@pytest.fixture(scope="session")
def base_url(config):
    """Provides base URL for the selected environment."""
    return config.get("base_url")


# ============================================
# Logger Fixture
# ============================================

@pytest.fixture
def logger(request):
    """Provides logger for the test."""
    return setup_logger(request.node.name)


# ============================================
# Page Object Fixtures
# ============================================

@pytest.fixture
def home_page(page, base_url):
    """Provides HomePage object."""
    return HomePage(page, base_url)


@pytest.fixture
def login_page(page, base_url):
    """Provides LoginPage object."""
    return LoginPage(page, base_url)


@pytest.fixture
def logged_in_page(login_page):
    """Provides LoginPage ALREADY logged in."""
    login_page.open()
    login_page.login("tomsmith", "SuperSecretPassword!")
    return login_page


# ============================================
# Screenshot on Failure + Embed in Report
# ============================================

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook: Take screenshot on failure and embed in HTML report.
    """
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            # Take screenshot
            screenshot_path = take_screenshot(page, item.name)
            print(f"\n📸 Screenshot saved: {screenshot_path}")
            
            # Embed screenshot in HTML report
            try:
                from pytest_html import extras as html_extras
                
                with open(screenshot_path, "rb") as f:
                    screenshot_data = base64.b64encode(f.read()).decode()
                
                extras = getattr(report, "extras", [])
                extras.append(html_extras.image(screenshot_data, mime_type="image/png"))
                report.extras = extras
            except Exception:
                pass  # If embedding fails, screenshot is still saved to file