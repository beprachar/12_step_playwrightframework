"""
Examples of using screenshots explicitly in tests.
"""

from playwright.sync_api import Page

from pages.login_page import LoginPage
from utils.screenshot import take_screenshot


def test_screenshot_before_login(page: Page, login_page: LoginPage):
    """
    Example: Take screenshot BEFORE an action.
    """
    login_page.open()
    
    # Screenshot before typing
    take_screenshot(page, "before_login")
    
    login_page.login("tomsmith", "SuperSecretPassword!")
    
    # Screenshot after login
    take_screenshot(page, "after_login")
    
    login_page.verify_success_message("secure area")


def test_screenshot_at_important_steps(page: Page, login_page: LoginPage):
    """
    Example: Screenshot at each important step.
    """
    login_page.open()
    take_screenshot(page, "step1_page_opened")
    
    # Fill username only
    page.fill("#username", "tomsmith")
    take_screenshot(page, "step2_username_filled")
    
    # Fill password
    page.fill("#password", "SuperSecretPassword!")
    take_screenshot(page, "step3_password_filled")
    
    # Click login
    page.click("button[type='submit']")
    take_screenshot(page, "step4_login_clicked")


def test_screenshot_on_condition(page: Page, login_page: LoginPage):
    """
    Example: Screenshot only when something unexpected happens.
    """
    login_page.open()
    login_page.login("tomsmith", "SuperSecretPassword!")
    
    # Check if success message exists
    success = page.locator(".flash.success")
    
    if not success.is_visible():
        # Something wrong! Take screenshot!
        take_screenshot(page, "unexpected_no_success_message")
        raise AssertionError("Success message not found!")