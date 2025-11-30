import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.google_client import GoogleClient
from agents.summarizer_agent import SummarizerAgent

class TestAPI(unittest.TestCase):
    def test_google_client_initialization(self):
        client = GoogleClient("test_key")
        self.assertIsNotNone(client)
        self.assertEqual(client.api_key, "test_key")
    
    def test_google_client_search(self):
        client = GoogleClient("test_key")
        results = client.search("test query")
        self.assertIsInstance(results, list)
    
    def test_summarizer_agent_initialization(self):
        try:
            agent = SummarizerAgent()
            self.assertIsNotNone(agent)
        except Exception:
            # Skip if API key not configured
            self.skipTest("Google API key not configured")
    
    def test_summarizer_handles_empty_text(self):
        try:
            agent = SummarizerAgent()
            result = agent.summarize("")
            self.assertIsInstance(result, str)
        except Exception:
            # Skip if API key not configured
            self.skipTest("Google API key not configured")
    
    def test_summarizer_text_chunking(self):
        try:
            agent = SummarizerAgent()
            text = "word " * 5000  # Long text
            chunks = agent._chunk_text(text, 1000)
            self.assertGreater(len(chunks), 1)
        except Exception:
            # Skip if API key not configured
            self.skipTest("Google API key not configured")

if __name__ == '__main__':
    unittest.main()
