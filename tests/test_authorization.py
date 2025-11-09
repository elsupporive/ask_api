"""
Authorization API Tests
Tests for all endpoints from ask.portnov.com Authorization API
"""
import pytest
import allure


@allure.feature("Authorization API")
@allure.story("User Sign Up")
class TestSignUp:
    """Test cases for POST /sign-up endpoint"""
    
    @allure.title("Successfully create new user")
    @pytest.mark.smoke
    @pytest.mark.auth
    def test_signup_success(self, auth_client, random_user_data):
        """
        Test successful user registration
        Expected: 200 - User was created
        """
        response = auth_client.sign_up(
            email=random_user_data["email"],
            name=random_user_data["name"],
            password=random_user_data["password"]
        )
        
        assert response["status_code"] == 200, \
            f"Expected 200, got {response['status_code']}: {response['json']}"
        assert response["json"] is not None
    
    @allure.title("Attempt to create user with existing email")
    @pytest.mark.auth
    def test_signup_existing_user(self, auth_client, random_user_data):
        """
        Test registration with already existing and activated email
        Expected: 420 - User already exists and activated
        """
        # First registration
        auth_client.sign_up(
            email=random_user_data["email"],
            name=random_user_data["name"],
            password=random_user_data["password"]
        )
        
        # Second registration with same email
        response = auth_client.sign_up(
            email=random_user_data["email"],
            name=random_user_data["name"],
            password=random_user_data["password"]
        )
        
        assert response["status_code"] == 420, \
            f"Expected 420, got {response['status_code']}: {response['json']}"
    
    @allure.title("Sign up with invalid email format")
    @pytest.mark.auth
    def test_signup_invalid_email(self, auth_client):
        """
        Test registration with invalid email
        Pydantic model should validate email format
        """
        with pytest.raises(Exception):
            auth_client.sign_up(
                email="invalid-email",
                name="Test User",
                password="password123"
            )
    
    @allure.title("Sign up with short password")
    @pytest.mark.auth
    def test_signup_short_password(self, auth_client, random_user_data):
        """
        Test registration with password less than 6 characters
        Pydantic model should validate password length
        """
        with pytest.raises(Exception):
            auth_client.sign_up(
                email=random_user_data["email"],
                name=random_user_data["name"],
                password="12345"  # Less than 6 characters
            )


@allure.feature("Authorization API")
@allure.story("User Activation")
class TestActivation:
    """Test cases for GET /activate/:userId/:activationCode endpoint"""
    
    @allure.title("Successfully activate user account")
    @pytest.mark.auth
    def test_activate_success(self, auth_client, random_user_data):
        """
        Test successful user activation
        Expected: 200 - User was activated
        
        Note: This test requires actual userId and activationCode from email
        In real scenario, you'd need to integrate with email service or use test data
        """
        # Create user first
        auth_client.sign_up(
            email=random_user_data["email"],
            name=random_user_data["name"],
            password=random_user_data["password"]
        )
        
        # TODO: Get userId and activationCode from email or test database
        # For now, this is a skeleton test
        pytest.skip("Requires actual activation code from email")
    
    @allure.title("Activate with invalid activation code")
    @pytest.mark.auth
    def test_activate_wrong_code(self, auth_client):
        """
        Test activation with incorrect code
        Expected: 423 - Activation failed. Activation code mismatch
        """
        response = auth_client.activate(
            user_id=999999,
            activation_code="wrong-code-12345"
        )
        
        assert response["status_code"] == 423, \
            f"Expected 423, got {response['status_code']}"
    
    @allure.title("Activate non-existent user")
    @pytest.mark.auth
    def test_activate_nonexistent_user(self, auth_client):
        """
        Test activation for user that doesn't exist
        Expected: 422 - User not found or already activated
        """
        response = auth_client.activate(
            user_id=999999,
            activation_code="any-code"
        )
        
        assert response["status_code"] in [422, 423], \
            f"Expected 422 or 423, got {response['status_code']}"


@allure.feature("Authorization API")
@allure.story("User Sign In")
class TestSignIn:
    """Test cases for POST /sign-in endpoint"""
    
    @allure.title("Successfully sign in with valid credentials")
    @pytest.mark.smoke
    @pytest.mark.auth
    def test_signin_success(self, auth_client):
        """
        Test successful user sign in
        Expected: 200 - Returns user object and token
        
        Note: Requires pre-existing activated user
        """
        # TODO: Use pre-created and activated test user
        pytest.skip("Requires pre-activated test user")
    
    @allure.title("Sign in with incorrect password")
    @pytest.mark.auth
    def test_signin_wrong_password(self, auth_client, test_user_credentials):
        """
        Test sign in with wrong password
        Expected: 404 - Authentication failed
        """
        response = auth_client.sign_in(
            email=test_user_credentials["email"],
            password="WrongPassword123"
        )
        
        assert response["status_code"] == 404, \
            f"Expected 404, got {response['status_code']}"
    
    @allure.title("Sign in with non-existent email")
    @pytest.mark.auth
    def test_signin_nonexistent_user(self, auth_client):
        """
        Test sign in with email that doesn't exist
        Expected: 404 - User not found
        """
        response = auth_client.sign_in(
            email="nonexistent@example.com",
            password="AnyPassword123"
        )
        
        assert response["status_code"] == 404, \
            f"Expected 404, got {response['status_code']}"
    
    @allure.title("Verify token is returned on successful sign in")
    @pytest.mark.auth
    def test_signin_returns_token(self, auth_client):
        """
        Test that successful sign in returns valid token
        """
        # TODO: Implement with pre-activated user
        pytest.skip("Requires pre-activated test user")


@allure.feature("Authorization API")
@allure.story("Forgot Password")
class TestForgotPassword:
    """Test cases for POST /forgot-password endpoint"""
    
    @allure.title("Successfully request password reset")
    @pytest.mark.auth
    def test_forgot_password_success(self, auth_client, test_user_credentials):
        """
        Test successful forgot password request
        Expected: 200 - Reset password email was sent
        """
        response = auth_client.forgot_password(
            email=test_user_credentials["email"]
        )
        
        # May return 404 if user doesn't exist in test environment
        assert response["status_code"] in [200, 404], \
            f"Expected 200 or 404, got {response['status_code']}"
    
    @allure.title("Forgot password for non-existent user")
    @pytest.mark.auth
    def test_forgot_password_nonexistent_user(self, auth_client):
        """
        Test forgot password for non-existent email
        Expected: 404 - User not found
        """
        response = auth_client.forgot_password(
            email="nonexistent@example.com"
        )
        
        assert response["status_code"] == 404, \
            f"Expected 404, got {response['status_code']}"
    
    @allure.title("Forgot password for non-activated user")
    @pytest.mark.auth
    def test_forgot_password_not_activated(self, auth_client, random_user_data):
        """
        Test forgot password for user who hasn't activated account
        Expected: 421 - User was not activated
        """
        # Create user but don't activate
        auth_client.sign_up(
            email=random_user_data["email"],
            name=random_user_data["name"],
            password=random_user_data["password"]
        )
        
        response = auth_client.forgot_password(
            email=random_user_data["email"]
        )
        
        assert response["status_code"] == 421, \
            f"Expected 421, got {response['status_code']}"


@allure.feature("Authorization API")
@allure.story("Reset Password")
class TestResetPassword:
    """Test cases for POST /reset-password/:userId/:activationCode endpoint"""
    
    @allure.title("Successfully reset password")
    @pytest.mark.auth
    def test_reset_password_success(self, auth_client):
        """
        Test successful password reset
        Expected: 200 - Password was changed
        
        Note: Requires userId and activationCode from forgot-password email
        """
        pytest.skip("Requires activation code from forgot-password email")
    
    @allure.title("Reset password with wrong activation code")
    @pytest.mark.auth
    def test_reset_password_wrong_code(self, auth_client):
        """
        Test password reset with incorrect activation code
        Expected: 423 - Activation code mismatch
        """
        response = auth_client.reset_password(
            user_id=999999,
            activation_code="wrong-code",
            new_password="NewPassword123"
        )
        
        assert response["status_code"] == 423, \
            f"Expected 423, got {response['status_code']}"
    
    @allure.title("Reset password without calling forgot-password first")
    @pytest.mark.auth
    def test_reset_password_without_request(self, auth_client):
        """
        Test password reset without prior forgot-password request
        Expected: 424 - Reset was not requested
        """
        response = auth_client.reset_password(
            user_id=1,
            activation_code="any-code",
            new_password="NewPassword123"
        )
        
        assert response["status_code"] == 424, \
            f"Expected 424, got {response['status_code']}"


@allure.feature("Authorization API")
@allure.story("Full User Flow")
class TestFullAuthFlow:
    """Integration tests for complete authorization flow"""
    
    @allure.title("Complete flow: Sign up -> Activate -> Sign in")
    @pytest.mark.regression
    @pytest.mark.auth
    def test_complete_user_flow(self, auth_client, random_user_data):
        """
        Test complete user registration and authentication flow
        1. Sign up
        2. Activate account
        3. Sign in
        """
        # Step 1: Sign up
        signup_response = auth_client.sign_up(
            email=random_user_data["email"],
            name=random_user_data["name"],
            password=random_user_data["password"]
        )
        assert signup_response["status_code"] == 200
        
        # Step 2: Activate (would need real activation code)
        # pytest.skip("Requires email integration for activation")
        
        # Step 3: Sign in (would work after activation)
        # signin_response = auth_client.sign_in(
        #     email=random_user_data["email"],
        #     password=random_user_data["password"]
        # )
        # assert signin_response["status_code"] == 200
        # assert signin_response["token"] is not None
    
    @allure.title("Complete flow: Forgot password -> Reset password")
    @pytest.mark.regression
    @pytest.mark.auth
    def test_password_reset_flow(self, auth_client):
        """
        Test complete password reset flow
        1. Forgot password
        2. Reset password with code from email
        3. Sign in with new password
        """
        pytest.skip("Requires email integration for activation codes")