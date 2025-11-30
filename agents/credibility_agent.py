from urllib.parse import urlparse
import re
from datetime import datetime

class CredibilityAgent:
    def __init__(self):
        self.trusted_domains = {
            'arxiv.org': 1.0, 'nature.com': 1.0, 'science.org': 1.0, 'ieee.org': 1.0,
            'acm.org': 1.0, 'springer.com': 0.95, 'sciencedirect.com': 0.95,
            'wikipedia.org': 0.8, 'edu': 0.9, 'gov': 0.95, 'org': 0.7
        }
        self.source_weights = {
            'arxiv': 1.0, 'academic': 1.0, 'wikipedia': 0.8, 'web': 0.5
        }
    
    def verify_sources(self, sources):
        """Enhanced source verification with comprehensive scoring"""
        scored_sources = []
        
        for source in sources:
            comprehensive_score = self._calculate_comprehensive_score(source)
            source['credibility_score'] = comprehensive_score
            source['score_breakdown'] = self._get_score_breakdown(source)
            scored_sources.append(source)
        
        # Sort by comprehensive score
        scored_sources.sort(key=lambda x: x.get('credibility_score', 0), reverse=True)
        return scored_sources
    
    def _calculate_comprehensive_score(self, source):
        """Calculate comprehensive credibility score using multiple dimensions"""
        # Extract components
        authority_score = self._calculate_authority_score(source)
        citation_density = self._calculate_citation_density(source)
        recency_score = self._calculate_recency_score(source)
        writing_quality = self._calculate_writing_quality(source)
        
        # Weighted final score
        final_score = (
            0.35 * authority_score +
            0.25 * recency_score +
            0.25 * citation_density +
            0.15 * writing_quality
        )
        
        return min(max(final_score, 0.0), 1.0)  # Clamp between 0-1
    
    def _calculate_authority_score(self, source):
        """Calculate authority score based on source type and domain"""
        source_type = source.get('source_type', 'web')
        url = source.get('url', '')
        domain = urlparse(url).netloc.lower()
        
        # Base score from source type
        type_score = self.source_weights.get(source_type, 0.5)
        
        # Domain authority bonus
        domain_bonus = 0.0
        for trusted_domain, bonus in self.trusted_domains.items():
            if trusted_domain in domain:
                domain_bonus = bonus
                break
        
        # Combine scores
        authority_score = (type_score + domain_bonus) / 2.0
        return min(authority_score, 1.0)
    
    def _calculate_citation_density(self, source):
        """Calculate citation density - how many references the document has"""
        text = source.get('text', '')
        
        # Count citation patterns
        citation_patterns = [
            r'\[\d+\]',  # [1], [2], etc.
            r'\(\w+,?\s*\d{4}\)',  # (Author, 2024)
            r'doi:\s*10\.\d+',  # DOI references
            r'https?://[^\s]+',  # URL references
            r'et\s+al\.',  # "et al." references
        ]
        
        total_citations = 0
        for pattern in citation_patterns:
            total_citations += len(re.findall(pattern, text, re.IGNORECASE))
        
        # Normalize by text length (citations per 1000 characters)
        text_length = max(len(text), 1)
        citation_density = min((total_citations / text_length) * 1000, 1.0)
        
        return citation_density
    
    def _calculate_recency_score(self, source):
        """Calculate recency score - newer content gets higher score"""
        metadata = source.get('metadata', {})
        year_str = metadata.get('year', str(datetime.now().year))
        
        try:
            source_year = int(year_str)
            current_year = datetime.now().year
            age = current_year - source_year
            
            # Exponential decay: newer = higher score
            if age <= 0:
                return 1.0
            elif age <= 2:
                return 0.9
            elif age <= 5:
                return 0.7
            elif age <= 10:
                return 0.5
            else:
                return 0.3
        except:
            return 0.5  # Default for unknown dates
    
    def _calculate_writing_quality(self, source):
        """Calculate writing quality based on structure and style"""
        text = source.get('text', '')
        title = source.get('title', '')
        
        quality_score = 0.5  # Base score
        
        # Length indicates substantial content
        if len(text) > 2000:
            quality_score += 0.2
        elif len(text) > 1000:
            quality_score += 0.1
        
        # Structured content indicators
        structure_indicators = [
            r'\n#+\s',  # Headers (markdown)
            r'\n\d+\.',  # Numbered lists
            r'\n[•\-\*]\s',  # Bullet points
            r'abstract|introduction|conclusion|methodology',  # Academic sections
        ]
        
        for pattern in structure_indicators:
            if re.search(pattern, text, re.IGNORECASE):
                quality_score += 0.05
        
        # Professional language indicators
        professional_terms = [
            'research', 'study', 'analysis', 'methodology', 'results',
            'conclusion', 'evidence', 'data', 'findings', 'investigation'
        ]
        
        professional_count = sum(1 for term in professional_terms if term in text.lower())
        quality_score += min(professional_count * 0.02, 0.2)
        
        # Title quality
        if len(title) > 10 and not any(spam in title.lower() for spam in ['click', 'amazing', 'secret']):
            quality_score += 0.1
        
        return min(quality_score, 1.0)
    
    def _get_score_breakdown(self, source):
        """Get detailed score breakdown for transparency"""
        return {
            'authority': self._calculate_authority_score(source),
            'citations': self._calculate_citation_density(source),
            'recency': self._calculate_recency_score(source),
            'writing_quality': self._calculate_writing_quality(source)
        }
    
    def detect_contradictions(self, sources_with_summaries):
        """Detect contradictions between sources"""
        contradictions = []
        
        for i, source1 in enumerate(sources_with_summaries):
            for j, source2 in enumerate(sources_with_summaries[i+1:], i+1):
                contradiction = self._compare_sources(source1, source2, i+1, j+1)
                if contradiction:
                    contradictions.append(contradiction)
        
        return contradictions
    
    def _compare_sources(self, source1, source2, idx1, idx2):
        """Compare two sources for contradictions"""
        summary1 = source1.get('summary', '')
        summary2 = source2.get('summary', '')
        
        # Simple contradiction detection (would be enhanced with NLP)
        contradiction_keywords = [
            ('better', 'worse'), ('faster', 'slower'), ('more', 'less'),
            ('superior', 'inferior'), ('effective', 'ineffective'),
            ('scalable', 'unscalable'), ('secure', 'insecure')
        ]
        
        for pos_word, neg_word in contradiction_keywords:
            if (pos_word in summary1.lower() and neg_word in summary2.lower()) or \
               (neg_word in summary1.lower() and pos_word in summary2.lower()):
                return {
                    'source1_idx': idx1,
                    'source2_idx': idx2,
                    'source1_title': source1.get('title', f'Source {idx1}'),
                    'source2_title': source2.get('title', f'Source {idx2}'),
                    'contradiction_type': f'{pos_word} vs {neg_word}',
                    'summary1_excerpt': summary1[:200] + '...',
                    'summary2_excerpt': summary2[:200] + '...'
                }
        
        return None
