#!/usr/bin/env python3
"""Check available Gemini models"""

import google.generativeai as genai
import os

def check_available_models():
    api_key = os.getenv('GOOGLE_API_KEY')
    
    if not api_key:
        print("❌ GOOGLE_API_KEY not set")
        print("Set it with: export GOOGLE_API_KEY='your_key_here'")
        return
    
    try:
        genai.configure(api_key=api_key)
        
        print("🔍 Available Gemini models:")
        print("-" * 40)
        
        models = genai.list_models()
        for model in models:
            if 'gemini' in model.name.lower():
                print(f"✅ {model.name}")
                print(f"   Supported methods: {model.supported_generation_methods}")
                print()
        
        # Test the model we're using
        print("🧪 Testing gemini-1.5-flash...")
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content("Say 'Hello, AI Research Assistant!'")
        print(f"✅ Test successful: {response.text}")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        
        # Try alternative model names
        alternative_models = [
            'gemini-1.5-pro',
            'gemini-1.0-pro',
            'models/gemini-1.5-flash',
            'models/gemini-pro'
        ]
        
        print("\n🔄 Trying alternative models...")
        for model_name in alternative_models:
            try:
                model = genai.GenerativeModel(model_name)
                response = model.generate_content("Test")
                print(f"✅ {model_name} works!")
                break
            except:
                print(f"❌ {model_name} failed")

if __name__ == "__main__":
    check_available_models()
