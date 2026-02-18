"""
Base Page - Parent class for all page objects.
Now with screenshot support!
"""

from playwright.sync_api import Page

from utils.screenshot import take_screenshot


class BasePage:
    """
    Base class that all page objects inherit from.
    """
    
    def __init__(self, page: Page):
        self.page = page
    
    def navigate(self, url: str):
        """Navigate to a URL."""
        self.page.goto(url)
    
    def take_screenshot(self, name: str) -> str:
        """
        Take a screenshot of current page.
        
        Args:
            name: Screenshot name
        
        Returns:
            Path to saved screenshot
        
        Usage:
            login_page.take_screenshot("after_login")
        """
        return take_screenshot(self.page, name)