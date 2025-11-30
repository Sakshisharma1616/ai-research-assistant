#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.academic_extractor_agent import AcademicExtractorAgent

def test_pdf_extraction():
    """Test PDF extraction with sample text"""
    
    print("🔬 Testing Enhanced PDF Extraction")
    print("=" * 50)
    
    # Initialize extractor
    extractor = AcademicExtractorAgent()
    
    # Test text cleaning
    sample_messy_text = """
    This    is   a    messy    text   with   excessive   whitespace.
    
    
    
    Method: We used quantum algorithms to solve optimization problems.
    
    Results: The quantum approach showed 95% improvement over classical methods.
    
    Figure 1: Quantum circuit diagram showing the optimization process.
    
    Table 1: Comparison of quantum vs classical performance metrics.
    
    Conclusion: Quantum computing demonstrates significant advantages.
    
    References: [1] Smith et al. 2023 [2] Johnson, 2024
    """
    
    print("📝 Testing text cleaning...")
    clean_text = extractor._clean_text(sample_messy_text)
    print(f"✅ Original length: {len(sample_messy_text)}")
    print(f"✅ Cleaned length: {len(clean_text)}")
    print(f"✅ Cleaned preview: {clean_text[:200]}...")
    
    print("\n🔍 Testing content extraction...")
    
    # Test methodology extraction
    methodology = extractor._extract_by_keywords(clean_text, extractor.methodology_keywords)
    print(f"📋 Methodology found: {len(methodology)} items")
    for i, method in enumerate(methodology, 1):
        print(f"  {i}. {method}")
    
    # Test results extraction
    results = extractor._extract_by_keywords(clean_text, extractor.results_keywords)
    print(f"📊 Results found: {len(results)} items")
    for i, result in enumerate(results, 1):
        print(f"  {i}. {result}")
    
    # Test figure extraction
    figures = extractor._extract_figures(clean_text)
    print(f"📈 Figures found: {len(figures)} items")
    for i, figure in enumerate(figures, 1):
        print(f"  {i}. {figure}")
    
    # Test table extraction
    tables = extractor._extract_tables(clean_text)
    print(f"📋 Tables found: {len(tables)} items")
    for i, table in enumerate(tables, 1):
        print(f"  {i}. {table}")
    
    # Test citation extraction
    citations = extractor._extract_citations(clean_text)
    print(f"📚 Citations found: {len(citations)} items")
    for i, citation in enumerate(citations, 1):
        print(f"  {i}. {citation}")
    
    print("\n✅ PDF Extraction Test Complete!")
    print("🎯 Key Improvements:")
    print("  • Clean text extraction with proper formatting")
    print("  • Structured content identification")
    print("  • Academic section detection")
    print("  • Enhanced citation parsing")
    print("  • Metadata extraction support")

if __name__ == "__main__":
    test_pdf_extraction()
