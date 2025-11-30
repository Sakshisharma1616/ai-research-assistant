#!/usr/bin/env python3
"""Test AI-powered fallback summary generation"""

from agents.summarizer_agent import SummarizerAgent
import os

def test_ai_fallback():
    print("🤖 Testing AI-Powered Fallback Summary Generation")
    print("=" * 60)
    
    # Check if API key is set
    if not os.getenv('GOOGLE_API_KEY'):
        print("⚠️  GOOGLE_API_KEY not set. Set it to test AI fallback:")
        print("   export GOOGLE_API_KEY='your_api_key_here'")
        return
    
    summarizer = SummarizerAgent()
    
    # Test cases for AI fallback
    test_cases = [
        {
            "title": "Quantum Computing",
            "text": "",  # Empty text - should trigger AI fallback
            "source_index": 1
        },
        {
            "title": "Machine Learning Applications",
            "text": "Short text",  # Too short - should trigger AI fallback
            "source_index": 2
        },
        {
            "title": "Climate Change Research",
            "text": "Climate change is a significant global challenge affecting weather patterns and ecosystems worldwide.",
            "source_index": 3
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n--- Test Case {i}: {case['title']} ---")
        print(f"Input text length: {len(case['text'])} chars")
        
        try:
            summary = summarizer.summarize(
                case['text'], 
                case['title'], 
                case['source_index']
            )
            
            print(f"Generated summary:")
            print(f"{summary}")
            print(f"Summary length: {len(summary)} chars")
            
            # Check if citation was added
            source_ref = f"[Source {case['source_index']}]"
            has_citation = source_ref in summary
            print(f"Citation included: {'✅' if has_citation else '❌'}")
            
        except Exception as e:
            print(f"❌ Error: {str(e)}")
        
        print("-" * 50)

if __name__ == "__main__":
    test_ai_fallback()
