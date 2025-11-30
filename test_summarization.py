#!/usr/bin/env python3
"""Test enhanced summarization capabilities"""

from agents.summarizer_agent import SummarizerAgent
from utils.text_clean import TextCleaner
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def test_text_cleaning():
    print("🧹 Testing Enhanced Text Cleaning...")
    cleaner = TextCleaner()
    
    # Test with messy academic text
    messy_text = """
    <p>Quantum computing [1,2,3] uses quantum bits (qubits) that can represent 0 and 1 simultaneously.
    \\textbf{Key algorithms} like Shor's and Grover's show potential speedups.
    See Figure 1 and Table 2 for details. 
    Contact us at info@example.com or visit https://example.com
    Abstract: This paper discusses... Introduction: Quantum mechanics...
    </p>
    """
    
    cleaned = cleaner.clean(messy_text)
    print(f"Original: {len(messy_text)} chars")
    print(f"Cleaned: {len(cleaned)} chars")
    print(f"Result: {cleaned}")
    print()

def test_chunking():
    print("✂️ Testing Text Chunking...")
    cleaner = TextCleaner()
    
    # Create long text
    long_text = "Quantum computing represents a revolutionary approach to information processing. " * 50
    chunks = cleaner.chunk_text(long_text, chunk_size=100)
    
    print(f"Original text: {len(long_text.split())} words")
    print(f"Number of chunks: {len(chunks)}")
    for i, chunk in enumerate(chunks[:3]):
        print(f"Chunk {i+1}: {len(chunk.split())} words")
    print()

def test_summarization():
    print("📝 Testing Enhanced Summarization...")
    summarizer = SummarizerAgent()
    
    # Test cases
    test_cases = [
        {
            "title": "Quantum Computing Basics",
            "text": "Quantum computing uses quantum bits (qubits) that can represent 0 and 1 simultaneously through superposition. This allows quantum computers to perform certain calculations exponentially faster than classical computers. Key algorithms include Shor's algorithm for factoring and Grover's algorithm for searching."
        },
        {
            "title": "Machine Learning Applications",
            "text": "Machine learning has revolutionized many industries by enabling computers to learn patterns from data without explicit programming. Applications include image recognition, natural language processing, recommendation systems, and autonomous vehicles. Deep learning, a subset of machine learning, uses neural networks with multiple layers to model complex patterns." * 10
        },
        {
            "title": "Short Content",
            "text": "AI is transforming technology."
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n--- Test Case {i}: {case['title']} ---")
        print(f"Input length: {len(case['text'])} chars, {len(case['text'].split())} words")
        
        summary = summarizer.summarize(case['text'], case['title'])
        
        print(f"Summary length: {len(summary)} chars")
        print(f"Summary: {summary}")
        print("-" * 50)

def test_batch_processing():
    print("\n🔄 Testing Batch Processing...")
    summarizer = SummarizerAgent()
    
    sources = [
        {
            "title": "Artificial Intelligence Overview",
            "text": "Artificial intelligence (AI) refers to the simulation of human intelligence in machines. It includes machine learning, natural language processing, and computer vision.",
            "url": "https://example.com/ai"
        },
        {
            "title": "Climate Change Research",
            "text": "Climate change refers to long-term shifts in global temperatures and weather patterns. Human activities, particularly burning fossil fuels, are the primary cause of recent climate change.",
            "url": "https://example.com/climate"
        }
    ]
    
    summaries = summarizer.summarize_batch(sources)
    
    for i, (source, summary) in enumerate(zip(sources, summaries)):
        print(f"\nSource {i+1}: {source['title']}")
        print(f"Summary: {summary}")

if __name__ == "__main__":
    print("🧪 Testing Enhanced Summarization System")
    print("=" * 60)
    
    try:
        test_text_cleaning()
        test_chunking()
        test_summarization()
        test_batch_processing()
        print("\n🎉 All summarization tests completed!")
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
        import traceback
        traceback.print_exc()
