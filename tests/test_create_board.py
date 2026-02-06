import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.create_board_modal import CreateBoardModal
from pages.board_page import BoardPage
from locators.trello_locators import TrelloLocators


class TestCreateBoard:
    """Test suite for Trello board creation"""
    
    def test_flow_3_create_new_board_and_validate(self, page: Page, test_data):
        """Flow 3: Create a new board on Trello and validate creation"""
        login_page = LoginPage(page)
        home_page = HomePage(page)
        create_board_modal = CreateBoardModal(page)
        board_page = BoardPage(page)
        
        # Step 1: Go to https://trello.com
        print("Step 1: Navigating to Trello homepage")
        login_page.navigate_to(test_data['urls']['baseUrl'])
        page.wait_for_load_state('domcontentloaded')
        # Click login button to navigate to Atlassian login page
        print("Step 1: Clicking login button")
        login_page.click_login_button()
        page.wait_for_load_state('domcontentloaded')
        # Step 2: Click "Log in", enter credentials, and sign in
        print("Step 2: Logging in with credentials")
        login_page.login(
            test_data['credentials']['email'],
            test_data['credentials']['password']
        )
        page.wait_for_load_state('load')
        
        # Step 3: Click the "+ Create" button or "Create new board"
        print("Step 3: Clicking create board button")
        home_page.click_create_board_button()
        page.wait_for_timeout(3000)  # Wait for modal to appear
        
        # Step 4: In the modal, enter Board Title
        print(f"Step 4: Entering board title: {test_data['board']['title']}")
        create_board_modal.enter_board_title(test_data['board']['title'])
        
        # Step 5: Click "Create"
        print("Step 5: Clicking create button")
        create_board_modal.click_create_button()
        create_board_modal.wait_for_modal_to_close()
        print ("Clicked create button successfully")
        # Step 6: Wait for the new board to load
        print("Step 6: Waiting for board to load")
        page.wait_for_load_state('domcontentloaded')
        page.wait_for_timeout(2000)  # Additional wait for board to fully load
        
        # Step 7: Validate board title, board URL contains /b/, and you are inside the board
        print("Step 7: Validating board title and URL")
        board_title = board_page.get_board_title()
        print(f"Step 7: Board title retrieved: {board_title}")
        assert board_title.strip() == test_data['board']['title'].strip(), \
            f"Expected board title '{test_data['board']['title']}', got '{board_title}'"
        
        has_board_url = board_page.verify_board_url()
        print(f"Step 7: Board URL verification: {has_board_url}")
        assert has_board_url, "Board URL should contain /b/ pattern"
        
        current_url = board_page.get_current_url()
        print(f"Step 7: Current URL: {current_url}")
        assert '/b/' in current_url, f"URL should contain /b/, got {current_url}"
        
        # Step 8: Click Trello logo or go to home
        print("Step 8: Clicking Trello logo to go home")
        home_page.click_trello_logo()
        page.wait_for_load_state('domcontentloaded')
        
        # Step 9: Under "Recently viewed" or workspace, confirm board appears, title is correct, and clicking it works
        print("Step 9: Checking if board is visible in recently viewed")
        is_board_visible = home_page.is_board_visible_in_recent(test_data['board']['title'])
        print(f"Step 9: Board visible in recent: {is_board_visible}")
        assert is_board_visible, "Board should be visible in recently viewed section"
        
        print("Step 9: Getting board title from card")
        board_card_title = home_page.get_board_title_from_card(test_data['board']['title'])
        print(f"Step 9: Board card title: {board_card_title}")
        assert test_data['board']['title'] in board_card_title, \
            f"Board card title should contain '{test_data['board']['title']}', got '{board_card_title}'"
        
        # Validate clicking the board works
        print("Step 9: Clicking board card to open board")
        home_page.click_board_card(test_data['board']['title'])
        page.wait_for_load_state('domcontentloaded')
        
        print("Step 9: Validating board title after clicking card")
        board_title_after_click = board_page.get_board_title()
        print(f"Step 9: Board title after click: {board_title_after_click}")
        assert board_title_after_click.strip() == test_data['board']['title'].strip(), \
            f"After clicking board, expected title '{test_data['board']['title']}', got '{board_title_after_click}'"
    
    # def test_validation_create_board_without_title_should_show_error(self, page: Page, test_data):
    #     """Validation: Try creating without a title → validate error"""
    #     login_page = LoginPage(page)
    #     home_page = HomePage(page)
    #     create_board_modal = CreateBoardModal(page)
        
    #     # Navigate and login
    #     login_page.navigate_to(test_data['urls']['baseUrl'])
    #     page.wait_for_load_state('networkidle')
    #     login_page.login(
    #         test_data['credentials']['email'],
    #         test_data['credentials']['password']
    #     )
    #     page.wait_for_load_state('networkidle')
        
    #     # Open create board modal
    #     home_page.click_create_board_button()
    #     page.wait_for_timeout(1000)
        
    #     # Try to create without title (leave empty or just click create)
    #     create_board_modal.click_create_button()
        
    #     # Wait a bit to see if error appears or modal closes
    #     page.wait_for_timeout(2000)
        
    #     # Check if error is visible or if modal is still open (which indicates validation)
    #     is_error_visible = create_board_modal.is_error_visible()
    #     try:
    #         is_modal_still_open = page.locator('input[type="text"]').is_visible(timeout=2000)
    #     except Exception:
    #         is_modal_still_open = False
        
    #     # Either error should be visible OR modal should still be open (preventing submission)
    #     assert is_error_visible or is_modal_still_open, \
    #         "Error should be visible or modal should prevent submission when title is empty"
    
    # def test_validation_create_duplicate_board_titles(self, page: Page, test_data):
    #     """Validation: Try creating duplicate board titles → see if allowed"""
    #     login_page = LoginPage(page)
    #     home_page = HomePage(page)
    #     create_board_modal = CreateBoardModal(page)
    #     board_page = BoardPage(page)
        
    #     # Navigate and login
    #     login_page.navigate_to(test_data['urls']['baseUrl'])
    #     page.wait_for_load_state('networkidle')
    #     login_page.login(
    #         test_data['credentials']['email'],
    #         test_data['credentials']['password']
    #     )
    #     page.wait_for_load_state('networkidle')
        
    #     # Create first board
    #     home_page.click_create_board_button()
    #     page.wait_for_timeout(1000)
    #     create_board_modal.enter_board_title(test_data['board']['duplicateTitle'])
    #     create_board_modal.click_create_button()
    #     create_board_modal.wait_for_modal_to_close()
    #     page.wait_for_load_state('networkidle')
    #     page.wait_for_timeout(2000)
        
    #     # Verify first board was created
    #     first_board_title = board_page.get_board_title()
    #     assert first_board_title.strip() == test_data['board']['duplicateTitle'].strip(), \
    #         f"First board title should be '{test_data['board']['duplicateTitle']}', got '{first_board_title}'"
        
    #     # Go back to home
    #     home_page.click_trello_logo()
    #     page.wait_for_load_state('networkidle')
        
    #     # Try to create duplicate board
    #     home_page.click_create_board_button()
    #     page.wait_for_timeout(1000)
    #     create_board_modal.enter_board_title(test_data['board']['duplicateTitle'])
    #     create_board_modal.click_create_button()
    #     create_board_modal.wait_for_modal_to_close()
    #     page.wait_for_load_state('networkidle')
    #     page.wait_for_timeout(2000)
        
    #     # Trello typically allows duplicate board names, so we just verify it was created
    #     # If it doesn't allow, the modal would still be open or show error
    #     second_board_title = board_page.get_board_title()
    #     # Both should have the same title (Trello allows duplicates)
    #     assert second_board_title.strip() == test_data['board']['duplicateTitle'].strip(), \
    #         f"Second board title should be '{test_data['board']['duplicateTitle']}', got '{second_board_title}'"
    
    # def test_validation_confirm_recent_boards_appear_at_top(self, page: Page, test_data):
    #     """Validation: Confirm recent boards appear at the top"""
    #     login_page = LoginPage(page)
    #     home_page = HomePage(page)
    #     create_board_modal = CreateBoardModal(page)
        
    #     # Navigate and login
    #     login_page.navigate_to(test_data['urls']['baseUrl'])
    #     page.wait_for_load_state('networkidle')
    #     login_page.login(
    #         test_data['credentials']['email'],
    #         test_data['credentials']['password']
    #     )
    #     page.wait_for_load_state('networkidle')
        
    #     # Create a board with unique title
    #     home_page.click_create_board_button()
    #     page.wait_for_timeout(1000)
    #     import time
    #     unique_board_title = f"{test_data['board']['title']} - {int(time.time())}"
    #     create_board_modal.enter_board_title(unique_board_title)
    #     create_board_modal.click_create_button()
    #     create_board_modal.wait_for_modal_to_close()
    #     page.wait_for_load_state('networkidle')
    #     page.wait_for_timeout(2000)
        
    #     # Go back to home
    #     home_page.click_trello_logo()
    #     page.wait_for_load_state('networkidle')
    #     page.wait_for_timeout(2000)
        
    #     # Verify board appears in recently viewed
    #     is_board_visible = home_page.is_board_visible_in_recent(unique_board_title)
    #     assert is_board_visible, f"Board '{unique_board_title}' should be visible in recently viewed section"
        
    #     # Verify it's accessible
    #     board_card_title = home_page.get_board_title_from_card(unique_board_title)
    #     assert unique_board_title in board_card_title, \
    #         f"Board card title should contain '{unique_board_title}', got '{board_card_title}'"

