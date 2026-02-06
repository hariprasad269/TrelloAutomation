# Trello Test Automation

Playwright-based test automation framework for Trello board creation functionality.

## Project Structure

```
Task_code/
├── conftest.py              # Pytest configuration and fixtures
├── pytest.ini              # Pytest settings
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── data/
│   └── test_data.json      # Test data configuration
├── locators/
│   └── trello_locators.py  # Web element locators
├── pages/                  # Page Object Model classes
│   ├── base_page.py
│   ├── login_page.py
│   ├── home_page.py
│   ├── create_board_modal.py
│   └── board_page.py
└── tests/
    └── test_create_board.py # Test cases
```

## Prerequisites

- Python 3.7+
- pip (Python package manager)

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Task_code
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers**
   ```bash
   playwright install
   ```

5. **Configure environment variables**
   - Copy `.env.example` to `.env`
   - Update `.env` with your Trello credentials:
     ```
     TRELLO_EMAIL=your_email@example.com
     TRELLO_PASSWORD=your_password
     ```

## Running Tests

**Run all tests:**
```bash
pytest
```

**Run with verbose output:**
```bash
pytest -v
```

**Run specific test file:**
```bash
pytest tests/test_create_board.py
```

**Run specific test:**
```bash
pytest tests/test_create_board.py::TestCreateBoard::test_flow_3_create_new_board_and_validate
```

**Run with HTML report:**
```bash
pytest --html=report.html --self-contained-html
```

## Test Cases

### Flow 3: Create New Board and Validate
- Navigates to Trello
- Logs in with credentials
- Creates a new board
- Validates board title and URL
- Verifies board appears in recently viewed section
- Confirms board can be opened from home page

## Configuration

### Test Data
Edit `data/test_data.json` to modify test data:
- Board titles
- URLs
- Other test parameters

### Pytest Configuration
Edit `pytest.ini` to customize:
- Test paths
- Markers
- Output options

## Framework Details

- **Test Framework**: pytest
- **Browser Automation**: Playwright
- **Design Pattern**: Page Object Model (POM)
- **Test Data**: JSON with environment variable substitution

## Dependencies

- `pytest>=7.4.3` - Test framework
- `playwright>=1.40.0` - Browser automation
- `pytest-playwright>=0.4.3` - Playwright integration for pytest
- `python-dotenv>=1.0.0` - Environment variable management

## Notes

- Tests require valid Trello credentials in `.env` file
- Ensure stable internet connection for test execution
- Tests interact with the live Trello website

