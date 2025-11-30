class CitationFormatter:
    def format_apa(self, metadata):
        author = metadata.get('author', 'Unknown')
        year = metadata.get('year', 'n.d.')
        title = metadata.get('title', 'Untitled')
        url = metadata.get('url', '')
        
        return f"{author}. ({year}). {title}. Retrieved from {url}"
    
    def format_mla(self, metadata):
        author = metadata.get('author', 'Unknown')
        title = metadata.get('title', 'Untitled')
        domain = metadata.get('domain', 'Web')
        year = metadata.get('year', 'n.d.')
        url = metadata.get('url', '')
        
        return f'{author}. "{title}." {domain}, {year}, {url}.'
    
    def format_bibtex(self, metadata):
        key = metadata.get('domain', 'source').replace('.', '')
        author = metadata.get('author', 'Unknown')
        title = metadata.get('title', 'Untitled')
        year = metadata.get('year', 'n.d.')
        url = metadata.get('url', '')
        
        return f"""@misc{{{key}{year},
    author = {{{author}}},
    title = {{{title}}},
    year = {{{year}}},
    url = {{{url}}}
}}"""
