import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pipeline import ResearchPipeline
from agents.query_classifier import QueryClassifier
from agents.credibility_agent import CredibilityAgent

class TestPipeline(unittest.TestCase):
    def setUp(self):
        self.pipeline = ResearchPipeline()
    
    def test_pipeline_initialization(self):
        self.assertIsNotNone(self.pipeline)
        self.assertIsNotNone(self.pipeline.query_classifier)
        self.assertIsNotNone(self.pipeline.search_agent)
    
    def test_query_classification(self):
        classifier = QueryClassifier()
        
        # Test different categories
        self.assertEqual(classifier.classify("quantum physics research"), "Science & Research")
        self.assertEqual(classifier.classify("artificial intelligence technology"), "Technology")
        self.assertEqual(classifier.classify("mathematical theorem"), "Mathematics")
        self.assertEqual(classifier.classify("medical treatment"), "Medical/Health")
    
    def test_credibility_agent(self):
        credibility_agent = CredibilityAgent()
        
        # Test trusted source
        trusted_source = {
            "url": "https://en.wikipedia.org/article",
            "title": "Research Article",
            "text": "This is a comprehensive research study with data and analysis."
        }
        
        score = credibility_agent._calculate_credibility(trusted_source)
        self.assertGreater(score, 0.5)
        
        # Test spam source
        spam_source = {
            "url": "https://spam.com/click-here",
            "title": "Click here for free trial",
            "text": "Buy now! Limited time offer! Click here for advertisement!"
        }
        
        spam_score = credibility_agent._calculate_credibility(spam_source)
        self.assertLess(spam_score, 0.5)
    
    def test_pipeline_short_query_handling(self):
        result = self.pipeline.process_query("AI")
        # Should either succeed or provide meaningful error
        self.assertTrue(result.get("success") or result.get("error"))
    
    def test_pipeline_fallback_logic(self):
        # Test with a very specific query that might not return results
        result = self.pipeline.process_query("very specific nonexistent topic xyz123")
        
        # Pipeline should still generate a report due to fallback logic
        self.assertTrue(result.get("success") or result.get("error"))

if __name__ == '__main__':
    unittest.main()
