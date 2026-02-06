"""Trello locators - using data-testid and aria-label where available"""


class TrelloLocators:
    # Login page - Trello homepage login button (redirects to Atlassian)
    LOGIN_BUTTON = 'a[data-uuid*="login"], a[href*="id.atlassian.com/login"], a:has-text("Log in"), a.Buttonsstyles__Button-sc-1jwidxo-0, a[class*="Buttonsstyles__Button"]'
    # Atlassian login page (after clicking Log in)
    EMAIL_INPUT = 'input[data-testid="username"], input[id*="username"], input[name="username"], input[type="email"], input[placeholder*="Enter your email" i]'
    PASSWORD_INPUT = 'input[data-testid="password"], input[id*="password"], input[name="password"], input[type="password"]'
    SUBMIT_LOGIN_BUTTON = 'button[id="login-submit"], button[type="submit"], button:has-text("Log in")'
    CONTINUE_BUTTON = 'button:has-text("Continue"), span:has-text("Continue"), button span:has-text("Continue")'
    
    # Home page
    CREATE_BUTTON = '#header > div.jYmd_yADRUL0GA > div.au4sy_aQekI5pl > button > p, [data-testid="header-create-menu-button"], button:has-text("Create"), [aria-label*="Create" i]'
    CREATE_BOARD_BUTTON = '[data-testid="header-create-board-button"], button:has-text("Create board"), a:has-text("Create board")'
    #CREATE_BOARD_BUTTON_CREATE = 'button:has-text("Create")'
    CREATE_BOARD_BUTTON_TO_CREATE_BOARD = 'button:has-text("Create") >> nth=0'
    TRELLO_LOGO = '[data-testid="home-link"], a[href="/"], [aria-label*="Home" i], .header-logo'
    RECENTLY_VIEWED_SECTION = '[data-testid="recently-viewed-boards"], .boards-page-board-section, [class*="recent"]'
    
    @staticmethod
    def board_card(board_title: str) -> str:
        """Get board card locator by title"""
        return f'[aria-label*="{board_title}"]'
    
    # Create board modal
    BOARD_TITLE_INPUT = f'[data-testid="create-board-title-input"], input[placeholder*="board title" i], input[placeholder*="Add board title" i], .board-title-input, input[type="text"],//*[@id=":r7:"]'
    BOARD_TITLE_INPUT_ALT = 'input[placeholder*="Add board title"], input[placeholder*="board title" i]'
    CREATE_BOARD_SUBMIT_BUTTON = 'button[data-testid="create-board-submit-button"], button.w68Pkbr8aRWmDF, button[type="button"]:has-text("Create")'
    CREATE_BOARD_SUBMIT_BUTTON_ALT = 'button[type="submit"]:has-text("Create"), button:has-text("Create")'
    BOARD_TITLE_ERROR = '[id*="board-title-required-error"], [data-testid="board-title-error"], .error-message, [class*="error" i]'
    BOARD_TITLE_ERROR_ALT = '.error-message, [class*="error" i]'
    
    # Board page
    BOARD_HEADER = '[data-testid="board-name-display"]'
    BOARD_HEADER_ALT = 'h1[data-testid="board-name-display"]'
    BOARD_URL_PATTERN = r'/b/[^/]+'
    
    # Workspace selector (optional)
    WORKSPACE_SELECTOR = '[data-testid="create-board-select-workspace"]'
    
    # Background selector (optional)
    BACKGROUND_SELECTOR = '[data-testid="create-board-background-selector"]'

