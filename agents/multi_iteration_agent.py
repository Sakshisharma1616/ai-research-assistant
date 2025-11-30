import google.generativeai as genai
from config import Config
import logging

class MultiIterationAgent:
    def __init__(self, research_agent, credibility_agent):
        self.research_agent = research_agent
        self.credibility_agent = credibility_agent
        self.confidence_threshold = 0.85
        self.max_iterations = 3
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    def iterative_research(self, initial_query):
        """Perform multi-iteration research until confidence threshold is met"""
        all_sources = []
        current_query = initial_query
        iteration = 0
        
        while iteration < self.max_iterations:
            iteration += 1
            logging.info(f"Research iteration {iteration} for query: {current_query}")
            
            # Step 1: Search with current query
            sources = self.research_agent.search(current_query, num_results=8)
            
            # Step 2: Extract and score sources
            scored_sources = self.credibility_agent.verify_sources(sources)
            all_sources.extend(scored_sources)
            
            # Step 3: Calculate confidence
            confidence = self._calculate_research_confidence(all_sources)
            logging.info(f"Iteration {iteration} confidence: {confidence:.3f}")
            
            # Step 4: Check if confidence threshold met
            if confidence >= self.confidence_threshold:
                logging.info(f"Confidence threshold met after {iteration} iterations")
                break
            
            # Step 5: Refine query for next iteration
            if iteration < self.max_iterations:
                current_query = self._refine_query(initial_query, all_sources, iteration)
                logging.info(f"Refined query for iteration {iteration + 1}: {current_query}")
        
        # Remove duplicates and return best sources
        unique_sources = self._remove_duplicates(all_sources)
        return self._select_best_sources(unique_sources, target_count=10)
    
    def _calculate_research_confidence(self, sources):
        """Calculate overall research confidence based on source quality and coverage"""
        if not sources:
            return 0.0
        
        # Factor 1: Average credibility score
        avg_credibility = sum(s.get('credibility_score', 0) for s in sources) / len(sources)
        
        # Factor 2: Source diversity (different domains)
        domains = set()
        for source in sources:
            url = source.get('url', '')
            if url:
                from urllib.parse import urlparse
                domain = urlparse(url).netloc
                domains.add(domain)
        
        diversity_score = min(len(domains) / 5.0, 1.0)  # Normalize to max 5 domains
        
        # Factor 3: Content coverage (total content length)
        total_content = sum(len(s.get('text', '')) for s in sources)
        coverage_score = min(total_content / 20000, 1.0)  # Normalize to 20k chars
        
        # Factor 4: High-quality source ratio
        high_quality_sources = sum(1 for s in sources if s.get('credibility_score', 0) >= 0.7)
        quality_ratio = high_quality_sources / max(len(sources), 1)
        
        # Weighted confidence score
        confidence = (
            0.4 * avg_credibility +
            0.25 * diversity_score +
            0.2 * coverage_score +
            0.15 * quality_ratio
        )
        
        return min(confidence, 1.0)
    
    def _refine_query(self, original_query, current_sources, iteration):
        """Refine search query based on current findings"""
        try:
            # Extract key terms from high-quality sources
            high_quality_sources = [s for s in current_sources if s.get('credibility_score', 0) >= 0.6]
            
            if high_quality_sources:
                # Get sample text from best sources
                sample_texts = []
                for source in high_quality_sources[:3]:
                    text = source.get('text', '')[:500]  # First 500 chars
                    sample_texts.append(text)
                
                combined_text = ' '.join(sample_texts)
                
                # Use AI to suggest query refinements
                prompt = f"""Based on this research about "{original_query}", suggest 3 refined search queries to find more comprehensive information:

Current findings sample:
{combined_text}

Original query: {original_query}
Iteration: {iteration}

Suggest more specific or alternative search terms to improve research coverage:"""
                
                response = self.model.generate_content(prompt)
                if response.text:
                    # Extract first suggested query
                    suggestions = response.text.split('\n')
                    for suggestion in suggestions:
                        if suggestion.strip() and len(suggestion.strip()) > 5:
                            return suggestion.strip().replace('1.', '').replace('-', '').strip()
            
            # Fallback refinements
            refinements = {
                1: f"{original_query} research methodology applications",
                2: f"{original_query} latest developments innovations",
                3: f"{original_query} challenges limitations future"
            }
            
            return refinements.get(iteration, original_query)
            
        except Exception as e:
            logging.warning(f"Query refinement failed: {str(e)}")
            return f"{original_query} advanced research"
    
    def _remove_duplicates(self, sources):
        """Remove duplicate sources based on URL and content similarity"""
        seen_urls = set()
        unique_sources = []
        
        for source in sources:
            url = source.get('url', '')
            if url not in seen_urls:
                seen_urls.add(url)
                unique_sources.append(source)
        
        return unique_sources
    
    def _select_best_sources(self, sources, target_count=10):
        """Select best sources based on comprehensive scoring"""
        # Sort by credibility score
        sorted_sources = sorted(sources, key=lambda x: x.get('credibility_score', 0), reverse=True)
        
        # Ensure diversity in source types
        selected = []
        source_types_count = {}
        
        for source in sorted_sources:
            source_type = source.get('source_type', 'web')
            
            # Limit sources per type to ensure diversity
            type_limit = {
                'arxiv': 4,
                'academic': 4,
                'wikipedia': 2,
                'web': 6
            }
            
            current_count = source_types_count.get(source_type, 0)
            if current_count < type_limit.get(source_type, 3):
                selected.append(source)
                source_types_count[source_type] = current_count + 1
                
                if len(selected) >= target_count:
                    break
        
        return selected
