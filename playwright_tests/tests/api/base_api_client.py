"""
Base API client for handling HTTP requests.
Provides common functionality for API interactions.
"""

from typing import Optional, Dict, Any
from playwright.async_api import APIRequestContext
import json


class BaseAPIClient:
    """Base class for API clients."""
    
    def __init__(self, request_context: APIRequestContext, base_url: str = ""):
        """
        Initialize the API client.
        
        Args:
            request_context: Playwright APIRequestContext
            base_url: Base URL for API endpoints
        """
        self.request_context = request_context
        self.base_url = base_url
    
    def _build_url(self, endpoint: str) -> str:
        """Build full URL from endpoint."""
        if endpoint.startswith('http'):
            return endpoint
        return f"{self.base_url}{endpoint}".rstrip('/')
    
    async def get(
        self,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Make a GET request.
        
        Args:
            endpoint: API endpoint
            headers: Optional request headers
            params: Optional query parameters
            
        Returns:
            Response as dictionary
        """
        url = self._build_url(endpoint)
        response = await self.request_context.get(url, headers=headers, params=params)
        return await response.json()
    
    async def post(
        self,
        endpoint: str,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        json_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Make a POST request.
        
        Args:
            endpoint: API endpoint
            data: Form data
            headers: Optional request headers
            json_data: JSON payload
            
        Returns:
            Response as dictionary
        """
        url = self._build_url(endpoint)
        kwargs = {"headers": headers}
        if json_data:
            kwargs["data"] = json.dumps(json_data)
            if not headers:
                kwargs["headers"] = {"Content-Type": "application/json"}
        elif data:
            kwargs["data"] = data
        
        response = await self.request_context.post(url, **kwargs)
        return await response.json()
    
    async def put(
        self,
        endpoint: str,
        json_data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """
        Make a PUT request.
        
        Args:
            endpoint: API endpoint
            json_data: JSON payload
            headers: Optional request headers
            
        Returns:
            Response as dictionary
        """
        url = self._build_url(endpoint)
        kwargs = {"headers": headers or {}}
        if json_data:
            kwargs["data"] = json.dumps(json_data)
            kwargs["headers"]["Content-Type"] = "application/json"
        
        response = await self.request_context.put(url, **kwargs)
        return await response.json()
    
    async def delete(
        self,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """
        Make a DELETE request.
        
        Args:
            endpoint: API endpoint
            headers: Optional request headers
            
        Returns:
            Response as dictionary
        """
        url = self._build_url(endpoint)
        response = await self.request_context.delete(url, headers=headers)
        text = await response.text()
        if text:
            return json.loads(text)
        return {}
    
    async def get_status(self, endpoint: str) -> int:
        """
        Get HTTP status code for an endpoint.
        
        Args:
            endpoint: API endpoint
            
        Returns:
            HTTP status code
        """
        url = self._build_url(endpoint)
        response = await self.request_context.get(url)
        return response.status
