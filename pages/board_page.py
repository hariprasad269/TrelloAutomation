import re
from playwright.sync_api import Page
from pages.base_page import BasePage
from locators.trello_locators import TrelloLocators


class BoardPage(BasePage):
    """Board page object"""
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def get_board_title(self) -> str:
        """Get board title with fallback locators"""
        if self.is_visible(TrelloLocators.BOARD_HEADER):
            return self.get_text(TrelloLocators.BOARD_HEADER)
        elif self.is_visible(TrelloLocators.BOARD_HEADER_ALT):
            return self.get_text(TrelloLocators.BOARD_HEADER_ALT)
        else:
            # Fallback: find h1 or board name element
            title_element = self.page.locator('h1').first()
            title_element.wait_for(state="visible")
            return title_element.text_content() or ""
    
    def verify_board_url(self) -> bool:
        """Verify board URL contains /b/ pattern"""
        current_url = self.get_current_url()
        return bool(re.search(TrelloLocators.BOARD_URL_PATTERN, current_url))
    
    def verify_board_title(self, expected_title: str) -> bool:
        """Verify board title matches expected"""
        actual_title = self.get_board_title()
        return actual_title.strip() == expected_title.strip()

