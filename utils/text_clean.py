import re
from bs4 import BeautifulSoup

class TextCleaner:
    def clean(self, text):
        """Comprehensive text cleaning and normalization"""
        if not text:
            return ""
        
        # Remove HTML tags
        soup = BeautifulSoup(text, 'html.parser')
        text = soup.get_text()
        
        # Remove LaTeX commands
        text = re.sub(r'\\[a-zA-Z]+\{[^}]*\}', '', text)
        text = re.sub(r'\\[a-zA-Z]+', '', text)
        
        # Remove citations and references patterns
        text = re.sub(r'\[[0-9,\s-]+\]', '', text)  # [1], [1-3], [1, 2, 3]
        text = re.sub(r'\([^)]*\d{4}[^)]*\)', '', text)  # (Author, 2024)
        
        # Remove URLs
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove special characters and symbols
        text = re.sub(r'[^\w\s.,!?;:()\-]', ' ', text)
        
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'\n+', '\n', text)
        
        # Remove excessive punctuation
        text = re.sub(r'[.]{2,}', '.', text)
        text = re.sub(r'[,]{2,}', ',', text)
        
        # Clean up common academic artifacts
        text = re.sub(r'\b(Abstract|Introduction|Conclusion|References|Bibliography)\b', '', text)
        text = re.sub(r'\b(Figure|Table|Equation)\s+\d+', '', text)
        
        return text.strip()
    
    def chunk_text(self, text, chunk_size=800):
        """Split text into manageable chunks for processing"""
        if not text:
            return []
        
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size):
            chunk = ' '.join(words[i:i + chunk_size])
            if len(chunk.strip()) > 100:  # Only include substantial chunks
                chunks.append(chunk.strip())
        
        return chunks if chunks else [text]
