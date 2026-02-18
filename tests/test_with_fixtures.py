"""
Tests using custom fixtures - Much cleaner!
"""

from pages.login_page import LoginPage
from pages.home_page import HomePage


def test_homepage_with_fixture(home_page: HomePage):
    """
    Test: Verify homepage title.
    
    Notice: No need to create HomePage manually!
    """
    home_page.open()
    home_page.verify_title()


def test_login_with_fixture(login_page: LoginPage):
    """
    Test: Login with valid credentials.
    
    Notice: LoginPage is ready to use!
    """
    login_page.open()
    login_page.login("tomsmith", "SuperSecretPassword!")
    login_page.verify_success_message("secure area")


def test_already_logged_in(logged_in_page: LoginPage):
    """
    Test: Verify something after login.
    
    Notice: Already logged in! No setup needed!
    """
    logged_in_page.verify_success_message("secure area")