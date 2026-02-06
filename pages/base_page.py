from playwright.sync_api import Page, Locator, expect
from typing import Optional


class BasePage:
    """Base page class with common methods"""
    
    def __init__(self, page: Page):
        self.page = page
    
    def navigate_to(self, url: str) -> None:
        """Navigate to URL and wait for network idle"""
        self.page.goto(url, wait_until="domcontentloaded")
    
    def wait_for_element(self, locator: str, timeout: int = 30000) -> Locator:
        """Wait for element to be visible - supports comma-separated selectors"""
        # Handle comma-separated selectors (fallback options)
        selectors = [s.strip() for s in locator.split(',')]
        last_error = None
        
        for selector in selectors:
            try:
                element = self.page.locator(selector).first()
                element.wait_for(state="visible", timeout=5000)
                return element
            except Exception as e:
                last_error = e
                continue
        
        # If all selectors failed, try the first one with full timeout
        element = self.page.locator(selectors[0])
        element.wait_for(state="visible", timeout=timeout)
        return element
    
    def click_element(self, locator: str, timeout: int = 30000) -> None:
        """Click element after waiting for visibility - supports comma-separated selectors"""
        element = self.wait_for_element(locator, timeout)
        # Scroll into view if needed
        element.scroll_into_view_if_needed()
        element.click()
    
    def fill_input(self, locator: str, value: str, timeout: int = 30000) -> None:
        """Fill input field after waiting for visibility"""
        element = self.wait_for_element(locator, timeout)
        element.clear()
        element.fill(value)
    
    def get_text(self, locator: str, timeout: int = 30000) -> str:
        """Get text content of element"""
        element = self.wait_for_element(locator, timeout)
        return element.text_content() or ""
    
    def is_visible(self, locator: str, timeout: int = 5000) -> bool:
        """Check if element is visible - supports comma-separated selectors"""
        # Handle comma-separated selectors (fallback options)
        if ',' in locator:
            selectors = [s.strip() for s in locator.split(',')]
            for selector in selectors:
                try:
                    element = self.page.locator(selector).first()
                    if element.is_visible(timeout=timeout):
                        return True
                except Exception:
                    continue
            return False
        
        # Single selector
        try:
            element = self.page.locator(locator)
            element.wait_for(state="visible", timeout=timeout)
            return True
        except Exception:
            return False
    
    def wait_for_url(self, pattern: str, timeout: int = 30000) -> None:
        """Wait for URL to match pattern"""
        self.page.wait_for_url(pattern, timeout=timeout)
    
    def get_current_url(self) -> str:
        """Get current page URL"""
        return self.page.url

