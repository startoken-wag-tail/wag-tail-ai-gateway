#!/usr/bin/env python3
"""Test script for Wag-Tail AI Gateway"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("Testing /health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_root():
    """Test root endpoint"""
    print("Testing / endpoint...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_chat_no_key():
    """Test chat endpoint without API key"""
    print("Testing /chat endpoint without API key...")
    payload = {
        "messages": [
            {"role": "user", "content": "Hello, world!"}
        ],
        "model": "gpt-3.5-turbo"
    }
    response = requests.post(f"{BASE_URL}/chat", json=payload)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")
    print()

def test_chat_with_key():
    """Test chat endpoint with API key"""
    print("Testing /chat endpoint with valid API key...")
    headers = {
        "X-API-Key": "sk-test-key"
    }
    payload = {
        "messages": [
            {"role": "user", "content": "Hello, world!"}
        ],
        "model": "gpt-3.5-turbo"
    }
    try:
        response = requests.post(f"{BASE_URL}/chat", json=payload, headers=headers)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error: {str(e)}")
    print()

if __name__ == "__main__":
    test_health()
    test_root()
    test_chat_no_key()
    test_chat_with_key()
