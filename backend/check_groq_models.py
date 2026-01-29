#!/usr/bin/env python3
"""Check available Groq models"""

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv('GROQ_API_KEY')

if not api_key:
    print("❌ GROQ_API_KEY not found in .env")
    exit(1)

try:
    client = Groq(api_key=api_key)
    models = client.models.list()
    
    print("\n📋 Available Groq Models:\n")
    for model in models.data:
        print(f"  • {model.id}")
        
except Exception as e:
    print(f"❌ Error listing models: {e}")
    print("\nTrying to use a simple model to test connection...")
    try:
        client = Groq(api_key=api_key)
        # Try with a known working model
        message = client.chat.completions.create(
            messages=[{"role": "user", "content": "Hello"}],
            model="mixtral-8x7b-32768",
            max_tokens=10,
        )
        print("✓ mixtral-8x7b-32768 works!")
    except Exception as e2:
        print(f"✗ mixtral-8x7b-32768 failed: {e2}")
