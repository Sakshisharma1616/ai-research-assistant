#!/usr/bin/env python3
"""Test script for enhanced pipeline features"""

from agents.research_agent import ResearchAgent
from agents.summarizer_agent import SummarizerAgent
from pipeline import ResearchPipeline

def test_enhanced_research_agent():
    print("🔬 Testing Enhanced Research Agent...")
    agent = ResearchAgent()
    
    # Test with a simple query
    results = agent.search("artificial intelligence", num_results=3)
    
    print(f"✅ Found {len(results)} sources")
    for i, result in enumerate(results, 1):
        print(f"  {i}. {result['title'][:50]}...")
        print(f"     Source: {result.get('source_type', 'unknown')}")
        print(f"     Content length: {len(result['text'])} chars")
        if 'metadata' in result:
            print(f"     Author: {result['metadata'].get('author', 'N/A')}")
        print()

def test_enhanced_summarizer():
    print("📝 Testing Enhanced Summarizer...")
    summarizer = SummarizerAgent()
    
    # Test with short content
    short_text = "Artificial intelligence is transforming technology."
    summary = summarizer.summarize(short_text)
    print(f"Short text summary: {summary}")
    
    # Test with longer content
    long_text = "Artificial intelligence represents a revolutionary approach to computing. " * 20
    summary = summarizer.summarize(long_text)
    print(f"Long text summary: {summary[:100]}...")

def test_pipeline_quality():
    print("🚀 Testing Enhanced Pipeline...")
    pipeline = ResearchPipeline()
    
    # Test with a research query
    result = pipeline.process_query("machine learning")
    
    if result.get("success"):
        print(f"✅ Pipeline Success!")
        print(f"   Category: {result['category']}")
        print(f"   Sources: {result['sources_count']}")
        print(f"   Quality Score: {result.get('quality_score', 'N/A')}")
        print(f"   Key Points: {len(result.get('summary', []))}")
    else:
        print(f"❌ Pipeline Error: {result.get('error')}")

if __name__ == "__main__":
    print("🧪 Testing Enhanced AI Research Assistant")
    print("=" * 50)
    
    try:
        test_enhanced_research_agent()
        print("-" * 30)
        test_enhanced_summarizer()
        print("-" * 30)
        test_pipeline_quality()
        print("\n🎉 All tests completed!")
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
