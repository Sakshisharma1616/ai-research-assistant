import requests
from bs4 import BeautifulSoup
import re
from concurrent.futures import ThreadPoolExecutor
import time

class ResearchAgent:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'})
        self.min_text_length = 500  # Increased minimum content threshold
    
    def search(self, query, num_results=10):
        """Enhanced search with multiple sources and parallel processing"""
        all_results = []
        
        # Parallel search across different sources
        with ThreadPoolExecutor(max_workers=3) as executor:
            futures = [
                executor.submit(self._search_duckduckgo, query, num_results//2),
                executor.submit(self._search_wikipedia, query),
                executor.submit(self._search_arxiv, query, 2)
            ]
            
            for future in futures:
                try:
                    results = future.result(timeout=30)
                    all_results.extend(results)
                except:
                    continue
        
        # Remove duplicates and validate content
        unique_results = self._remove_duplicates(all_results)
        validated_results = self._validate_content(unique_results)
        
        return validated_results[:num_results]
    
    def _search_duckduckgo(self, query, num_results):
        """Enhanced DuckDuckGo search"""
        try:
            url = f"https://html.duckduckgo.com/html/?q={query}"
            response = self.session.get(url, timeout=15)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            results = []
            for result in soup.find_all('a', class_='result__a')[:num_results]:
                href = result.get('href')
                title = result.get_text().strip()
                if href and self._is_valid_url(href):
                    text, metadata = self.extract_data_with_metadata(href)
                    if text and len(text) > self.min_text_length:
                        results.append({
                            "url": href, 
                            "title": title, 
                            "text": text,
                            "metadata": metadata,
                            "source_type": "web"
                        })
            return results
        except:
            return []
    
    def _search_wikipedia(self, query):
        """Search Wikipedia API"""
        try:
            # Search for articles
            search_url = f"https://en.wikipedia.org/api/rest_v1/page/search/{query}"
            response = self.session.get(search_url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                results = []
                
                for page in data.get('pages', [])[:3]:
                    title = page.get('title', '')
                    page_url = f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}"
                    
                    # Get full content
                    content_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{title.replace(' ', '_')}"
                    content_response = self.session.get(content_url, timeout=10)
                    
                    if content_response.status_code == 200:
                        content_data = content_response.json()
                        text = content_data.get('extract', '')
                        
                        if len(text) > self.min_text_length:
                            results.append({
                                "url": page_url,
                                "title": title,
                                "text": text,
                                "metadata": {
                                    "author": "Wikipedia Contributors",
                                    "year": "2024",
                                    "domain": "wikipedia.org"
                                },
                                "source_type": "wikipedia"
                            })
                
                return results
        except:
            pass
        return []
    
    def _search_arxiv(self, query, num_results):
        """Search arXiv for scientific papers"""
        try:
            arxiv_url = f"http://export.arxiv.org/api/query?search_query=all:{query}&start=0&max_results={num_results}"
            response = self.session.get(arxiv_url, timeout=15)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'xml')
                results = []
                
                for entry in soup.find_all('entry'):
                    title = entry.find('title').get_text().strip() if entry.find('title') else ''
                    summary = entry.find('summary').get_text().strip() if entry.find('summary') else ''
                    link = entry.find('id').get_text().strip() if entry.find('id') else ''
                    
                    # Extract author
                    authors = []
                    for author in entry.find_all('author'):
                        name = author.find('name')
                        if name:
                            authors.append(name.get_text().strip())
                    
                    # Extract year from published date
                    published = entry.find('published')
                    year = "2024"
                    if published:
                        year = published.get_text()[:4]
                    
                    if len(summary) > self.min_text_length:
                        results.append({
                            "url": link,
                            "title": title,
                            "text": summary,
                            "metadata": {
                                "author": ", ".join(authors[:3]) if authors else "arXiv Authors",
                                "year": year,
                                "domain": "arxiv.org"
                            },
                            "source_type": "arxiv"
                        })
                
                return results
        except:
            pass
        return []
    
    def extract_data_with_metadata(self, url):
        """Extract full page content with comprehensive cleaning"""
        try:
            response = self.session.get(url, timeout=15)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract metadata first
            metadata = self._extract_metadata(soup, url)
            
            # Remove all non-content elements
            for tag in soup(['script', 'style', 'nav', 'header', 'footer', 'aside', 
                           'advertisement', 'ads', 'menu', 'sidebar', 'popup']):
                tag.decompose()
            
            # Remove common navigation and UI elements
            for class_name in ['nav', 'navigation', 'menu', 'sidebar', 'footer', 
                             'header', 'ads', 'advertisement', 'popup', 'modal']:
                for element in soup.find_all(class_=lambda x: x and class_name in x.lower()):
                    element.decompose()
            
            # Extract main content areas first
            main_content = ""
            content_selectors = [
                'main', 'article', '[role="main"]', '.content', '.main-content',
                '.article-body', '.post-content', '.entry-content', '#content'
            ]
            
            for selector in content_selectors:
                content_area = soup.select_one(selector)
                if content_area:
                    main_content = content_area.get_text()
                    break
            
            # If no main content found, use full body
            if not main_content or len(main_content) < 200:
                main_content = soup.get_text()
            
            # Enhanced text cleaning
            from utils.text_clean import TextCleaner
            cleaner = TextCleaner()
            cleaned_text = cleaner.clean(main_content)
            
            # Ensure minimum content length
            if len(cleaned_text) < 500:
                # Try to get more content by being less aggressive
                fallback_text = soup.get_text()
                cleaned_text = cleaner.clean(fallback_text)
            
            return cleaned_text[:12000], metadata  # Increased limit for full content
        except:
            return "", {}
    
    def _extract_metadata(self, soup, url):
        """Extract author, year, and domain from page"""
        from urllib.parse import urlparse
        
        domain = urlparse(url).netloc.replace('www.', '')
        
        # Try to extract author
        author = "Anonymous"
        author_selectors = [
            'meta[name="author"]',
            'meta[property="article:author"]',
            '.author',
            '.byline',
            '[class*="author"]'
        ]
        
        for selector in author_selectors:
            element = soup.select_one(selector)
            if element:
                if element.name == 'meta':
                    author = element.get('content', '').strip()
                else:
                    author = element.get_text().strip()
                if author and len(author) < 100:  # Reasonable author name length
                    break
        
        # Try to extract year
        year = "2024"  # Default to current year
        year_selectors = [
            'meta[name="date"]',
            'meta[property="article:published_time"]',
            'time[datetime]',
            '.date',
            '.published'
        ]
        
        for selector in year_selectors:
            element = soup.select_one(selector)
            if element:
                date_text = ""
                if element.name == 'meta':
                    date_text = element.get('content', '')
                elif element.name == 'time':
                    date_text = element.get('datetime', '') or element.get_text()
                else:
                    date_text = element.get_text()
                
                # Extract year from date
                year_match = re.search(r'20\d{2}', date_text)
                if year_match:
                    year = year_match.group()
                    break
        
        return {
            "author": author if author != "Anonymous" else domain,
            "year": year,
            "domain": domain
        }
    
    def _remove_duplicates(self, results):
        """Remove duplicate URLs"""
        seen_urls = set()
        unique_results = []
        
        for result in results:
            url = result.get('url', '')
            if url not in seen_urls:
                seen_urls.add(url)
                unique_results.append(result)
        
        return unique_results
    
    def _validate_content(self, results):
        """Validate content meets minimum requirements"""
        validated = []
        
        for result in results:
            text = result.get('text', '')
            if len(text) >= self.min_text_length:
                validated.append(result)
        
        return validated
    
    def _is_valid_url(self, url):
        """Enhanced URL validation"""
        invalid_patterns = [
            'login', 'signup', 'ads', 'advertisement', 'cookie',
            'privacy-policy', 'terms-of-service', 'contact'
        ]
        return not any(pattern in url.lower() for pattern in invalid_patterns)
    
    def extract_data(self, url):
        """Legacy method for backward compatibility"""
        text, _ = self.extract_data_with_metadata(url)
        return text
