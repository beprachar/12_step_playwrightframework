"""
Tests with Logging - See what happens step by step!
"""

import logging

from pages.login_page import LoginPage
from pages.home_page import HomePage


def test_login_with_logging(login_page: LoginPage, logger: logging.Logger):
    """
    Test: Login with detailed logging.
    
    Watch the terminal to see each step!
    """
    logger.info("🚀 Starting login test")
    
    logger.info("Opening login page...")
    login_page.open()
    
    logger.info("Entering username: tomsmith")
    logger.info("Entering password: ********")
    login_page.login("tomsmith", "SuperSecretPassword!")
    
    logger.info("Verifying success message...")
    login_page.verify_success_message("secure area")
    
    logger.info("✅ Test completed successfully!")


def test_that_will_fail(login_page: LoginPage, logger: logging.Logger):
    """
    Test: This will FAIL to show screenshot feature!
    
    After failure, check screenshots/ folder.
    """
    logger.info("🚀 Starting test that will fail")
    
    logger.info("Opening login page...")
    login_page.open()
    
    logger.info("Logging in with WRONG credentials...")
    login_page.login("tomsmith", "SuperSecretPassword!")
    
    logger.info("Expecting WRONG message (will fail)...")
    login_page.verify_success_message("THIS WILL NOT MATCH")  # ← Fails here!
    
    logger.info("This line will never run")