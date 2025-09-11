"""
Simple API key authentication for OSS edition
"""

import os
import yaml
from typing import Optional, Dict, Any


def lookup_api_key(api_key: str) -> Optional[Dict[str, Any]]:
    """
    Look up API key in configuration
    
    Args:
        api_key: The API key to validate
        
    Returns:
        Dict with key info if valid, None otherwise
    """
    if not api_key:
        return None
    
    # For OSS, use simple config-based validation
    try:
        with open("config/sys_config.yaml", "r") as f:
            config = yaml.safe_load(f)
        
        # Check if it matches the configured key
        valid_key = config.get("user_api_key", "sk-test-key")
        
        if api_key == valid_key:
            return {
                "key": api_key,
                "organization": "OSS",
                "is_active": True,
                "rate_limit": 100
            }
    except Exception:
        pass
    
    # Default test key for development
    if api_key == "sk-test-key":
        return {
            "key": api_key,
            "organization": "OSS",
            "is_active": True,
            "rate_limit": 100
        }
    
    return None