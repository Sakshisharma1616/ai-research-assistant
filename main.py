from pipeline import ResearchPipeline
import sys

def main():
    print("🔬 AI Research Assistant - Enhanced Pipeline")
    print("=" * 50)
    
    if len(sys.argv) > 1:
        # Command line usage
        query = " ".join(sys.argv[1:])
        pipeline = ResearchPipeline()
        
        print(f"Processing query: {query}")
        result = pipeline.process_query(query)
        
        if result.get("success"):
            print(f"\n✅ Research completed!")
            print(f"Category: {result['category']}")
            print(f"Sources: {result['sources_count']}")
            print(f"Report saved to: {result['report_path']}")
        else:
            print(f"❌ Error: {result.get('error', 'Unknown error')}")
    
    else:
        # Interactive mode
        pipeline = ResearchPipeline()
        
        while True:
            query = input("\nEnter research topic (or 'quit' to exit): ").strip()
            
            if query.lower() in ['quit', 'exit', 'q']:
                print("Goodbye! 👋")
                break
            
            if not query:
                print("Please enter a valid topic.")
                continue
            
            print(f"\n🔍 Processing: {query}")
            result = pipeline.process_query(query)
            
            if result.get("success"):
                print(f"✅ Success! Category: {result['category']}")
                print(f"📊 Sources analyzed: {result['sources_count']}")
                print(f"📄 Report saved: {result['report_path']}")
                
                # Show key points
                key_points = result.get("summary", [])
                if key_points:
                    print("\n🔑 Key Points:")
                    for point in key_points[:5]:
                        print(f"  • {point}")
            else:
                print(f"❌ Error: {result.get('error', 'Processing failed')}")

if __name__ == '__main__':
    main()
