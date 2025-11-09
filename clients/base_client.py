"""
Base API Client - MAIN REUSABLE COMPONENT
All specific clients (auth, user, etc.) inherit from this
"""
import requests
import logging
from typing import Dict, Optional, Any
from config.settings import settings

logger = logging.getLogger(__name__)


class BaseAPIClient:
    """Base HTTP client with all common methods"""
    
    def __init__(self, base_url: str = None):
        self.base_url = base_url or settings.BASE_URL
        self.session = requests.Session()
        self.session.headers.update(settings.DEFAULT_HEADERS)
        self.timeout = settings.DEFAULT_TIMEOUT
    
    def _log_request(self, method: str, url: str, **kwargs):
        """Log request details"""
        logger.info(f"{method.upper()} {url}")
        if kwargs.get('json'):
            logger.debug(f"Request body: {kwargs['json']}")
    
    def _log_response(self, response: requests.Response):
        """Log response details"""
        logger.info(f"Status: {response.status_code}")
        try:
            logger.debug(f"Response body: {response.json()}")
        except:
            logger.debug(f"Response text: {response.text}")
    
    def get(self, endpoint: str, params: Dict = None, headers: Dict = None, **kwargs) -> requests.Response:
        """GET request"""
        url = f"{self.base_url}{endpoint}"
        self._log_request("GET", url, params=params)
        
        response = self.session.get(
            url,
            params=params,
            headers=headers,
            timeout=self.timeout,
            **kwargs
        )
        self._log_response(response)
        return response
    
    def post(self, endpoint: str, json: Dict = None, data: Any = None, 
             headers: Dict = None, **kwargs) -> requests.Response:
        """POST request"""
        url = f"{self.base_url}{endpoint}"
        self._log_request("POST", url, json=json)
        
        response = self.session.post(
            url,
            json=json,
            data=data,
            headers=headers,
            timeout=self.timeout,
            **kwargs
        )
        self._log_response(response)
        return response
    
    def put(self, endpoint: str, json: Dict = None, headers: Dict = None, **kwargs) -> requests.Response:
        """PUT request"""
        url = f"{self.base_url}{endpoint}"
        self._log_request("PUT", url, json=json)
        
        response = self.session.put(
            url,
            json=json,
            headers=headers,
            timeout=self.timeout,
            **kwargs
        )
        self._log_response(response)
        return response
    
    def patch(self, endpoint: str, json: Dict = None, headers: Dict = None, **kwargs) -> requests.Response:
        """PATCH request"""
        url = f"{self.base_url}{endpoint}"
        self._log_request("PATCH", url, json=json)
        
        response = self.session.patch(
            url,
            json=json,
            headers=headers,
            timeout=self.timeout,
            **kwargs
        )
        self._log_response(response)
        return response
    
    def delete(self, endpoint: str, headers: Dict = None, **kwargs) -> requests.Response:
        """DELETE request"""
        url = f"{self.base_url}{endpoint}"
        self._log_request("DELETE", url)
        
        response = self.session.delete(
            url,
            headers=headers,
            timeout=self.timeout,
            **kwargs
        )
        self._log_response(response)
        return response
    
    def set_auth_token(self, token: str):
        """Set authorization token (reused across all tests)"""
        self.session.headers.update({"Authorization": f"Bearer {token}"})
        logger.info("Auth token set")
    
    def clear_auth_token(self):
        """Clear authorization token"""
        self.session.headers.pop("Authorization", None)
        logger.info("Auth token cleared")
    
    def close(self):
        """Close session"""
        self.session.close()