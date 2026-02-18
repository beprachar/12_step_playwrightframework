"""
Screenshot - Captures screenshots on test failure.
"""

from pathlib import Path
from datetime import datetime

from playwright.sync_api import Page


def take_screenshot(page: Page, name: str = "screenshot") -> str:
    """
    Take a screenshot and save it.
    
    Args:
        page: Playwright page
        name: Screenshot name (e.g., test name)
    
    Returns:
        Path to saved screenshot
    
    Usage:
        take_screenshot(page, "login_failed")
    """
    # Create screenshots folder
    screenshots_dir = Path(__file__).parent.parent / "screenshots"
    screenshots_dir.mkdir(exist_ok=True)
    
    # Filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{name}_{timestamp}.png"
    filepath = screenshots_dir / filename
    
    # Take screenshot
    page.screenshot(path=str(filepath))
    
    return str(filepath)