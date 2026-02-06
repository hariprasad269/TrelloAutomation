from playwright.sync_api import Page
from pages.base_page import BasePage
from locators.trello_locators import TrelloLocators


class LoginPage(BasePage):
    """Login page object"""
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def click_login_button(self) -> None:
        """Click login button"""
        self.click_element(TrelloLocators.LOGIN_BUTTON)
    
    def enter_email(self, email: str) -> None:
        """Enter email address"""
        self.fill_input(TrelloLocators.EMAIL_INPUT, email)
    
    def enter_password(self, password: str) -> None:
        """Enter password"""
        self.fill_input(TrelloLocators.PASSWORD_INPUT, password)
    
    def click_submit_login(self) -> None:
        """Click submit login button"""
        self.click_element(TrelloLocators.SUBMIT_LOGIN_BUTTON)
    
    def login(self, email: str, password: str) -> None:
        """Complete login flow - Trello redirects to Atlassian login"""
        # Step 1: Click login button on Trello homepage
        try:
            self.click_login_button()
            # Wait for redirect to Atlassian login page
            self.page.wait_for_load_state("domcontentloaded")
            self.page.wait_for_timeout(2000)
        except Exception as e:
            # If login button not found, might already be on login page
            print(f"Login button click issue: {e}")
        
        # Step 2: Enter email on Atlassian login page
        self.enter_email(email)
        
        # Step 3: Click Continue button after email (Atlassian uses Continue button)
        try:
            # Find the Continue span and click its parent button
            continue_span = self.page.locator('span:has-text("Continue")').first()
            if continue_span.is_visible(timeout=3000):
                # Find parent button element
                parent_button = continue_span.locator('xpath=ancestor::button[1]')
                if parent_button.count() > 0:
                    parent_button.click()
                else:
                    # If no parent button, try clicking the span directly
                    continue_span.click()
            else:
                # Fallback: try button with Continue text
                continue_btn = self.page.locator('button:has-text("Continue")').first()
                if continue_btn.is_visible(timeout=2000):
                    continue_btn.click()
                else:
                    self.click_submit_login()
        except Exception as e:
            # Fallback to submit button if Continue button not found
            print(f"Continue button click issue: {e}")
            self.click_submit_login()
        
        # Step 4: Wait for password field to appear after email submission
        self.page.wait_for_timeout(2000)  # Give time for page transition
        self.wait_for_element(TrelloLocators.PASSWORD_INPUT, timeout=15000)
        
        # Step 5: Enter password
        self.enter_password(password)
        
        # Step 6: Click submit/login button
        self.click_submit_login()
        
        # Step 7: Wait for navigation back to Trello home page
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(3000)  # Additional wait for page to fully load
        
        # Wait for Trello to load (check for Trello-specific elements)
        try:
            # Wait for either Trello home page or board page
            self.page.wait_for_url("**/trello.com/**", timeout=10000)
        except Exception:
            pass

