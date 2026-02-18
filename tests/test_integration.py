"""
🎯 Integration Test - Uses ALL Framework Features!

This test demonstrates:
✅ Page Object Model (LoginPage, HomePage)
✅ Configuration (base_url from environment)
✅ Fixtures (login_page, logger)
✅ Logging (step-by-step tracking)
✅ Screenshots (on failure)
✅ Markers (smoke, regression)
✅ HTML Reports (auto-generated)

Run with:
    pytest tests/test_integration.py -v --headed --env=staging
"""

import logging
import pytest

from pages.login_page import LoginPage
from pages.home_page import HomePage


# ============================================
# SMOKE TESTS (Quick verification)
# ============================================

@pytest.mark.smoke
@pytest.mark.homepage
def test_homepage_accessible(home_page: HomePage, logger: logging.Logger):
    """
    Smoke Test: Verify homepage loads.
    
    Features used:
    - home_page fixture (Page Object)
    - logger fixture (Logging)
    - Markers (smoke, homepage)
    """
    logger.info("🚀 Starting smoke test: Homepage accessible")
    
    logger.info("Step 1: Opening homepage")
    home_page.open()
    
    logger.info("Step 2: Verifying title")
    home_page.verify_title()
    
    logger.info("✅ Smoke test passed!")


@pytest.mark.smoke
@pytest.mark.login
def test_login_page_accessible(login_page: LoginPage, logger: logging.Logger):
    """
    Smoke Test: Verify login page loads.
    
    Features used:
    - login_page fixture (Page Object)
    - logger fixture (Logging)
    - Markers (smoke, login)
    """
    logger.info("🚀 Starting smoke test: Login page accessible")
    
    logger.info("Step 1: Opening login page")
    login_page.open()
    
    logger.info("Step 2: Taking screenshot of login page")
    login_page.take_screenshot("login_page_loaded")
    
    logger.info("✅ Smoke test passed!")


# ============================================
# REGRESSION TESTS (Full functionality)
# ============================================

@pytest.mark.regression
@pytest.mark.login
def test_valid_login_flow(login_page: LoginPage, logger: logging.Logger):
    """
    Regression Test: Complete login flow with valid credentials.
    
    Features used:
    - login_page fixture (Page Object)
    - logger fixture (Logging)
    - Markers (regression, login)
    - Screenshot (captured manually)
    """
    logger.info("🚀 Starting regression test: Valid login flow")
    
    logger.info("Step 1: Opening login page")
    login_page.open()
    
    logger.info("Step 2: Entering valid credentials")
    login_page.login("tomsmith", "SuperSecretPassword!")
    
    logger.info("Step 3: Verifying success message")
    login_page.verify_success_message("secure area")
    
    logger.info("Step 4: Taking success screenshot")
    login_page.take_screenshot("login_success")
    
    logger.info("✅ Regression test passed!")


@pytest.mark.regression
@pytest.mark.login
def test_invalid_login_shows_error(login_page: LoginPage, logger: logging.Logger):
    """
    Regression Test: Invalid login shows error message.
    
    Features used:
    - login_page fixture (Page Object)
    - logger fixture (Logging)
    - Markers (regression, login)
    """
    logger.info("🚀 Starting regression test: Invalid login error")
    
    logger.info("Step 1: Opening login page")
    login_page.open()
    
    logger.info("Step 2: Entering invalid credentials")
    login_page.login("wronguser", "wrongpassword")
    
    logger.info("Step 3: Verifying error message")
    login_page.verify_error_message("Your username is invalid!")
    
    logger.info("✅ Regression test passed!")


@pytest.mark.regression
@pytest.mark.login
def test_empty_credentials_shows_error(login_page: LoginPage, logger: logging.Logger):
    """
    Regression Test: Empty credentials show error.
    
    Features used:
    - login_page fixture (Page Object)
    - logger fixture (Logging)
    - Markers (regression, login)
    """
    logger.info("🚀 Starting regression test: Empty credentials")
    
    logger.info("Step 1: Opening login page")
    login_page.open()
    
    logger.info("Step 2: Clicking login without entering credentials")
    login_page.login("", "")
    
    logger.info("Step 3: Verifying error message")
    login_page.verify_error_message("Your username is invalid!")
    
    logger.info("✅ Regression test passed!")


# ============================================
# USING logged_in_page FIXTURE
# ============================================

@pytest.mark.regression
def test_secure_area_after_login(logged_in_page: LoginPage, logger: logging.Logger):
    """
    Regression Test: Verify secure area after login.
    
    Features used:
    - logged_in_page fixture (Already logged in!)
    - logger fixture (Logging)
    """
    logger.info("🚀 Starting test: Secure area verification")
    logger.info("(Note: Already logged in via fixture!)")
    
    logger.info("Step 1: Verifying we're in secure area")
    logged_in_page.verify_success_message("secure area")
    
    logger.info("Step 2: Taking screenshot of secure area")
    logged_in_page.take_screenshot("secure_area")
    
    logger.info("✅ Test passed!")