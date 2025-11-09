"""
Helper utilities - REUSABLE functions
"""
import time
import logging
from typing import Callable, Any

logger = logging.getLogger(__name__)


def retry_on_failure(func: Callable, max_retries: int = 3, delay: int = 1) -> Any:
    """
    Retry function execution on failure (REUSABLE)
    
    Args:
        func: Function to execute
        max_retries: Maximum number of retry attempts
        delay: Delay between retries in seconds
        
    Returns:
        Function result
        
    Raises:
        Last exception if all retries fail
    """
    last_exception = None
    
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            last_exception = e
            logger.warning(f"Attempt {attempt + 1} failed: {str(e)}")
            if attempt < max_retries - 1:
                time.sleep(delay)
    
    raise last_exception


def wait_for_condition(condition: Callable[[], bool], timeout: int = 30, 
                       poll_interval: int = 1) -> bool:
    """
    Wait for condition to become True (REUSABLE)
    
    Args:
        condition: Function that returns boolean
        timeout: Maximum wait time in seconds
        poll_interval: Time between condition checks
        
    Returns:
        True if condition met, False if timeout
    """
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        if condition():
            return True
        time.sleep(poll_interval)
    
    return False


def extract_user_id_from_response(response_json: dict) -> int:
    """
    Extract user ID from API response (REUSABLE)
    
    Args:
        response_json: Response JSON containing user data
        
    Returns:
        User ID
    """
    if "user" in response_json:
        return response_json["user"].get("id")
    return response_json.get("id")


def extract_token_from_response(response_json: dict) -> str:
    """
    Extract auth token from API response (REUSABLE)
    
    Args:
        response_json: Response JSON containing token
        
    Returns:
        Auth token
    """
    return response_json.get("token")