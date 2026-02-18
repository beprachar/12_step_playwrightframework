"""
Basic Test - Now uses environment config!
"""

from playwright.sync_api import Page

from pages.home_page import HomePage


def test_homepage_title(page: Page, base_url: str):
    """
    Test: Open the homepage and verify the title.
    
    Now uses base_url from environment config!
    """
    home_page = HomePage(page, base_url)
    home_page.open()
    home_page.verify_title()