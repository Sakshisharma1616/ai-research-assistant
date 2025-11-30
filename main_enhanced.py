from enhanced_pipeline import EnhancedResearchPipeline
import sys
import json

def main():
    print("🚀 AI Research Assistant - ENHANCED INTELLIGENCE")
    print("=" * 60)
    print("🔬 Features: PDF Extraction | Contradiction Detection | Knowledge Graphs")
    print("🧠 AI Inference: Hypothesis Generation | Predictive Analysis | Original Insights")
    print("=" * 60)
    
    if len(sys.argv) > 1:
        # Command line usage
        query = " ".join(sys.argv[1:])
        pipeline = EnhancedResearchPipeline()
        
        print(f"🔍 Processing query: {query}")
        result = pipeline.process_query_advanced(query, include_pdfs=True)
        
        if result.get("success"):
            print(f"\n✅ Enhanced research completed!")
            print(f"📂 Category: {result['category']}")
            print(f"📊 Sources: {result['sources_count']}")
            print(f"⚠️  Contradictions: {len(result.get('contradictions', []))}")
            print(f"💡 Hypotheses: {len(result.get('hypotheses', []))}")
            print(f"🔮 Predictions: Generated")
            print(f"🧠 Insights: {len(result.get('insights', []))}")
            print(f"🕸️  Knowledge Graph: {result.get('knowledge_graph', {}).get('statistics', {}).get('total_concepts', 0)} concepts")
            print(f"📄 Report: {result['report_path']}")
            print(f"🎯 Quality Score: {result.get('quality_score', 0):.2f}")
            
            # Show sample insights
            insights = result.get('insights', [])
            if insights and 'error' not in insights[0]:
                print(f"\n🔑 Sample Insights:")
                for i, insight in enumerate(insights[:3], 1):
                    print(f"  {i}. {insight.get('insight', 'N/A')[:100]}...")
        else:
            print(f"❌ Error: {result.get('error', 'Unknown error')}")
    
    else:
        # Interactive mode
        pipeline = EnhancedResearchPipeline()
        
        print("\n🎯 Interactive Enhanced Research Mode")
        print("Features: PDF analysis, contradiction detection, knowledge graphs, AI inference")
        
        while True:
            query = input("\nEnter research topic (or 'quit' to exit): ").strip()
            
            if query.lower() in ['quit', 'exit', 'q']:
                print("Goodbye! 🚀")
                break
            
            if not query:
                print("Please enter a valid topic.")
                continue
            
            # Ask for PDF inclusion
            include_pdfs = input("Include PDF analysis? (y/n, default=y): ").strip().lower()
            include_pdfs = include_pdfs != 'n'
            
            print(f"\n🔬 Processing: {query}")
            print("🔄 Running enhanced multi-agent analysis...")
            
            result = pipeline.process_query_advanced(query, include_pdfs=include_pdfs)
            
            if result.get("success"):
                print(f"\n✅ SUCCESS! Enhanced Analysis Complete")
                print(f"📂 Category: {result['category']}")
                print(f"📊 Sources analyzed: {result['sources_count']}")
                
                # Advanced metrics
                contradictions = result.get('contradictions', [])
                hypotheses = result.get('hypotheses', [])
                insights = result.get('insights', [])
                kg_stats = result.get('knowledge_graph', {}).get('statistics', {})
                
                print(f"⚠️  Contradictions detected: {len(contradictions)}")
                print(f"💡 Novel hypotheses: {len(hypotheses)}")
                print(f"🧠 Original insights: {len(insights)}")
                print(f"🕸️  Knowledge concepts: {kg_stats.get('total_concepts', 0)}")
                print(f"🎯 Quality score: {result.get('quality_score', 0):.2f}")
                print(f"📄 Report saved: {result['report_path']}")
                
                # Show contradictions if found
                if contradictions:
                    print(f"\n⚠️  CONTRADICTIONS DETECTED:")
                    for i, contradiction in enumerate(contradictions[:2], 1):
                        print(f"  {i}. {contradiction['resolution']['resolution_reason']}")
                
                # Show sample hypotheses
                if hypotheses and 'error' not in hypotheses[0]:
                    print(f"\n💡 NOVEL HYPOTHESES:")
                    for i, hypothesis in enumerate(hypotheses[:2], 1):
                        print(f"  {i}. {hypothesis.get('hypothesis', 'N/A')[:80]}...")
                
                # Show insights
                if insights and 'error' not in insights[0]:
                    print(f"\n🧠 KEY INSIGHTS:")
                    for i, insight in enumerate(insights[:3], 1):
                        confidence = insight.get('confidence', 'N/A')
                        print(f"  {i}. {insight.get('insight', 'N/A')[:80]}... (Confidence: {confidence})")
                
                # Show knowledge graph summary
                if kg_stats:
                    print(f"\n🕸️  KNOWLEDGE GRAPH:")
                    print(f"  • Concepts: {kg_stats.get('total_concepts', 0)}")
                    print(f"  • Relationships: {kg_stats.get('total_relationships', 0)}")
                    central_concepts = kg_stats.get('central_concepts', [])[:5]
                    if central_concepts:
                        print(f"  • Central concepts: {', '.join(central_concepts)}")
                
                # Ask if user wants detailed analysis
                show_details = input("\nShow detailed analysis? (y/n): ").strip().lower()
                if show_details == 'y':
                    print("\n" + "="*50)
                    print("DETAILED ANALYSIS")
                    print("="*50)
                    
                    # Show analysis data
                    analysis_data = result.get('analysis_data', {})
                    if analysis_data:
                        print(f"Analysis timestamp: {analysis_data.get('timestamp', 'N/A')}")
                        quality_metrics = analysis_data.get('quality_metrics', {})
                        print(f"Source diversity: {quality_metrics.get('source_diversity', 0)}")
                        print(f"Average credibility: {quality_metrics.get('avg_credibility', 0):.2f}")
                        print(f"Contradiction rate: {quality_metrics.get('contradiction_rate', 0):.2f}")
            else:
                print(f"❌ Error: {result.get('error', 'Processing failed')}")

if __name__ == '__main__':
    main()
