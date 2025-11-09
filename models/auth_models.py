"""
Pydantic models for Authorization API - REUSABLE
Used for request/response validation
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class SignUpRequest(BaseModel):
    """Model for sign-up request"""
    email: EmailStr
    name: str = Field(..., min_length=2)
    password: str = Field(..., min_length=6)
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "jon.snow@gameofthrones.com",
                "name": "Jon Snow",
                "password": "GameOfThrones"
            }
        }


class SignInRequest(BaseModel):
    """Model for sign-in request"""
    email: EmailStr
    password: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "jon.snow@gameofthrones.com",
                "password": "GameOfThrones"
            }
        }


class ForgotPasswordRequest(BaseModel):
    """Model for forgot-password request"""
    email: EmailStr
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "jon.snow@gameofthrones.com"
            }
        }


class ResetPasswordRequest(BaseModel):
    """Model for reset-password request"""
    password: str = Field(..., min_length=6)
    
    class Config:
        json_schema_extra = {
            "example": {
                "password": "myNewPassword"
            }
        }


class SignInResponse(BaseModel):
    """Model for successful sign-in response"""
    user: dict
    token: str


class UserData(BaseModel):
    """Model for user data in response"""
    id: int
    name: str
    role: str
    email: str


class ErrorResponse(BaseModel):
    """Model for error response"""
    message: str
    status_code: Optional[int] = None