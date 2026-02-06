import pytest
from playwright.sync_api import Page
import json
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
env_path = Path(__file__).parent / '.env'
if env_path.exists():
    load_dotenv(env_path)
else:
    # Try loading from .env.example as fallback
    env_example_path = Path(__file__).parent / '.env.example'
    if env_example_path.exists():
        load_dotenv(env_example_path)

# Add project root to Python path for imports
project_root = Path(__file__).parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))


@pytest.fixture(scope="session")
def test_data():
    """Load test data from JSON file with environment variable substitution"""
    test_data_path = Path(__file__).parent / "data" / "test_data.json"
    
    with open(test_data_path, 'r') as f:
        raw_data = f.read()
    
    # Replace environment variables
    processed_data = raw_data
    if os.getenv('TRELLO_EMAIL'):
        processed_data = processed_data.replace('${TRELLO_EMAIL}', os.getenv('TRELLO_EMAIL'))
    if os.getenv('TRELLO_PASSWORD'):
        processed_data = processed_data.replace('${TRELLO_PASSWORD}', os.getenv('TRELLO_PASSWORD'))
    
    data = json.loads(processed_data)
    
    # Validate credentials
    if not data['credentials']['email'] or '${' in data['credentials']['email']:
        pytest.fail("TRELLO_EMAIL environment variable is required")
    if not data['credentials']['password'] or '${' in data['credentials']['password']:
        pytest.fail("TRELLO_PASSWORD environment variable is required")
    
    return data

