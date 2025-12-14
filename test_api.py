#!/usr/bin/env python3
"""
Quick test to verify OpenRouter API is working
Run this first: python test_api.py
"""
import requests
import json
import os

API_KEY = os.getenv('OPENROUTER_API_KEY', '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')
API_URL = "https://openrouter.ai/api/v1/chat/completions"

print("=" * 60)
print("🔍 Testing OpenRouter API Connection")
print("=" * 60)

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
    "HTTP-Referer": "http://localhost:5000",
    "X-Title": "Health Monitor Test"
}

payload = {
    "model": "mistralai/mistral-7b-instruct:free",
    "messages": [
        {"role": "user", "content": "Say 'API is working!' in one sentence."}
    ],
    "max_tokens": 50
}

try:
    print("📡 Sending test request...")
    response = requests.post(API_URL, headers=headers, json=payload, timeout=30)
    
    print(f"📊 Status Code: {response.status_code}")
    print(f"📋 Response Headers: {dict(response.headers)}")
    
    if response.status_code == 200:
        result = response.json()
        print("\n✅ SUCCESS!")
        print(f"💬 Bot Reply: {result['choices'][0]['message']['content']}")
        print("\n🎉 Your API key is working perfectly!")
    else:
        print(f"\n❌ ERROR {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 401:
            print("\n⚠️  API Key is invalid or expired")
        elif response.status_code == 402:
            print("\n⚠️  No credits remaining")
        elif response.status_code == 429:
            print("\n⚠️  Rate limit exceeded - wait a moment")
            
except requests.exceptions.Timeout:
    print("\n⏰ Request timed out - check your internet connection")
except requests.exceptions.ConnectionError:
    print("\n🌐 Connection error - check your internet connection")
except Exception as e:
    print(f"\n💥 Unexpected error: {e}")

print("=" * 60)