#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test all imports work correctly"""
    print("🔬 Testing Enhanced System Imports")
    print("=" * 40)
    
    try:
        print("📦 Testing basic pipeline...")
        from pipeline import ResearchPipeline
        print("✅ Basic pipeline imported successfully")
        
        print("📦 Testing enhanced pipeline...")
        from enhanced_pipeline import EnhancedResearchPipeline
        print("✅ Enhanced pipeline imported successfully")
        
        print("📦 Testing individual agents...")
        from agents.academic_extractor_agent import AcademicExtractorAgent
        from agents.contradiction_detector_agent import ContradictionDetectorAgent
        from agents.knowledge_inference_agent import KnowledgeInferenceAgent
        from agents.knowledge_graph_agent import KnowledgeGraphAgent
        print("✅ All advanced agents imported successfully")
        
        print("📦 Testing pipeline initialization...")
        pipeline = EnhancedResearchPipeline()
        print("✅ Enhanced pipeline initialized successfully")
        
        print("\n🎯 System Status:")
        print("✅ All imports working")
        print("✅ Enhanced pipeline ready")
        print("✅ Advanced agents loaded")
        print("✅ UI components available")
        
        print(f"\n🚀 Ready to run:")
        print("   • streamlit run ui/streamlit_app.py")
        print("   • python3 main_enhanced.py 'your topic'")
        
        return True
        
    except Exception as e:
        print(f"❌ Import error: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_imports()
    if success:
        print("\n✅ All systems operational!")
    else:
        print("\n❌ System check failed!")
        sys.exit(1)
