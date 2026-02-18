"""
Tests with Markers - Organize and filter your tests!
"""

import pytest

from pages.login_page import LoginPage
from pages.home_page import HomePage


# ============================================
# Smoke Tests (Quick, run often)
# ============================================

@pytest.mark.smoke
@pytest.mark.homepage
def test_homepage_loads(home_page: HomePage):
    """
    Smoke test: Can we open the homepage?
    
    Markers: smoke, homepage
    Run with: pytest -m smoke
    """
    home_page.open()
    home_page.verify_title()


@pytest.mark.smoke
@pytest.mark.login
def test_login_page_loads(login_page: LoginPage):
    """
    Smoke test: Can we open the login page?
    
    Markers: smoke, login
    Run with: pytest -m smoke
    """
    login_page.open()
    # Just verify page loads (no actual login)


# ============================================
# Regression Tests (Full tests)
# ============================================

@pytest.mark.regression
@pytest.mark.login
def test_valid_login(login_page: LoginPage):
    """
    Regression test: Full login flow.
    
    Markers: regression, login
    Run with: pytest -m regression
    """
    login_page.open()
    login_page.login("tomsmith", "SuperSecretPassword!")
    login_page.verify_success_message("secure area")


@pytest.mark.regression
@pytest.mark.login
def test_invalid_login(login_page: LoginPage):
    """
    Regression test: Invalid login shows error.
    
    Markers: regression, login
    """
    login_page.open()
    login_page.login("wronguser", "wrongpass")
    login_page.verify_error_message("Your username is invalid!")


# ============================================
# Slow Tests (Skip during quick runs)
# ============================================

@pytest.mark.slow
@pytest.mark.regression
def test_slow_operation(home_page: HomePage):
    """
    Slow test: This takes time.
    
    Skip with: pytest -m "not slow"
    """
    import time
    home_page.open()
    time.sleep(3)  # Simulating slow operation
    home_page.verify_title()


# ============================================
# Skip Tests (Temporarily broken)
# ============================================

@pytest.mark.skip(reason="Bug #123 - Login button not working")
def test_broken_feature(login_page: LoginPage):
    """
    This test is skipped because feature is broken.
    """
    login_page.open()
    # ... test code


@pytest.mark.skipif(
    condition=True,  # Could be: sys.platform == "win32"
    reason="Only runs on specific condition"
)
def test_conditional_skip(home_page: HomePage):
    """
    This test skips based on a condition.
    """
    home_page.open()