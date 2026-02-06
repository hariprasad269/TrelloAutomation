from playwright.sync_api import Page
from pages.base_page import BasePage
from locators.trello_locators import TrelloLocators


class CreateBoardModal(BasePage):
    """Create board modal page object"""
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def enter_board_title(self, title: str) -> None:
        """Enter board title with fallback locators"""
        # Try primary locator first
        if self.is_visible(TrelloLocators.BOARD_TITLE_INPUT, timeout=2000):
            self.fill_input(TrelloLocators.BOARD_TITLE_INPUT, title)
        elif self.is_visible(TrelloLocators.BOARD_TITLE_INPUT_ALT, timeout=2000):
            self.fill_input(TrelloLocators.BOARD_TITLE_INPUT_ALT, title)
        else:
            # Fallback: find any text input in modal
            try:
                input_field = self.page.locator('input[type="text"]').first()
                input_field.wait_for(state="visible", timeout=5000)
                input_field.fill(title)
            except Exception:
                # Last resort: try to fill the first input we can find
                self.fill_input('input[type="text"]', title)
    
    def click_create_button(self) -> None:
        """Click create button with fallback locators - handles strict mode violations"""
        # Try primary locator first
        if self.is_visible(TrelloLocators.CREATE_BOARD_SUBMIT_BUTTON, timeout=2000):
            self.click_element(TrelloLocators.CREATE_BOARD_SUBMIT_BUTTON)
        elif self.is_visible(TrelloLocators.CREATE_BOARD_SUBMIT_BUTTON_ALT, timeout=2000):
            self.click_element(TrelloLocators.CREATE_BOARD_SUBMIT_BUTTON_ALT)
        else:
            # Fallback: find submit button in modal using .first to avoid strict mode violation
            try:
                submit_button = self.page.locator('button[type="submit"]').first
                submit_button.wait_for(state="visible", timeout=5000)
                submit_button.click()
            except Exception:
                # Last resort: use .first to handle multiple "Create" buttons and avoid strict mode violation
                create_button = self.page.locator(TrelloLocators.CREATE_BOARD_BUTTON_TO_CREATE_BOARD)
                create_button.wait_for(state="visible", timeout=5000)
                create_button.click()
    
    def is_error_visible(self) -> bool:
        """Check if error message is visible"""
        error1 = self.is_visible(TrelloLocators.BOARD_TITLE_ERROR)
        error2 = self.is_visible(TrelloLocators.BOARD_TITLE_ERROR_ALT)
        return error1 or error2
    
    def get_error_text(self) -> str:
        """Get error message text"""
        if self.is_visible(TrelloLocators.BOARD_TITLE_ERROR):
            return self.get_text(TrelloLocators.BOARD_TITLE_ERROR)
        elif self.is_visible(TrelloLocators.BOARD_TITLE_ERROR_ALT):
            return self.get_text(TrelloLocators.BOARD_TITLE_ERROR_ALT)
        return ""
    
    def wait_for_modal_to_close(self) -> None:
        """Wait for modal to close"""
        self.page.wait_for_timeout(1000)
        self.page.wait_for_load_state("networkidle")

