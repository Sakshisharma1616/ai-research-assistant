from datetime import datetime
from urllib.parse import urlparse
from utils.citation_formatter import CitationFormatter

class ReferenceAgent:
    def __init__(self):
        self.formatter = CitationFormatter()
    
    def format_citation(self, source):
        """Enhanced citation formatting with better metadata"""
        metadata = self._extract_enhanced_metadata(source)
        return {
            'apa': self.formatter.format_apa(metadata),
            'bibtex': self.formatter.format_bibtex(metadata)
        }
    
    def _extract_enhanced_metadata(self, source):
        """Extract comprehensive metadata from source"""
        url = source.get('url', '')
        title = source.get('title', 'Untitled')
        source_metadata = source.get('metadata', {})
        
        # Use extracted metadata if available, otherwise fallback
        author = source_metadata.get('author')
        year = source_metadata.get('year')
        domain = source_metadata.get('domain')
        
        # Fallback extraction if metadata not available
        if not author or not year or not domain:
            parsed_url = urlparse(url)
            domain = domain or parsed_url.netloc.replace('www.', '')
            
            # Better author extraction
            if not author:
                if 'wikipedia' in domain:
                    author = "Wikipedia Contributors"
                elif 'arxiv' in domain:
                    author = "arXiv Authors"
                elif any(edu_domain in domain for edu_domain in ['.edu', '.org', '.gov']):
                    author = domain.split('.')[0].title()
                else:
                    author = domain.split('.')[0].title()
            
            # Better year extraction
            if not year:
                year = str(datetime.now().year)
        
        # Clean up author name
        if author and len(author) > 50:  # Too long, likely not a real author
            author = domain.split('.')[0].title()
        
        return {
            'title': title,
            'author': author,
            'year': year,
            'url': url,
            'domain': domain,
            'source_type': source.get('source_type', 'web')
        }
    
    def format_citations_batch(self, sources):
        """Format multiple citations efficiently"""
        citations = []
        for source in sources:
            citation = self.format_citation(source)
            citations.append(citation)
        return citations
