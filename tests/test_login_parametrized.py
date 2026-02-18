"""
Login Tests - Parameterized with better names!
"""

import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage
from utils.csv_reader import CSVReader


# Load CSV data
csv_reader = CSVReader("login_test_data.csv")
test_data = csv_reader.get_all_rows()


def get_test_id(test_case: dict) -> str:
    """Create a readable test name from test data."""
    username = test_case.get("username", "empty")
    result = test_case.get("expected_result", "unknown")
    return f"{username}-{result}"


@pytest.mark.parametrize("test_case", test_data, ids=[get_test_id(tc) for tc in test_data])
def test_login(page: Page, test_case: dict):
    """
    Test: Login with data from CSV.
    
    Each CSV row = 1 separate test!
    """
    username = test_case["username"]
    password = test_case["password"]
    expected_result = test_case["expected_result"]
    expected_message = test_case["expected_message"]
    
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, password)
    
    if expected_result == "success":
        login_page.verify_success_message(expected_message)
    else:
        login_page.verify_error_message(expected_message)