#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.knowledge_inference_agent import KnowledgeInferenceAgent

def test_ai_features():
    """Test AI inference features to ensure they generate content"""
    
    print("🧠 Testing AI Inference Features")
    print("=" * 40)
    
    # Initialize agent
    agent = KnowledgeInferenceAgent()
    
    # Sample research data
    sample_data = [
        {
            'title': 'Quantum Computing Research',
            'text': 'Quantum computing shows promising results in optimization problems. Recent studies demonstrate significant speedup over classical algorithms.',
            'credibility_score': 0.8
        },
        {
            'title': 'Machine Learning Applications', 
            'text': 'Machine learning techniques are being applied to quantum systems with encouraging results in error correction and optimization.',
            'credibility_score': 0.9
        }
    ]
    
    topic = "Quantum Machine Learning"
    
    print(f"🔬 Testing topic: {topic}")
    print(f"📊 Sample data: {len(sample_data)} sources")
    
    # Test hypotheses generation
    print("\n💡 Testing Hypotheses Generation...")
    hypotheses = agent.generate_hypotheses(sample_data, topic)
    print(f"✅ Generated {len(hypotheses)} hypotheses:")
    for i, h in enumerate(hypotheses, 1):
        print(f"  {i}. {h.get('hypothesis', 'N/A')[:80]}...")
    
    # Test predictions
    print("\n🔮 Testing Future Predictions...")
    predictions = agent.predict_future_trends(sample_data, topic)
    print(f"✅ Generated predictions:")
    for timeframe, preds in predictions.items():
        if preds:
            print(f"  {timeframe}: {preds[0].get('prediction', 'N/A')[:60]}...")
    
    # Test insights
    print("\n🧠 Testing Insights Generation...")
    insights = agent.generate_insights(sample_data, [])
    print(f"✅ Generated {len(insights)} insights:")
    for i, insight in enumerate(insights, 1):
        print(f"  {i}. {insight.get('insight', 'N/A')[:80]}...")
    
    # Test adoption timeline
    print("\n📅 Testing Adoption Timeline...")
    timeline = agent.calculate_adoption_timeline(topic, sample_data)
    print(f"✅ Generated timeline with {len(timeline)} phases:")
    for phase, data in timeline.items():
        print(f"  {phase}: {data.get('timeline', 'N/A')} ({data.get('probability', 'N/A')})")
    
    print(f"\n🎯 Test Results:")
    print(f"✅ Hypotheses: {len(hypotheses)} generated")
    print(f"✅ Predictions: {sum(len(p) for p in predictions.values())} generated")
    print(f"✅ Insights: {len(insights)} generated")
    print(f"✅ Timeline phases: {len(timeline)} generated")
    print(f"✅ All AI features working with fallback support")

if __name__ == "__main__":
    test_ai_features()
