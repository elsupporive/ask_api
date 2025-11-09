"""
Pytest fixtures - REUSABLE across all tests
"""
import pytest
import logging
from faker import Faker
from clients.auth_client import AuthClient

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

fake = Faker()


@pytest.fixture(scope="session")
def auth_client():
    """
    Session-scoped Auth API client (REUSABLE)
    Created once for entire test session
    """
    client = AuthClient()
    yield client
    client.close()


@pytest.fixture(scope="function")
def auth_client_per_test():
    """
    Function-scoped Auth API client (REUSABLE)
    New instance for each test
    """
    client = AuthClient()
    yield client
    client.close()


@pytest.fixture
def random_user_data():
    """
    Generate random user data for testing (REUSABLE)
    """
    return {
        "email": fake.email(),
        "name": fake.name(),
        "password": fake.password(length=10)
    }


@pytest.fixture
def test_user_credentials():
    """
    Predefined test user credentials (REUSABLE)
    Use this when you need consistent test data
    """
    return {
        "email": "test.user@example.com",
        "name": "Test User",
        "password": "TestPassword123"
    }


@pytest.fixture
def create_and_activate_user(auth_client):
    """
    Helper fixture to create and activate user (REUSABLE)
    Returns function that creates user and returns credentials + token
    """
    created_users = []
    
    def _create_user(email=None, name=None, password=None):
        # Generate random data if not provided
        user_data = {
            "email": email or fake.email(),
            "name": name or fake.name(),
            "password": password or fake.password(length=10)
        }
        
        # Sign up
        signup_response = auth_client.sign_up(
            email=user_data["email"],
            name=user_data["name"],
            password=user_data["password"]
        )
        
        assert signup_response["status_code"] == 200, \
            f"Sign up failed: {signup_response['json']}"
        
        # Store for potential cleanup
        created_users.append(user_data)
        
        # Note: In real scenario, you'd need to get activation code from email
        # For now, returning user data for manual activation in tests
        return user_data
    
    yield _create_user
    
    # Cleanup (if needed)
    # In real scenario, you might want to delete test users


@pytest.fixture
def authenticated_user(auth_client, random_user_data):
    """
    Create, activate and authenticate user (REUSABLE)
    Returns dict with user data and token
    
    Note: This fixture assumes user is already activated
    In real scenario, you need to handle activation
    """
    # For demo purposes - in real tests you'd create + activate + login
    # Here we just return the structure
    return {
        "email": random_user_data["email"],
        "name": random_user_data["name"],
        "password": random_user_data["password"],
        "token": None  # Would be populated after actual sign-in
    }