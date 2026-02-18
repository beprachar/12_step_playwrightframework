"""
Example: Using screenshot from page object.
"""

from pages.login_page import LoginPage


def test_using_page_screenshot(login_page: LoginPage):
    """
    Example: Page object takes its own screenshot.
    """
    login_page.open()
    login_page.take_screenshot("login_page_opened")  # ← From BasePage!
    
    login_page.login("tomsmith", "SuperSecretPassword!")
    login_page.take_screenshot("login_completed")    # ← Easy!
    
    login_page.verify_success_message("secure area")