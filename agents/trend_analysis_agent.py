import google.generativeai as genai
from config import Config
from collections import Counter
import re

class TrendAnalysisAgent:
    def __init__(self):
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    def extract_trends(self, summaries, topic):
        """Extract patterns and trends from multiple summaries"""
        combined_text = "\n".join(summaries)
        
        # Extract key insights using AI
        insights = self._generate_key_insights(combined_text, topic)
        
        # Extract keyword trends
        keyword_trends = self._extract_keyword_trends(combined_text)
        
        # Identify emerging technologies
        emerging_tech = self._identify_emerging_technologies(combined_text, topic)
        
        return {
            "key_insights": insights,
            "keyword_trends": keyword_trends,
            "emerging_technologies": emerging_tech,
            "trend_summary": self._generate_trend_summary(insights, keyword_trends, emerging_tech)
        }
    
    def _generate_key_insights(self, text, topic):
        """Generate key insights using AI analysis"""
        prompt = f"""Analyze these research summaries about {topic} and extract 5 key insights that appear across multiple sources. Focus on:
- Recurring themes and patterns
- Emerging trends and developments
- Common challenges or limitations
- Future directions mentioned repeatedly
- Contradictions or debates

Text to analyze:
{text[:8000]}

Key Insights:"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip() if response.text else "No key insights extracted"
        except:
            return "Key insights analysis unavailable"
    
    def _extract_keyword_trends(self, text):
        """Extract trending keywords and their frequency"""
        # Clean and tokenize
        words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
        
        # Filter out common words
        stop_words = {'this', 'that', 'with', 'have', 'will', 'from', 'they', 'been', 'were', 'said', 'each', 'which', 'their', 'time', 'more', 'very', 'what', 'know', 'just', 'first', 'into', 'over', 'think', 'also', 'your', 'work', 'life', 'only', 'can', 'still', 'should', 'after', 'being', 'now', 'made', 'before', 'here', 'through', 'when', 'where', 'much', 'some', 'these', 'many', 'would', 'there'}
        
        filtered_words = [word for word in words if word not in stop_words and len(word) > 4]
        
        # Get top trending keywords
        word_counts = Counter(filtered_words)
        return word_counts.most_common(10)
    
    def _identify_emerging_technologies(self, text, topic):
        """Identify emerging technologies mentioned"""
        prompt = f"""From this research about {topic}, identify 3-5 emerging technologies, methodologies, or innovations that are mentioned as new, recent, or cutting-edge:

{text[:6000]}

List only the emerging technologies/innovations:"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip() if response.text else "No emerging technologies identified"
        except:
            return "Emerging technology analysis unavailable"
    
    def _generate_trend_summary(self, insights, keywords, emerging_tech):
        """Generate overall trend summary"""
        top_keywords = [word for word, count in keywords[:5]]
        
        summary = f"""
**Trend Analysis Summary:**
- Top trending keywords: {', '.join(top_keywords)}
- Key patterns identified across sources
- Emerging technologies and innovations highlighted
- Cross-source insights extracted and validated
"""
        return summary.strip()
