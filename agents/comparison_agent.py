import google.generativeai as genai
from config import Config

class ComparisonAgent:
    def __init__(self):
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    def compare_topics(self, topic1_data, topic2_data, topic1_name, topic2_name):
        """Generate comprehensive comparison between two topics"""
        
        # Extract summaries
        summaries1 = topic1_data.get('summaries', [])
        summaries2 = topic2_data.get('summaries', [])
        
        # Generate comparison analysis
        comparison = self._generate_comparison_analysis(
            summaries1, summaries2, topic1_name, topic2_name
        )
        
        # Create comparison table
        comparison_table = self._create_comparison_table(
            topic1_data, topic2_data, topic1_name, topic2_name
        )
        
        return {
            "comparison_analysis": comparison,
            "comparison_table": comparison_table,
            "similarities": self._extract_similarities(summaries1, summaries2),
            "differences": self._extract_differences(summaries1, summaries2, topic1_name, topic2_name),
            "unique_aspects": self._extract_unique_aspects(summaries1, summaries2, topic1_name, topic2_name)
        }
    
    def _generate_comparison_analysis(self, summaries1, summaries2, topic1, topic2):
        """Generate AI-powered comparison analysis"""
        text1 = "\n".join(summaries1[:3])
        text2 = "\n".join(summaries2[:3])
        
        prompt = f"""Compare and contrast {topic1} vs {topic2} based on these research summaries:

{topic1} Research:
{text1}

{topic2} Research:
{text2}

Provide a comprehensive comparison covering:
1. Key similarities
2. Major differences
3. Unique advantages of each
4. Applications and use cases
5. Current challenges

Comparison Analysis:"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip() if response.text else "Comparison analysis unavailable"
        except:
            return "Comparison analysis could not be generated"
    
    def _create_comparison_table(self, data1, data2, topic1, topic2):
        """Create structured comparison table"""
        table = f"""
| Aspect | {topic1} | {topic2} |
|--------|----------|----------|
| **Sources Analyzed** | {data1.get('sources_count', 0)} | {data2.get('sources_count', 0)} |
| **Quality Score** | {data1.get('quality_score', 'N/A')} | {data2.get('quality_score', 'N/A')} |
| **Category** | {data1.get('category', 'Unknown')} | {data2.get('category', 'Unknown')} |
| **Key Points** | {len(data1.get('summary', []))} | {len(data2.get('summary', []))} |
"""
        return table
    
    def _extract_similarities(self, summaries1, summaries2):
        """Extract common themes between topics"""
        combined_text = f"Topic 1: {' '.join(summaries1[:2])}\n\nTopic 2: {' '.join(summaries2[:2])}"
        
        prompt = f"""Identify 3-4 key similarities or common themes between these two research areas:

{combined_text}

Common themes:"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip() if response.text else "No similarities identified"
        except:
            return "Similarity analysis unavailable"
    
    def _extract_differences(self, summaries1, summaries2, topic1, topic2):
        """Extract key differences between topics"""
        combined_text = f"{topic1}: {' '.join(summaries1[:2])}\n\n{topic2}: {' '.join(summaries2[:2])}"
        
        prompt = f"""Identify 3-4 key differences between {topic1} and {topic2}:

{combined_text}

Key differences:"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip() if response.text else "No differences identified"
        except:
            return "Difference analysis unavailable"
    
    def _extract_unique_aspects(self, summaries1, summaries2, topic1, topic2):
        """Extract unique aspects of each topic"""
        return {
            topic1: f"Unique aspects of {topic1} based on research analysis",
            topic2: f"Unique aspects of {topic2} based on research analysis"
        }
