"""
Base plugin class for Wag-Tail OSS Edition
All plugins should inherit from this base class
"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
from fastapi import Request
from fastapi.responses import JSONResponse


class PluginBase(ABC):
    """Base class for all Wag-Tail plugins"""
    
    name = "base_plugin"
    version = "1.0.0"
    
    def __init__(self):
        """Initialize plugin"""
        pass
    
    def on_request(self, request: Request, context: Dict[str, Any]) -> Optional[JSONResponse]:
        """
        Process incoming request before it reaches the LLM
        
        Args:
            request: FastAPI Request object
            context: Shared context dictionary
            
        Returns:
            JSONResponse to block/modify request, or None to continue
        """
        return None
    
    def on_response(self, response: Dict[str, Any], context: Dict[str, Any]) -> None:
        """
        Process response after LLM completion
        
        Args:
            response: Response dictionary from LLM
            context: Shared context dictionary
        """
        pass
    
    def validate_config(self, config: Dict[str, Any]) -> bool:
        """
        Validate plugin configuration
        
        Args:
            config: Configuration dictionary
            
        Returns:
            True if configuration is valid
        """
        return True