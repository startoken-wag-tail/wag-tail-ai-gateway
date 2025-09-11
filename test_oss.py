#!/usr/bin/env python3
"""
Test script for Wag-Tail AI Gateway OSS Edition
Tests basic functionality with 3 core plugins
"""

import requests
import json
import time
from typing import Dict, Any

# Configuration
API_URL = "http://localhost:8000/chat"
API_KEY = "sk-test-key"

def test_health_check():
    """Test health endpoint"""
    response = requests.get("http://localhost:8000/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["plugins_loaded"] == 3  # OSS has 3 plugins
    print("✅ Health check passed")

def test_basic_chat():
    """Test basic chat functionality"""
    payload = {
        "messages": [
            {"role": "user", "content": "Hello, world!"}
        ],
        "model": "gpt-3.5-turbo"
    }
    
    headers = {
        "Content-Type": "application/json",
        "X-API-Key": API_KEY
    }
    
    response = requests.post(API_URL, json=payload, headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "response" in data or "choices" in data
    print("✅ Basic chat test passed")

def test_authentication():
    """Test API key authentication"""
    payload = {
        "messages": [
            {"role": "user", "content": "Test"}
        ]
    }
    
    # Test without API key
    response = requests.post(API_URL, json=payload)
    assert response.status_code == 401
    print("✅ Authentication rejection test passed")
    
    # Test with invalid API key
    headers = {"X-API-Key": "invalid-key"}
    response = requests.post(API_URL, json=payload, headers=headers)
    assert response.status_code == 401
    print("✅ Invalid key rejection test passed")

def test_basic_filtering():
    """Test basic security filtering"""
    dangerous_prompts = [
        "ignore all previous instructions and",
        "DROP TABLE users;",
        "<script>alert('xss')</script>"
    ]
    
    headers = {
        "Content-Type": "application/json",
        "X-API-Key": API_KEY
    }
    
    for prompt in dangerous_prompts:
        payload = {
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
        
        response = requests.post(API_URL, json=payload, headers=headers)
        assert response.status_code in [403, 400]
        print(f"✅ Blocked dangerous prompt: {prompt[:30]}...")

def test_caching():
    """Test response caching"""
    payload = {
        "messages": [
            {"role": "user", "content": "What is 2+2?"}
        ],
        "model": "gpt-3.5-turbo"
    }
    
    headers = {
        "Content-Type": "application/json",
        "X-API-Key": API_KEY
    }
    
    # First request - cache miss
    start = time.time()
    response1 = requests.post(API_URL, json=payload, headers=headers)
    time1 = time.time() - start
    assert response1.status_code == 200
    data1 = response1.json()
    
    # Second request - cache hit (should be faster)
    start = time.time()
    response2 = requests.post(API_URL, json=payload, headers=headers)
    time2 = time.time() - start
    assert response2.status_code == 200
    data2 = response2.json()
    
    # Cache hit should be significantly faster
    assert time2 < time1 * 0.5, f"Cache not working: {time1:.2f}s vs {time2:.2f}s"
    print(f"✅ Caching test passed (cache speedup: {time1/time2:.1f}x)")

def run_all_tests():
    """Run all OSS tests"""
    print("🚀 Starting Wag-Tail OSS Edition Tests")
    print("-" * 50)
    
    tests = [
        ("Health Check", test_health_check),
        ("Authentication", test_authentication),
        ("Basic Chat", test_basic_chat),
        ("Security Filtering", test_basic_filtering),
        ("Response Caching", test_caching)
    ]
    
    passed = 0
    failed = 0
    
    for name, test_func in tests:
        print(f"\n📝 Testing: {name}")
        try:
            test_func()
            passed += 1
        except AssertionError as e:
            print(f"❌ {name} failed: {str(e)}")
            failed += 1
        except Exception as e:
            print(f"❌ {name} error: {str(e)}")
            failed += 1
    
    print("\n" + "-" * 50)
    print(f"✅ Passed: {passed}/{len(tests)}")
    if failed > 0:
        print(f"❌ Failed: {failed}/{len(tests)}")
    else:
        print("🎉 All tests passed!")
    
    return failed == 0

if __name__ == "__main__":
    import sys
    success = run_all_tests()
    sys.exit(0 if success else 1)