import google.generativeai as genai
from config import Config

class DeepAnalysisAgent:
    def __init__(self):
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Quality weights for different source types
        self.source_weights = {
            'arxiv': 1.0,
            'academic': 1.0,
            'wikipedia': 0.8,
            'web': 0.5
        }
    
    def perform_deep_analysis(self, topic, sources_with_summaries):
        """Perform multi-level deep analysis"""
        
        # Level 1: Extract facts
        facts = self._extract_facts(sources_with_summaries)
        
        # Level 2: Interpret meaning
        interpretations = self._interpret_meaning(topic, facts)
        
        # Level 3: Form insights
        insights = self._form_insights(topic, interpretations)
        
        # Level 4: Evaluate opinions and contradictions
        evaluations = self._evaluate_opinions(sources_with_summaries)
        
        # Quality-weighted reasoning
        weighted_conclusions = self._quality_weighted_reasoning(sources_with_summaries, insights)
        
        return {
            'facts': facts,
            'interpretations': interpretations,
            'insights': insights,
            'evaluations': evaluations,
            'weighted_conclusions': weighted_conclusions,
            'analysis_confidence': self._calculate_analysis_confidence(sources_with_summaries)
        }
    
    def _extract_facts(self, sources_with_summaries):
        """Level 1: Extract concrete facts from sources"""
        all_facts = []
        
        for source_data in sources_with_summaries:
            source = source_data.get('source', {})
            summary = source_data.get('summary', '')
            
            if len(summary) > 50:
                try:
                    prompt = f"""Extract 3-5 concrete, verifiable facts from this research summary. Focus on specific claims, numbers, and definitive statements:

Summary: {summary}

Extract only factual statements (not opinions or interpretations):"""
                    
                    response = self.model.generate_content(prompt)
                    if response.text:
                        facts = [fact.strip() for fact in response.text.split('\n') if fact.strip() and len(fact.strip()) > 20]
                        
                        for fact in facts[:5]:  # Limit to 5 facts per source
                            all_facts.append({
                                'fact': fact,
                                'source_title': source.get('title', 'Unknown'),
                                'source_credibility': source.get('credibility_score', 0.5),
                                'source_type': source.get('source_type', 'web')
                            })
                except:
                    continue
        
        return all_facts[:20]  # Limit total facts
    
    def _interpret_meaning(self, topic, facts):
        """Level 2: Interpret what the facts mean"""
        if not facts:
            return "Insufficient factual data for interpretation"
        
        try:
            facts_text = '\n'.join([f"• {fact['fact']}" for fact in facts[:10]])
            
            prompt = f"""Analyze these facts about {topic} and explain what they mean in context. Why do these facts matter?

Facts:
{facts_text}

Provide interpretation focusing on:
1. What these facts reveal about the current state
2. Why these developments are significant
3. What patterns or trends emerge

Interpretation:"""
            
            response = self.model.generate_content(prompt)
            return response.text if response.text else "Interpretation analysis unavailable"
            
        except:
            return "Interpretation analysis failed"
    
    def _form_insights(self, topic, interpretations):
        """Level 3: Form insights about implications and future directions"""
        try:
            prompt = f"""Based on this interpretation of {topic} research, form strategic insights about implications and future directions:

Interpretation:
{interpretations}

Generate insights addressing:
1. What does this imply for the future of {topic}?
2. What are the strategic implications?
3. What opportunities and challenges emerge?
4. What should researchers/practitioners focus on next?

Strategic Insights:"""
            
            response = self.model.generate_content(prompt)
            return response.text if response.text else "Insight generation unavailable"
            
        except:
            return "Insight analysis failed"
    
    def _evaluate_opinions(self, sources_with_summaries):
        """Level 4: Evaluate opinions, strengths, weaknesses, and contradictions"""
        evaluations = []
        
        # Detect contradictions
        contradictions = self._detect_contradictions(sources_with_summaries)
        
        # Evaluate source reliability and bias
        reliability_analysis = self._analyze_source_reliability(sources_with_summaries)
        
        # Identify opinion vs fact
        opinion_analysis = self._separate_opinions_from_facts(sources_with_summaries)
        
        return {
            'contradictions': contradictions,
            'reliability_analysis': reliability_analysis,
            'opinion_analysis': opinion_analysis
        }
    
    def _detect_contradictions(self, sources_with_summaries):
        """Detect contradictions between sources"""
        contradictions = []
        
        for i, source1 in enumerate(sources_with_summaries):
            for j, source2 in enumerate(sources_with_summaries[i+1:], i+1):
                summary1 = source1.get('summary', '')
                summary2 = source2.get('summary', '')
                
                if len(summary1) > 100 and len(summary2) > 100:
                    try:
                        prompt = f"""Compare these two research summaries and identify any contradictions or conflicting claims:

Summary A: {summary1[:500]}

Summary B: {summary2[:500]}

Are there any contradictory claims? If yes, describe the contradiction briefly:"""
                        
                        response = self.model.generate_content(prompt)
                        if response.text and 'yes' in response.text.lower():
                            contradictions.append({
                                'source1_title': source1.get('source', {}).get('title', f'Source {i+1}'),
                                'source2_title': source2.get('source', {}).get('title', f'Source {j+1}'),
                                'contradiction': response.text[:300]
                            })
                    except:
                        continue
        
        return contradictions[:5]  # Limit contradictions
    
    def _analyze_source_reliability(self, sources_with_summaries):
        """Analyze overall source reliability"""
        total_sources = len(sources_with_summaries)
        if total_sources == 0:
            return "No sources to analyze"
        
        high_credibility = sum(1 for s in sources_with_summaries 
                              if s.get('source', {}).get('credibility_score', 0) >= 0.7)
        
        source_types = {}
        for source_data in sources_with_summaries:
            source_type = source_data.get('source', {}).get('source_type', 'unknown')
            source_types[source_type] = source_types.get(source_type, 0) + 1
        
        return {
            'total_sources': total_sources,
            'high_credibility_count': high_credibility,
            'reliability_percentage': (high_credibility / total_sources) * 100,
            'source_type_distribution': source_types
        }
    
    def _separate_opinions_from_facts(self, sources_with_summaries):
        """Separate opinions from facts in summaries"""
        opinion_indicators = ['believe', 'think', 'suggest', 'argue', 'claim', 'propose', 'may', 'might', 'could']
        fact_indicators = ['research shows', 'study found', 'data indicates', 'results demonstrate', 'evidence suggests']
        
        analysis = {'opinion_heavy_sources': 0, 'fact_heavy_sources': 0}
        
        for source_data in sources_with_summaries:
            summary = source_data.get('summary', '').lower()
            
            opinion_count = sum(1 for indicator in opinion_indicators if indicator in summary)
            fact_count = sum(1 for indicator in fact_indicators if indicator in summary)
            
            if opinion_count > fact_count:
                analysis['opinion_heavy_sources'] += 1
            else:
                analysis['fact_heavy_sources'] += 1
        
        return analysis
    
    def _quality_weighted_reasoning(self, sources_with_summaries, insights):
        """Apply quality-weighted reasoning to conclusions"""
        if not sources_with_summaries:
            return "No sources available for weighted reasoning"
        
        # Calculate weighted insights based on source credibility
        total_weight = 0
        weighted_insights = []
        
        for source_data in sources_with_summaries:
            source = source_data.get('source', {})
            summary = source_data.get('summary', '')
            
            # Get source weight
            source_type = source.get('source_type', 'web')
            credibility = source.get('credibility_score', 0.5)
            
            # Combined weight: source type weight * credibility score
            weight = self.source_weights.get(source_type, 0.5) * credibility
            total_weight += weight
            
            if len(summary) > 50:
                weighted_insights.append({
                    'summary': summary[:200] + '...',
                    'weight': weight,
                    'source_type': source_type,
                    'credibility': credibility
                })
        
        # Generate weighted conclusion
        try:
            top_weighted_sources = sorted(weighted_insights, key=lambda x: x['weight'], reverse=True)[:5]
            
            weighted_summaries = '\n'.join([
                f"Weight {s['weight']:.2f}: {s['summary']}" 
                for s in top_weighted_sources
            ])
            
            prompt = f"""Based on these quality-weighted research findings, provide a balanced conclusion that gives more emphasis to higher-credibility sources:

Weighted Sources (higher weight = more reliable):
{weighted_summaries}

Previous Insights:
{insights}

Generate a quality-weighted conclusion that prioritizes the most reliable sources:"""
            
            response = self.model.generate_content(prompt)
            return response.text if response.text else "Weighted reasoning unavailable"
            
        except:
            return "Quality-weighted analysis failed"
    
    def _calculate_analysis_confidence(self, sources_with_summaries):
        """Calculate confidence in the analysis"""
        if not sources_with_summaries:
            return 0.0
        
        # Factor 1: Average source credibility
        avg_credibility = sum(s.get('source', {}).get('credibility_score', 0) 
                             for s in sources_with_summaries) / len(sources_with_summaries)
        
        # Factor 2: Source diversity
        source_types = set(s.get('source', {}).get('source_type', 'web') 
                          for s in sources_with_summaries)
        diversity_score = min(len(source_types) / 3.0, 1.0)  # Max 3 types
        
        # Factor 3: Content quality (summary lengths)
        avg_summary_length = sum(len(s.get('summary', '')) 
                                for s in sources_with_summaries) / len(sources_with_summaries)
        content_score = min(avg_summary_length / 500, 1.0)  # Normalize to 500 chars
        
        # Combined confidence
        confidence = (0.5 * avg_credibility + 0.3 * diversity_score + 0.2 * content_score)
        return round(confidence, 3)
