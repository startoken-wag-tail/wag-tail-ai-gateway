"""Basic authentication utilities for OSS edition"""

def validate_api_key(api_key: str) -> bool:
    """Simple API key validation"""
    # In production, implement proper validation
    return api_key and api_key.startswith("sk-")
