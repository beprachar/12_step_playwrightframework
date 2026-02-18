"""
Home Page - Now uses environment-based config!
"""

from playwright.sync_api import expect

from pages.base_page import BasePage


class HomePage(BasePage):
    """
    Page object for the Home Page.
    """
    
    EXPECTED_TITLE = "The Internet"
    
    def __init__(self, page, base_url: str):
        """
        Initialize HomePage.
        
        Args:
            page: Playwright page
            base_url: Base URL from environment config
        """
        super().__init__(page)
        self.url = base_url
    
    def open(self):
        """Open the home page."""
        self.navigate(self.url)
    
    def verify_title(self):
        """Verify the page title is correct."""
        expect(self.page).to_have_title(self.EXPECTED_TITLE)