from playwright.sync_api import Page
from pages.base_page import BasePage
from locators.trello_locators import TrelloLocators


class HomePage(BasePage):
    """Home page object"""
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def click_create_button(self) -> None:
        """Click create button"""
        self.click_element(TrelloLocators.CREATE_BUTTON)
    
    def click_create_board_button(self) -> None:
        """Click create board button with fallback logic"""
        # Try the specific create board button first
        if self.is_visible(TrelloLocators.CREATE_BOARD_BUTTON, timeout=2000):
            self.click_element(TrelloLocators.CREATE_BOARD_BUTTON)
        else:
            # Fallback: click create button and select board option
            self.click_create_button()
            self.page.wait_for_timeout(500)
            board_option = self.page.locator("text=Create").first
            board_option.wait_for(state="visible")
            board_option.click()
    
    def click_trello_logo(self) -> None:
        """Click Trello logo to go to home"""
        self.click_element(TrelloLocators.TRELLO_LOGO)
        self.page.wait_for_load_state("networkidle")
    
    def is_board_visible_in_recent(self, board_title: str) -> bool:
        """Check if board is visible in recently viewed section"""
        try:
            self.page.wait_for_timeout(1000)
            board_card = self.page.locator(TrelloLocators.board_card(board_title)).first()
            board_card.wait_for(state="visible", timeout=10000)
            return True
        except Exception:
            return False
    
    def get_board_title_from_card(self, board_title: str) -> str:
        """Get board title from card aria-label"""
        board_card = self.page.locator(TrelloLocators.board_card(board_title)).first()
        board_card.wait_for(state="visible")
        return board_card.get_attribute("aria-label") or ""
    
    def click_board_card(self, board_title: str) -> None:
        """Click on board card"""
        board_card = self.page.locator(TrelloLocators.board_card(board_title)).first()
        board_card.wait_for(state="visible")
        board_card.click()
        self.page.wait_for_load_state("networkidle")

