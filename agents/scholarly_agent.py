import requests
from bs4 import BeautifulSoup
import google.generativeai as genai
from config import Config

class ScholarlyAgent:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'})
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    def search_papers(self, query, num_results=5):
        """Enhanced academic paper search across multiple sources"""
        results = []
        
        # Search arXiv
        arxiv_results = self._search_arxiv_enhanced(query, num_results//2)
        results.extend(arxiv_results)
        
        # Search Wikipedia for academic content
        wikipedia_results = self._search_wikipedia(query)
        results.extend(wikipedia_results)
        
        # Search IEEE and academic sources
        academic_results = self._search_academic_sources(query, num_results//2)
        results.extend(academic_results)
        
        return results[:num_results]
    
    def _search_arxiv_enhanced(self, query, num_results):
        """Enhanced arXiv search with structured paper extraction"""
        try:
            arxiv_url = f"http://export.arxiv.org/api/query?search_query=all:{query}&start=0&max_results={num_results}&sortBy=relevance&sortOrder=descending"
            response = self.session.get(arxiv_url, timeout=15)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'xml')
                results = []
                
                for entry in soup.find_all('entry'):
                    paper_data = self._extract_arxiv_paper_structure(entry)
                    if paper_data:
                        results.append(paper_data)
                
                return results
        except Exception as e:
            print(f"arXiv search failed: {str(e)}")
        return []
    
    def _extract_arxiv_paper_structure(self, entry):
        """Extract structured data from arXiv paper"""
        try:
            title = entry.find('title').get_text().strip() if entry.find('title') else ''
            summary = entry.find('summary').get_text().strip() if entry.find('summary') else ''
            link = entry.find('id').get_text().strip() if entry.find('id') else ''
            
            # Extract authors
            authors = []
            for author in entry.find_all('author'):
                name = author.find('name')
                if name:
                    authors.append(name.get_text().strip())
            
            # Extract publication date
            published = entry.find('published')
            year = "2024"
            if published:
                year = published.get_text()[:4]
            
            # Extract categories
            categories = []
            for category in entry.find_all('category'):
                term = category.get('term')
                if term:
                    categories.append(term)
            
            if len(summary) > 200:  # Ensure substantial content
                # Use AI to extract structured components
                structured_content = self._extract_paper_components(title, summary)
                
                return {
                    "url": link,
                    "title": title,
                    "text": summary,
                    "metadata": {
                        "author": ", ".join(authors[:3]) if authors else "arXiv Authors",
                        "year": year,
                        "domain": "arxiv.org",
                        "categories": categories,
                        "paper_structure": structured_content
                    },
                    "source_type": "arxiv"
                }
        except:
            pass
        return None
    
    def _extract_paper_components(self, title, abstract):
        """Extract structured components from academic paper"""
        try:
            prompt = f"""Extract structured components from this academic paper:

Title: {title}
Abstract: {abstract}

Extract and format:
1. Main Research Question
2. Methodology (if mentioned)
3. Key Results/Findings
4. Conclusion/Implications
5. Dataset/Experimental Setup (if mentioned)

Format as JSON-like structure:"""
            
            response = self.model.generate_content(prompt)
            if response.text:
                return {
                    "abstract_analysis": response.text[:500],
                    "research_type": "academic_paper",
                    "has_methodology": "method" in abstract.lower(),
                    "has_results": any(word in abstract.lower() for word in ["result", "finding", "conclusion"]),
                    "has_dataset": any(word in abstract.lower() for word in ["dataset", "data", "experiment"])
                }
        except:
            pass
        
        return {
            "abstract_analysis": "Structured analysis not available",
            "research_type": "academic_paper",
            "has_methodology": False,
            "has_results": False,
            "has_dataset": False
        }
    
    def _search_wikipedia(self, query):
        """Enhanced Wikipedia search with academic focus"""
        try:
            search_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{query.replace(' ', '_')}"
            response = self.session.get(search_url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                extract = data.get('extract', '')
                
                if len(extract) > 300:  # Ensure substantial content
                    return [{
                        "url": data.get('content_urls', {}).get('desktop', {}).get('page', ''),
                        "title": data.get('title', ''),
                        "text": extract,
                        "metadata": {
                            "author": "Wikipedia Contributors",
                            "year": "2024",
                            "domain": "wikipedia.org",
                            "page_id": data.get('pageid', ''),
                            "last_modified": data.get('timestamp', '')
                        },
                        "source_type": "wikipedia"
                    }]
        except:
            pass
        return []
    
    def _search_academic_sources(self, query, num_results):
        """Search for academic and educational sources"""
        try:
            # Search for academic domains
            academic_query = f"{query} site:edu OR site:ieee.org OR site:acm.org OR site:springer.com"
            url = f"https://html.duckduckgo.com/html/?q={academic_query}"
            response = self.session.get(url, timeout=15)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            results = []
            for result in soup.find_all('a', class_='result__a')[:num_results]:
                href = result.get('href')
                title = result.get_text().strip()
                
                if href and self._is_academic_source(href):
                    text, metadata = self._extract_academic_content(href)
                    if text and len(text) > 300:
                        results.append({
                            "url": href,
                            "title": title,
                            "text": text,
                            "metadata": metadata,
                            "source_type": "academic"
                        })
            
            return results
        except:
            return []
    
    def _is_academic_source(self, url):
        """Check if URL is from academic source"""
        academic_domains = ['.edu', 'ieee.org', 'acm.org', 'springer.com', 'nature.com', 'science.org']
        return any(domain in url.lower() for domain in academic_domains)
    
    def _extract_academic_content(self, url):
        """Extract content from academic sources with metadata"""
        try:
            response = self.session.get(url, timeout=15)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Remove non-content elements
            for tag in soup(['script', 'style', 'nav', 'header', 'footer']):
                tag.decompose()
            
            # Extract main content
            content_selectors = ['main', 'article', '.content', '.main-content', '.paper-content']
            text = ""
            
            for selector in content_selectors:
                content_area = soup.select_one(selector)
                if content_area:
                    text = content_area.get_text()
                    break
            
            if not text:
                text = soup.get_text()
            
            # Clean text
            text = ' '.join(text.split())  # Normalize whitespace
            
            # Extract metadata
            from urllib.parse import urlparse
            domain = urlparse(url).netloc
            
            metadata = {
                "author": self._extract_author_from_page(soup),
                "year": self._extract_year_from_page(soup),
                "domain": domain,
                "content_type": "academic_source"
            }
            
            return text[:8000], metadata  # Limit content length
            
        except:
            return "", {}
    
    def _extract_author_from_page(self, soup):
        """Extract author information from academic page"""
        author_selectors = [
            'meta[name="author"]',
            'meta[name="citation_author"]',
            '.author',
            '.authors',
            '[class*="author"]'
        ]
        
        for selector in author_selectors:
            element = soup.select_one(selector)
            if element:
                if element.name == 'meta':
                    author = element.get('content', '').strip()
                else:
                    author = element.get_text().strip()
                
                if author and len(author) < 100:
                    return author
        
        return "Academic Authors"
    
    def _extract_year_from_page(self, soup):
        """Extract publication year from academic page"""
        year_selectors = [
            'meta[name="citation_publication_date"]',
            'meta[name="citation_date"]',
            'meta[property="article:published_time"]',
            '.publication-date',
            '.date'
        ]
        
        for selector in year_selectors:
            element = soup.select_one(selector)
            if element:
                if element.name == 'meta':
                    date_text = element.get('content', '')
                else:
                    date_text = element.get_text()
                
                # Extract year
                import re
                year_match = re.search(r'20\d{2}', date_text)
                if year_match:
                    return year_match.group()
        
        return "2024"
