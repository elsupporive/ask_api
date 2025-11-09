"""
Authorization API Client - inherits from BaseAPIClient
All methods specific to Authorization API from ask.portnov.com
"""
import logging
from typing import Dict
from clients.base_client import BaseAPIClient
from models.auth_models import SignUpRequest, SignInRequest, ForgotPasswordRequest, ResetPasswordRequest

logger = logging.getLogger(__name__)


class AuthClient(BaseAPIClient):
    """Client for Authorization API operations"""
    
    def __init__(self):
        super().__init__()
    
    def sign_up(self, email: str, name: str, password: str) -> Dict:
        """
        POST /sign-up
        Creates new user with STUDENT permission and sends verification email
        
        Args:
            email: User email
            name: User name
            password: User password
            
        Returns:
            Dict with response data:
            - status_code: HTTP status code
            - response: Response object
            - json: Parsed JSON (if available)
            
        Expected responses:
            200: User was created
            420: User already exists and activated
        """
        signup_data = SignUpRequest(email=email, name=name, password=password)
        
        response = self.post("/sign-up", json=signup_data.model_dump())
        
        return {
            "status_code": response.status_code,
            "response": response,
            "json": response.json() if response.ok else response.text
        }
    
    def activate(self, user_id: int, activation_code: str) -> Dict:
        """
        GET /activate/:userId/:activationCode
        Activates account after creation
        Server sends email with link containing userId and activationCode
        
        Args:
            user_id: User ID from email
            activation_code: Activation code from email
            
        Returns:
            Dict with response data
            
        Expected responses:
            200: User was activated
            422: Activation failed. User not found or has already been activated
            423: Activation failed. Activation code mismatch
        """
        response = self.get(f"/activate/{user_id}/{activation_code}")
        
        return {
            "status_code": response.status_code,
            "response": response,
            "json": response.json() if response.ok else response.text
        }
    
    def sign_in(self, email: str, password: str) -> Dict:
        """
        POST /sign-in
        Signs in user into application
        
        Args:
            email: User email
            password: User password
            
        Returns:
            Dict with response data including token
            
        Expected responses:
            200: User was created (returns user object and token)
            404: Authentication failed. User not found or password does not match
        """
        signin_data = SignInRequest(email=email, password=password)
        
        response = self.post("/sign-in", json=signin_data.model_dump())
        
        result = {
            "status_code": response.status_code,
            "response": response,
            "json": None,
            "token": None
        }
        
        if response.ok:
            json_data = response.json()
            result["json"] = json_data
            result["token"] = json_data.get("token")
            
            # Automatically set token for future requests (REUSABLE feature)
            if result["token"]:
                self.set_auth_token(result["token"])
        else:
            result["json"] = response.text
            
        return result
    
    def forgot_password(self, email: str) -> Dict:
        """
        POST /forgot-password
        Submits request for password change
        Server sends userId and activationCode to appropriate email
        
        Args:
            email: User email
            
        Returns:
            Dict with response data
            
        Expected responses:
            200: Reset password email was sent
            404: Authentication failed. User not found or password does not match
            421: Authentication failed. User was not activated
        """
        forgot_data = ForgotPasswordRequest(email=email)
        
        response = self.post("/forgot-password", json=forgot_data.model_dump())
        
        return {
            "status_code": response.status_code,
            "response": response,
            "json": response.json() if response.ok else response.text
        }
    
    def reset_password(self, user_id: int, activation_code: str, new_password: str) -> Dict:
        """
        POST /reset-password/:userId/:activationCode
        Resets password after /forgot-password success
        
        Args:
            user_id: User ID from email
            activation_code: Activation code from email
            new_password: New password
            
        Returns:
            Dict with response data
            
        Expected responses:
            200: Password was changed
            404: Authentication failed. User not found or password does not match
            421: Authentication failed. User was not activated
            423: Activation failed. Activation code mismatch
            424: Error. Reset was not requested (/forgot-password was not called)
        """
        reset_data = ResetPasswordRequest(password=new_password)
        
        response = self.post(
            f"/reset-password/{user_id}/{activation_code}",
            json=reset_data.model_dump()
        )
        
        return {
            "status_code": response.status_code,
            "response": response,
            "json": response.json() if response.ok else response.text
        }