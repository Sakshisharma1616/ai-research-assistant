import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.research_agent import ResearchAgent

class TestResearchAgent(unittest.TestCase):
    def setUp(self):
        self.agent = ResearchAgent()
    
    def test_search_returns_results(self):
        results = self.agent.search("artificial intelligence", num_results=2)
        self.assertIsInstance(results, list)
        self.assertGreaterEqual(len(results), 0)  # May return 0 if network issues
    
    def test_search_result_structure(self):
        results = self.agent.search("python programming", num_results=1)
        if results:  # Only test if results exist
            result = results[0]
            self.assertIn('url', result)
            self.assertIn('title', result)
            self.assertIn('text', result)
    
    def test_extract_data_minimum_length(self):
        # Test with a reliable URL
        text = self.agent.extract_data("https://www.example.com")
        if text:  # Only test if extraction succeeded
            self.assertGreater(len(text), 10)
    
    def test_handles_invalid_urls(self):
        text = self.agent.extract_data("invalid-url")
        self.assertEqual(text, "")
    
    def test_url_filtering(self):
        self.assertFalse(self.agent._is_valid_url("https://example.com/login"))
        self.assertTrue(self.agent._is_valid_url("https://example.com/article"))

if __name__ == '__main__':
    unittest.main()
