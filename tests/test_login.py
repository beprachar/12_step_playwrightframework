"""
Login Tests - Using JSON test data!
"""

from playwright.sync_api import Page

from pages.login_page import LoginPage
from utils.data_reader import DataReader


# Load test data once
data = DataReader()


def test_valid_login(page: Page):
    """
    Test: Login with valid credentials.
    
    Data comes from: test_data.json → login → valid_user
    """
    # Get test data from JSON
    username = data.get("login.valid_user.username")
    password = data.get("login.valid_user.password")
    expected = data.get("login.valid_user.expected_message")
    
    # Use page object
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, password)
    login_page.verify_success_message(expected)


def test_invalid_login(page: Page):
    """
    Test: Login with invalid credentials.
    
    Data comes from: test_data.json → login → invalid_user
    """
    # Get test data from JSON
    username = data.get("login.invalid_user.username")
    password = data.get("login.invalid_user.password")
    expected = data.get("login.invalid_user.expected_message")
    
    # Use page object
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, password)
    login_page.verify_error_message(expected)