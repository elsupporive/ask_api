"""
Configuration for API tests - REUSABLE
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Centralized settings for all API tests"""
    
    # Base URL
    BASE_URL = os.getenv("BASE_URL", "http://ask.portnov.com")
    
    # Timeouts
    DEFAULT_TIMEOUT = 10
    LONG_TIMEOUT = 30
    
    # Headers
    DEFAULT_HEADERS = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    
    # Test Users (for reuse across tests)
    TEST_USER_EMAIL = os.getenv("TEST_USER_EMAIL", "test@example.com")
    TEST_USER_PASSWORD = os.getenv("TEST_USER_PASSWORD", "password123")
    
    # Retry settings
    MAX_RETRIES = 3
    RETRY_DELAY = 1


settings = Settings()