"""
Login Tests - Using CSV test data!

This demonstrates:
- Reading test data from CSV
- Running multiple test cases from one file
"""

from playwright.sync_api import Page

from pages.login_page import LoginPage
from utils.csv_reader import CSVReader


# Load CSV data
csv_reader = CSVReader("login_test_data.csv")
test_cases = csv_reader.get_all_rows()


def test_login_from_csv(page: Page):
    """
    Test: Run login tests for ALL rows in CSV.
    
    This runs ONE test that checks ALL rows.
    (In Prompt 6, we'll learn to run SEPARATE tests per row!)
    """
    login_page = LoginPage(page)
    
    for row in test_cases:
        # Get data from row
        username = row["username"]
        password = row["password"]
        expected_result = row["expected_result"]
        expected_message = row["expected_message"]
        
        print(f"\n🧪 Testing: {username} / {password}")
        
        # Open login page (fresh for each test)
        login_page.open()
        
        # Perform login
        login_page.login(username, password)
        
        # Verify result
        if expected_result == "success":
            login_page.verify_success_message(expected_message)
            # Go back to login page for next test
            login_page.open()
        else:
            login_page.verify_error_message(expected_message)