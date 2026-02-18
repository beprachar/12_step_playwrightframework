"""
Login Page - Page object for the login page.
"""

from playwright.sync_api import expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    """
    Page object for Login Page.
    """
    
    # Locators
    USERNAME_INPUT = "#username"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "button[type='submit']"
    SUCCESS_MESSAGE = ".flash.success"
    ERROR_MESSAGE = ".flash.error"
    
    def __init__(self, page, base_url: str):
        """
        Initialize LoginPage.
        
        Args:
            page: Playwright page
            base_url: Base URL from environment config
        """
        super().__init__(page)
        self.base_url = base_url
    
    def open(self):
        """Open the login page."""
        self.navigate(f"{self.base_url}/login")
    
    def login(self, username: str, password: str):
        """Perform login."""
        self.page.fill(self.USERNAME_INPUT, username)
        self.page.fill(self.PASSWORD_INPUT, password)
        self.page.click(self.LOGIN_BUTTON)
    
    def verify_success_message(self, expected_text: str):
        """Verify success message contains expected text."""
        expect(self.page.locator(self.SUCCESS_MESSAGE)).to_contain_text(expected_text)
    
    def verify_error_message(self, expected_text: str):
        """Verify error message contains expected text."""
        expect(self.page.locator(self.ERROR_MESSAGE)).to_contain_text(expected_text)