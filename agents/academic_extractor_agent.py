import fitz  # PyMuPDF
import re
from typing import Dict, List, Tuple
import requests
from urllib.parse import urlparse
import logging

class AcademicExtractorAgent:
    def __init__(self):
        self.methodology_keywords = ['method', 'approach', 'technique', 'algorithm', 'procedure', 'protocol', 'methodology']
        self.results_keywords = ['result', 'finding', 'outcome', 'conclusion', 'evidence', 'data', 'analysis']
        self.experiment_keywords = ['experiment', 'test', 'trial', 'study', 'evaluation', 'measurement']
    
    def extract_pdf_content(self, pdf_path_or_url: str) -> Dict:
        """Extract clean, structured content from PDF"""
        try:
            # Open PDF
            if pdf_path_or_url.startswith('http'):
                response = requests.get(pdf_path_or_url, timeout=30)
                pdf_doc = fitz.open(stream=response.content, filetype="pdf")
            else:
                pdf_doc = fitz.open(pdf_path_or_url)
            
            content = {
                'text': '',
                'clean_text': '',
                'sections': {},
                'equations': [],
                'tables': [],
                'figures': [],
                'methodology': [],
                'results': [],
                'experiments': [],
                'citations': [],
                'metadata': {}
            }
            
            # Extract metadata
            content['metadata'] = self._extract_metadata(pdf_doc)
            
            # Process each page
            full_text = ""
            for page_num in range(min(pdf_doc.page_count, 20)):  # Limit to first 20 pages
                page = pdf_doc[page_num]
                
                # Get text with better formatting
                text_dict = page.get_text("dict")
                page_text = self._extract_clean_text_from_dict(text_dict)
                
                full_text += page_text + "\n\n"
            
            # Clean and structure the text
            content['text'] = full_text
            content['clean_text'] = self._clean_text(full_text)
            
            # Extract structured content
            content['sections'] = self._extract_sections(content['clean_text'])
            content['equations'] = self._extract_equations(content['clean_text'])
            content['tables'] = self._extract_tables(content['clean_text'])
            content['figures'] = self._extract_figures(content['clean_text'])
            content['citations'] = self._extract_citations(content['clean_text'])
            
            # Classify content by importance
            content['methodology'] = self._extract_by_keywords(content['clean_text'], self.methodology_keywords)
            content['results'] = self._extract_by_keywords(content['clean_text'], self.results_keywords)
            content['experiments'] = self._extract_by_keywords(content['clean_text'], self.experiment_keywords)
            
            pdf_doc.close()
            
            # Return structured, clean content
            return {
                'text': content['clean_text'],  # Use clean text as main content
                'sections': content['sections'],
                'equations': content['equations'],
                'tables': content['tables'],
                'figures': content['figures'],
                'methodology': content['methodology'],
                'results': content['results'],
                'experiments': content['experiments'],
                'citations': content['citations'],
                'metadata': content['metadata'],
                'word_count': len(content['clean_text'].split()),
                'page_count': pdf_doc.page_count
            }
            
        except Exception as e:
            logging.error(f"PDF extraction failed: {str(e)}")
            return {'error': f"PDF extraction failed: {str(e)}"}
    
    def _extract_metadata(self, pdf_doc) -> Dict:
        """Extract PDF metadata"""
        try:
            metadata = pdf_doc.metadata
            return {
                'title': metadata.get('title', ''),
                'author': metadata.get('author', ''),
                'subject': metadata.get('subject', ''),
                'creator': metadata.get('creator', ''),
                'producer': metadata.get('producer', ''),
                'creation_date': metadata.get('creationDate', ''),
                'modification_date': metadata.get('modDate', '')
            }
        except:
            return {}
    
    def _extract_clean_text_from_dict(self, text_dict) -> str:
        """Extract clean text from PyMuPDF text dictionary"""
        text_content = []
        
        try:
            for block in text_dict.get("blocks", []):
                if "lines" in block:  # Text block
                    block_text = []
                    for line in block["lines"]:
                        line_text = []
                        for span in line["spans"]:
                            text = span.get("text", "").strip()
                            if text:
                                line_text.append(text)
                        
                        if line_text:
                            block_text.append(" ".join(line_text))
                    
                    if block_text:
                        text_content.append(" ".join(block_text))
        
        except Exception as e:
            # Fallback to simple text extraction
            return ""
        
        return "\n".join(text_content)
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize extracted text"""
        if not text:
            return ""
        
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove page numbers and headers/footers patterns
        text = re.sub(r'\n\d+\n', '\n', text)
        text = re.sub(r'\n[A-Z\s]{2,20}\n', '\n', text)
        
        # Fix common OCR issues
        text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)  # Add space between words
        text = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', text)  # Fix hyphenated words
        
        # Remove URLs and email addresses for cleaner text
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        text = re.sub(r'\S+@\S+\.\S+', '', text)
        
        # Remove excessive punctuation
        text = re.sub(r'[.]{3,}', '...', text)
        text = re.sub(r'[-]{3,}', '---', text)
        
        # Normalize line breaks
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        # Remove very short lines (likely artifacts)
        lines = text.split('\n')
        cleaned_lines = []
        for line in lines:
            line = line.strip()
            if len(line) > 3 and not re.match(r'^[\d\s\-\.]+$', line):
                cleaned_lines.append(line)
        
        return '\n'.join(cleaned_lines)
    
    def _extract_sections(self, text: str) -> Dict[str, str]:
        """Extract document sections"""
        sections = {}
        
        # Common section patterns
        section_patterns = [
            (r'abstract\s*:?\s*(.*?)(?=\n\s*(?:introduction|keywords|1\.|background))', 'abstract'),
            (r'introduction\s*:?\s*(.*?)(?=\n\s*(?:method|background|related work|2\.))', 'introduction'),
            (r'(?:method|methodology)\s*:?\s*(.*?)(?=\n\s*(?:result|experiment|discussion|3\.))', 'methodology'),
            (r'(?:result|findings)\s*:?\s*(.*?)(?=\n\s*(?:discussion|conclusion|4\.))', 'results'),
            (r'(?:discussion|analysis)\s*:?\s*(.*?)(?=\n\s*(?:conclusion|reference|5\.))', 'discussion'),
            (r'conclusion\s*:?\s*(.*?)(?=\n\s*(?:reference|acknowledgment|bibliography))', 'conclusion')
        ]
        
        text_lower = text.lower()
        
        for pattern, section_name in section_patterns:
            match = re.search(pattern, text_lower, re.DOTALL | re.IGNORECASE)
            if match:
                section_text = match.group(1).strip()
                if len(section_text) > 50:  # Only include substantial sections
                    sections[section_name] = section_text[:1000]  # Limit length
        
        return sections
    
    def _extract_equations(self, text: str) -> List[str]:
        """Extract mathematical equations and formulas"""
        equations = []
        
        # LaTeX-style equations
        latex_patterns = [
            r'\$\$([^$]+)\$\$',  # Display math
            r'\$([^$]+)\$',      # Inline math
            r'\\begin\{equation\}(.*?)\\end\{equation\}',
            r'\\begin\{align\}(.*?)\\end\{align\}',
            r'\\begin\{eqnarray\}(.*?)\\end\{eqnarray\}'
        ]
        
        for pattern in latex_patterns:
            matches = re.findall(pattern, text, re.DOTALL)
            equations.extend([eq.strip() for eq in matches if len(eq.strip()) > 3])
        
        # Mathematical expressions (simple heuristic)
        math_pattern = r'[A-Za-z]\s*[=≈≠<>≤≥]\s*[A-Za-z0-9\+\-\*/\^\(\)\s]+'
        math_matches = re.findall(math_pattern, text)
        equations.extend([eq.strip() for eq in math_matches if 5 < len(eq.strip()) < 50])
        
        return list(set(equations))[:10]  # Return unique equations, max 10
    
    def _extract_tables(self, text: str) -> List[str]:
        """Extract table captions and descriptions"""
        tables = []
        
        table_patterns = [
            r'table\s+\d+[:\.]?\s*([^.!?]*(?:[.!?]|$))',
            r'tab\.\s*\d+[:\.]?\s*([^.!?]*(?:[.!?]|$))',
            r'table\s+[ivxlc]+[:\.]?\s*([^.!?]*(?:[.!?]|$))'
        ]
        
        for pattern in table_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if len(match.strip()) > 10:
                    tables.append(match.strip())
        
        return list(set(tables))[:5]  # Max 5 tables
    
    def _extract_figures(self, text: str) -> List[str]:
        """Extract figure captions and descriptions"""
        figures = []
        
        figure_patterns = [
            r'figure\s+\d+[:\.]?\s*([^.!?]*(?:[.!?]|$))',
            r'fig\.\s*\d+[:\.]?\s*([^.!?]*(?:[.!?]|$))',
            r'figure\s+[ivxlc]+[:\.]?\s*([^.!?]*(?:[.!?]|$))'
        ]
        
        for pattern in figure_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if len(match.strip()) > 10:
                    figures.append(match.strip())
        
        return list(set(figures))[:5]  # Max 5 figures
    
    def _extract_by_keywords(self, text: str, keywords: List[str]) -> List[str]:
        """Extract sentences containing specific keywords"""
        sentences = re.split(r'[.!?]+', text)
        relevant = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) < 20:  # Skip very short sentences
                continue
                
            sentence_lower = sentence.lower()
            if any(keyword.lower() in sentence_lower for keyword in keywords):
                # Clean the sentence
                clean_sentence = re.sub(r'\s+', ' ', sentence)
                if len(clean_sentence) > 30 and len(clean_sentence) < 300:
                    relevant.append(clean_sentence)
        
        return relevant[:8]  # Top 8 most relevant sentences
    
    def _extract_citations(self, text: str) -> List[str]:
        """Extract bibliography and citations"""
        citations = []
        
        # Citation patterns
        patterns = [
            r'\[(\d+(?:,\s*\d+)*)\]',  # [1], [1,2], [1,2,3]
            r'\[(\d+\s*-\s*\d+)\]',    # [1-3]
            r'\(([A-Za-z]+(?:\s+et\s+al\.?)?,?\s*\d{4})\)',  # (Author, 2023)
            r'([A-Za-z]+\s+et\s+al\.?,?\s*\d{4})',  # Author et al. 2023
            r'\((\d{4})\)',  # (2023)
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text)
            citations.extend([match.strip() for match in matches if match.strip()])
        
        # Remove duplicates and limit
        unique_citations = list(set(citations))
        return unique_citations[:15]  # Max 15 citations
    
    def score_content_importance(self, content: Dict) -> Dict:
        """Score different sections by academic importance"""
        scores = {
            'methodology_score': len(content.get('methodology', [])) * 0.3,
            'results_score': len(content.get('results', [])) * 0.4,
            'experiments_score': len(content.get('experiments', [])) * 0.2,
            'equations_score': len(content.get('equations', [])) * 0.1,
            'sections_score': len(content.get('sections', {})) * 0.2,
            'word_count_score': min(1.0, content.get('word_count', 0) / 5000) * 0.3
        }
        
        scores['total_score'] = sum(scores.values())
        scores['quality_rating'] = 'High' if scores['total_score'] > 2.0 else 'Medium' if scores['total_score'] > 1.0 else 'Low'
        
        return scores
