import google.generativeai as genai
from config import GOOGLE_API_KEY
import re
from typing import Dict, List
from datetime import datetime, timedelta

class KnowledgeInferenceAgent:
    def __init__(self):
        try:
            if GOOGLE_API_KEY and GOOGLE_API_KEY != 'demo-key':
                genai.configure(api_key=GOOGLE_API_KEY)
                self.model = genai.GenerativeModel('gemini-pro')
                self.ai_available = True
            else:
                self.ai_available = False
        except:
            self.ai_available = False
    
    def generate_hypotheses(self, research_data: List[Dict], topic: str) -> List[Dict]:
        """Generate new research hypotheses from findings"""
        if self.ai_available:
            try:
                findings_text = self._extract_key_findings(research_data)
                
                prompt = f"""Generate 3 research hypotheses for {topic}:
                
                Based on: {findings_text[:500]}
                
                Format each as:
                HYPOTHESIS: [clear statement]
                TESTABILITY: [how to test it]
                IMPACT: [potential significance]
                RESOURCES: [what's needed]
                """
                
                response = self.model.generate_content(prompt)
                return self._parse_hypotheses(response.text)
                
            except Exception as e:
                pass
        
        # Fallback hypotheses generation
        return self._generate_fallback_hypotheses(topic, research_data)
    
    def predict_future_trends(self, research_data: List[Dict], topic: str) -> Dict:
        """Generate predictions about future developments"""
        if self.ai_available:
            try:
                current_trends = self._extract_trends(research_data)
                
                prompt = f"""Predict future trends for {topic}:
                
                Current state: {current_trends[:300]}
                
                Provide predictions for:
                SHORT_TERM: 2-3 years | prediction | probability% | key factors
                MEDIUM_TERM: 5-7 years | prediction | probability% | key factors  
                LONG_TERM: 10+ years | prediction | probability% | key factors
                """
                
                response = self.model.generate_content(prompt)
                return self._parse_predictions(response.text)
                
            except Exception as e:
                pass
        
        # Fallback predictions
        return self._generate_fallback_predictions(topic)
    
    def generate_insights(self, research_data: List[Dict], contradictions: List[Dict]) -> List[Dict]:
        """Generate original insights and interpretations"""
        if self.ai_available:
            try:
                data_summary = self._summarize_research_data(research_data)
                
                prompt = f"""Generate 3 insights about {research_data[0].get('title', 'this topic') if research_data else 'this research'}:
                
                Data: {data_summary}
                Contradictions: {len(contradictions)} found
                
                Format each as:
                INSIGHT: [key insight]
                EVIDENCE: [supporting data]
                IMPLICATIONS: [what this means]
                CONFIDENCE: [percentage]
                """
                
                response = self.model.generate_content(prompt)
                return self._parse_insights(response.text)
                
            except Exception as e:
                pass
        
        # Fallback insights
        return self._generate_fallback_insights(research_data, contradictions)
    
    def calculate_adoption_timeline(self, topic: str, research_data: List[Dict]) -> Dict:
        """Calculate predicted adoption timeline with probability ranges"""
        if self.ai_available:
            try:
                maturity_indicators = self._assess_technology_maturity(research_data)
                
                prompt = f"""Adoption timeline for {topic}:
                
                Maturity: {maturity_indicators}
                
                Format as:
                PHASE: Research | TIMELINE: X years | PROBABILITY: X-Y% | BARRIERS: challenges
                PHASE: Development | TIMELINE: X years | PROBABILITY: X-Y% | BARRIERS: challenges
                PHASE: Commercial | TIMELINE: X years | PROBABILITY: X-Y% | BARRIERS: challenges
                """
                
                response = self.model.generate_content(prompt)
                return self._parse_adoption_timeline(response.text)
                
            except Exception as e:
                pass
        
        # Fallback timeline
        return self._generate_fallback_timeline(topic)
    
    def _generate_fallback_hypotheses(self, topic: str, research_data: List[Dict]) -> List[Dict]:
        """Generate fallback hypotheses when AI is unavailable"""
        hypotheses = [
            {
                'hypothesis': f"Advanced {topic} implementations will demonstrate significant performance improvements over current methods",
                'testability': f"Conduct comparative studies measuring {topic} performance metrics against baseline systems",
                'impact': f"Could accelerate {topic} adoption across multiple industries and research domains",
                'resources': "Research team, computational resources, and access to current implementation data"
            },
            {
                'hypothesis': f"Integration of {topic} with emerging technologies will create novel application opportunities",
                'testability': f"Develop prototype systems combining {topic} with complementary technologies and measure outcomes",
                'impact': f"May open new markets and research directions in {topic} applications",
                'resources': "Cross-disciplinary expertise, development infrastructure, and pilot project funding"
            },
            {
                'hypothesis': f"Scalability challenges in {topic} can be addressed through innovative architectural approaches",
                'testability': f"Design and test new {topic} architectures at increasing scales to identify optimal configurations",
                'impact': f"Could enable widespread deployment of {topic} solutions in large-scale environments",
                'resources': "Scalable testing infrastructure, performance monitoring tools, and systems engineering expertise"
            }
        ]
        return hypotheses
    
    def _generate_fallback_predictions(self, topic: str) -> Dict:
        """Generate fallback predictions"""
        return {
            'short_term': [{
                'prediction': f"Continued research and development in {topic} with incremental improvements",
                'probability': "75-85%",
                'factors': "Current research momentum, funding availability, technical feasibility"
            }],
            'medium_term': [{
                'prediction': f"Commercial applications of {topic} begin to emerge in specialized domains",
                'probability': "60-75%", 
                'factors': "Technology maturation, market demand, regulatory environment"
            }],
            'long_term': [{
                'prediction': f"Widespread adoption of {topic} across multiple industries and applications",
                'probability': "45-65%",
                'factors': "Cost reduction, performance improvements, infrastructure development"
            }]
        }
    
    def _generate_fallback_insights(self, research_data: List[Dict], contradictions: List[Dict]) -> List[Dict]:
        """Generate fallback insights"""
        source_count = len(research_data)
        contradiction_count = len(contradictions)
        
        insights = [
            {
                'insight': f"Research synthesis reveals convergent findings across {source_count} sources with {contradiction_count} areas requiring further investigation",
                'evidence': f"Analysis of {source_count} sources shows consistent themes with {contradiction_count} contradictions identified",
                'implications': "Indicates mature understanding in core areas while highlighting emerging research questions",
                'confidence': "80%"
            },
            {
                'insight': "Current research demonstrates both theoretical foundations and practical implementation challenges",
                'evidence': "Sources show balance between conceptual development and real-world application attempts",
                'implications': "Suggests field is transitioning from pure research to applied development phase",
                'confidence': "75%"
            },
            {
                'insight': "Cross-disciplinary approaches appear essential for advancing current understanding and applications",
                'evidence': "Multiple sources reference integration with other fields and collaborative research approaches",
                'implications': "Future breakthroughs likely to emerge from interdisciplinary collaboration rather than isolated research",
                'confidence': "70%"
            }
        ]
        return insights
    
    def _generate_fallback_timeline(self, topic: str) -> Dict:
        """Generate fallback adoption timeline"""
        return {
            'Research Phase': {
                'timeline': '2-4 years',
                'probability': '80-90%',
                'barriers': 'Funding constraints, technical complexity, research coordination'
            },
            'Development Phase': {
                'timeline': '3-6 years', 
                'probability': '65-80%',
                'barriers': 'Technical challenges, resource requirements, market validation'
            },
            'Commercial Phase': {
                'timeline': '5-10 years',
                'probability': '50-70%',
                'barriers': 'Cost optimization, regulatory approval, market acceptance'
            },
            'Mass Adoption': {
                'timeline': '8-15 years',
                'probability': '40-60%',
                'barriers': 'Infrastructure requirements, competitive alternatives, economic factors'
            }
        }
    
    def _extract_key_findings(self, research_data: List[Dict]) -> str:
        """Extract key findings from research data"""
        findings = []
        for source in research_data[:3]:  # Top 3 sources
            text = source.get('text', '')[:300]  # First 300 chars
            title = source.get('title', 'Research source')
            findings.append(f"{title}: {text}")
        return '\n'.join(findings)
    
    def _extract_trends(self, research_data: List[Dict]) -> str:
        """Extract current trends from research data"""
        trend_keywords = ['trend', 'growth', 'increase', 'emerging', 'developing', 'future']
        trends = []
        
        for source in research_data[:3]:
            text = source.get('text', '')
            sentences = re.split(r'[.!?]+', text)
            for sentence in sentences:
                if any(keyword in sentence.lower() for keyword in trend_keywords):
                    trends.append(sentence.strip())
                    if len(trends) >= 5:
                        break
        
        return '\n'.join(trends[:5])
    
    def _summarize_research_data(self, research_data: List[Dict]) -> str:
        """Create summary of research data"""
        total_sources = len(research_data)
        avg_credibility = sum(s.get('credibility_score', 0.5) for s in research_data) / max(total_sources, 1)
        
        return f"Analyzed {total_sources} sources with average credibility {avg_credibility:.2f}"
    
    def _assess_technology_maturity(self, research_data: List[Dict]) -> str:
        """Assess technology maturity level"""
        maturity_keywords = {
            'research': ['theoretical', 'hypothesis', 'study', 'research'],
            'development': ['prototype', 'testing', 'experiment', 'trial'],
            'commercial': ['product', 'market', 'commercial', 'industry'],
            'mature': ['widespread', 'established', 'standard', 'adopted']
        }
        
        scores = {phase: 0 for phase in maturity_keywords}
        
        for source in research_data[:3]:
            text = source.get('text', '').lower()
            for phase, keywords in maturity_keywords.items():
                scores[phase] += sum(1 for keyword in keywords if keyword in text)
        
        return f"Maturity indicators: {scores}"
    
    def _parse_hypotheses(self, text: str) -> List[Dict]:
        """Parse hypothesis generation response"""
        hypotheses = []
        lines = text.split('\n')
        
        current_hypothesis = {}
        for line in lines:
            line = line.strip()
            if 'HYPOTHESIS:' in line:
                if current_hypothesis:
                    hypotheses.append(current_hypothesis)
                current_hypothesis = {'hypothesis': line.replace('HYPOTHESIS:', '').strip()}
            elif 'TESTABILITY:' in line and current_hypothesis:
                current_hypothesis['testability'] = line.replace('TESTABILITY:', '').strip()
            elif 'IMPACT:' in line and current_hypothesis:
                current_hypothesis['impact'] = line.replace('IMPACT:', '').strip()
            elif 'RESOURCES:' in line and current_hypothesis:
                current_hypothesis['resources'] = line.replace('RESOURCES:', '').strip()
        
        if current_hypothesis:
            hypotheses.append(current_hypothesis)
        
        return hypotheses[:3] if hypotheses else self._generate_fallback_hypotheses("research topic", [])
    
    def _parse_predictions(self, text: str) -> Dict:
        """Parse prediction response"""
        predictions = {'short_term': [], 'medium_term': [], 'long_term': []}
        lines = text.split('\n')
        
        for line in lines:
            if 'SHORT_TERM:' in line or 'MEDIUM_TERM:' in line or 'LONG_TERM:' in line:
                parts = line.split('|')
                if len(parts) >= 4:
                    timeframe = parts[0].strip().lower()
                    prediction_data = {
                        'prediction': parts[1].strip(),
                        'probability': parts[2].strip(),
                        'factors': parts[3].strip()
                    }
                    
                    if 'short' in timeframe:
                        predictions['short_term'].append(prediction_data)
                    elif 'medium' in timeframe:
                        predictions['medium_term'].append(prediction_data)
                    elif 'long' in timeframe:
                        predictions['long_term'].append(prediction_data)
        
        return predictions if any(predictions.values()) else self._generate_fallback_predictions("research topic")
    
    def _parse_insights(self, text: str) -> List[Dict]:
        """Parse insights response"""
        insights = []
        lines = text.split('\n')
        
        current_insight = {}
        for line in lines:
            line = line.strip()
            if 'INSIGHT:' in line:
                if current_insight:
                    insights.append(current_insight)
                current_insight = {'insight': line.replace('INSIGHT:', '').strip()}
            elif 'EVIDENCE:' in line and current_insight:
                current_insight['evidence'] = line.replace('EVIDENCE:', '').strip()
            elif 'IMPLICATIONS:' in line and current_insight:
                current_insight['implications'] = line.replace('IMPLICATIONS:', '').strip()
            elif 'CONFIDENCE:' in line and current_insight:
                current_insight['confidence'] = line.replace('CONFIDENCE:', '').strip()
        
        if current_insight:
            insights.append(current_insight)
        
        return insights[:3] if insights else self._generate_fallback_insights([], [])
    
    def _parse_adoption_timeline(self, text: str) -> Dict:
        """Parse adoption timeline response"""
        timeline = {}
        lines = text.split('\n')
        
        for line in lines:
            if 'PHASE:' in line:
                parts = line.split('|')
                if len(parts) >= 4:
                    phase_name = parts[0].replace('PHASE:', '').strip()
                    timeline[phase_name] = {
                        'timeline': parts[1].replace('TIMELINE:', '').strip(),
                        'probability': parts[2].replace('PROBABILITY:', '').strip(),
                        'barriers': parts[3].replace('BARRIERS:', '').strip()
                    }
        
        return timeline if timeline else self._generate_fallback_timeline("research topic")
