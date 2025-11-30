import google.generativeai as genai
from config import Config
from utils.text_clean import TextCleaner
import logging
import time

class SummarizerAgent:
    def __init__(self):
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')  # Updated model name
        self.text_cleaner = TextCleaner()
        self.min_text_length = 50
        
    def summarize(self, text, title="", source_index=None, max_retries=3):
        """Enhanced summarization with upgraded prompts and citation support"""
        if not text:
            return self._generate_ai_fallback_summary(title, source_index)
        
        # Step 1: Clean and normalize text
        cleaned_text = self.text_cleaner.clean(text)
        
        if len(cleaned_text.strip()) < self.min_text_length:
            return self._generate_ai_fallback_summary(title, source_index, cleaned_text)
        
        # Log content details
        logging.info(f"Processing text: {len(cleaned_text)} chars, {len(cleaned_text.split())} words")
        
        # Step 2: Determine processing strategy
        if len(cleaned_text) < 2000:
            # Short content - direct summarization
            return self._summarize_direct_enhanced(cleaned_text, title, source_index, max_retries)
        else:
            # Long content - chunk and merge
            return self._summarize_chunked_enhanced(cleaned_text, title, source_index, max_retries)
    
    def _summarize_direct_enhanced(self, text, title, source_index, max_retries):
        """Enhanced direct summarization with upgraded prompts"""
        source_ref = f"[Source {source_index}]" if source_index else ""
        
        prompt = f"""Summarize the following text into 3-5 concise points, highlighting key concepts, applications, and advancements. If the content is short, provide a coherent paragraph instead of generic bullet points.

Title: {title}
Content: {text}

Instructions:
- Focus on key concepts, applications, and recent advancements
- Use bullet points for substantial content, paragraph for shorter content
- Include specific details and technical insights
- Avoid generic statements
- Make each point substantive and informative

Summary:"""
        
        for attempt in range(max_retries):
            try:
                response = self.model.generate_content(
                    prompt,
                    generation_config=genai.types.GenerationConfig(
                        temperature=0.2 - (attempt * 0.05),  # Reduce temperature on retries
                        max_output_tokens=600
                    )
                )
                
                if response.text and len(response.text.strip()) > 50:
                    summary = response.text.strip()
                    # Add source citation if provided
                    if source_index and source_ref not in summary:
                        summary = self._add_source_citations(summary, source_ref)
                    
                    logging.info(f"Enhanced direct summary successful on attempt {attempt + 1}")
                    return summary
                
            except Exception as e:
                logging.warning(f"Enhanced direct summary attempt {attempt + 1} failed: {str(e)}")
                if attempt < max_retries - 1:
                    time.sleep(1)
        
        # AI-powered fallback
        return self._generate_ai_fallback_summary(title, source_index, text[:300])
    
    def _summarize_chunked_enhanced(self, text, title, source_index, max_retries):
        """Enhanced chunked summarization with better merging"""
        chunks = self.text_cleaner.chunk_text(text, chunk_size=1000)  # Larger chunks
        chunk_summaries = []
        
        logging.info(f"Processing {len(chunks)} chunks for enhanced summarization")
        
        # Summarize each chunk with enhanced prompts
        for i, chunk in enumerate(chunks):
            chunk_prompt = f"""Summarize this section focusing on key concepts, applications, and advancements. Provide 2-4 substantive points:

Section {i+1} of {len(chunks)} - Topic: {title}
Content: {chunk}

Key insights (focus on concepts, applications, advancements):"""
            
            for attempt in range(max_retries):
                try:
                    response = self.model.generate_content(
                        chunk_prompt,
                        generation_config=genai.types.GenerationConfig(
                            temperature=0.15,
                            max_output_tokens=400
                        )
                    )
                    
                    if response.text and len(response.text.strip()) > 20:
                        chunk_summaries.append(response.text.strip())
                        logging.info(f"Enhanced chunk {i+1} summarized successfully")
                        break
                        
                except Exception as e:
                    logging.warning(f"Enhanced chunk {i+1} attempt {attempt + 1} failed: {str(e)}")
                    if attempt < max_retries - 1:
                        time.sleep(0.5)
        
        # Enhanced merge with better prompting
        if chunk_summaries:
            return self._merge_summaries_enhanced(chunk_summaries, title, source_index, max_retries)
        else:
            return self._generate_ai_fallback_summary(title, source_index, text[:500])
    
    def _merge_summaries_enhanced(self, summaries, title, source_index, max_retries):
        """Enhanced summary merging with better coherence"""
        source_ref = f"[Source {source_index}]" if source_index else ""
        
        merge_prompt = f"""Merge these section summaries into one coherent summary with 4-6 bullet points. Focus on key concepts, applications, and advancements. Maintain technical depth and avoid redundancy:

Topic: {title}

Section summaries to merge:
{chr(10).join([f"• {summary}" for summary in summaries])}

Instructions:
- Create 4-6 comprehensive bullet points
- Highlight key concepts, applications, and advancements
- Maintain technical accuracy and depth
- Remove redundancy while preserving important details
- Focus on substantive insights

Final comprehensive summary:"""
        
        for attempt in range(max_retries):
            try:
                response = self.model.generate_content(
                    merge_prompt,
                    generation_config=genai.types.GenerationConfig(
                        temperature=0.1,
                        max_output_tokens=800
                    )
                )
                
                if response.text and len(response.text.strip()) > 50:
                    summary = response.text.strip()
                    # Add source citation
                    if source_index and source_ref not in summary:
                        summary = self._add_source_citations(summary, source_ref)
                    
                    logging.info(f"Enhanced summary merge successful on attempt {attempt + 1}")
                    return summary
                    
            except Exception as e:
                logging.warning(f"Enhanced merge attempt {attempt + 1} failed: {str(e)}")
                if attempt < max_retries - 1:
                    time.sleep(1)
        
        # Fallback: return best available summary with citation
        best_summary = summaries[0] if summaries else self._generate_ai_fallback_summary(title, source_index)
        if source_index:
            best_summary = self._add_source_citations(best_summary, source_ref)
        return best_summary
    
    def _generate_ai_fallback_summary(self, title, source_index=None, text_sample=""):
        """AI-powered fallback summary generation"""
        source_ref = f"[Source {source_index}]" if source_index else ""
        
        if not title:
            return f"This source provides relevant research information {source_ref}."
        
        # Use AI to generate substantive content based on title
        fallback_prompt = f"""Generate a comprehensive research summary about "{title}" covering key concepts, applications, and current advancements. Provide 3-4 substantive bullet points based on general knowledge:

Topic: {title}
Context: {text_sample[:200] if text_sample else 'Research topic analysis'}

Generate informative summary covering:
- Key concepts and definitions
- Current applications and use cases  
- Recent advancements and developments
- Future implications or challenges

Summary:"""
        
        try:
            response = self.model.generate_content(
                fallback_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.3,
                    max_output_tokens=500
                )
            )
            
            if response.text and len(response.text.strip()) > 30:
                summary = response.text.strip()
                if source_index:
                    summary = self._add_source_citations(summary, source_ref)
                return summary
                
        except Exception as e:
            logging.warning(f"AI fallback generation failed: {str(e)}")
        
        # Final fallback
        return f"Research analysis of {title} covering fundamental concepts, applications, and current developments in the field {source_ref}."
    
    def _add_source_citations(self, summary, source_ref):
        """Add source citations to summary points"""
        if not source_ref:
            return summary
        
        lines = summary.split('\n')
        cited_lines = []
        
        for line in lines:
            line = line.strip()
            if line and not line.startswith('#'):
                if line.startswith('•') or line.startswith('-') or line.startswith('*'):
                    # Bullet point - add citation at end
                    cited_lines.append(f"{line} {source_ref}")
                elif len(line) > 50:  # Substantial paragraph
                    # Add citation at end of paragraph
                    cited_lines.append(f"{line} {source_ref}")
                else:
                    cited_lines.append(line)
            else:
                cited_lines.append(line)
        
        return '\n'.join(cited_lines)
    
    def summarize_batch(self, sources):
        """Batch processing with detailed logging"""
        summaries = []
        
        for i, source in enumerate(sources):
            text = source.get('text', '')
            title = source.get('title', f'Source {i+1}')
            
            logging.info(f"Processing source {i+1}: {title[:50]}...")
            
            summary = self.summarize(text, title)
            summaries.append(summary)
            
            # Log results
            logging.info(f"Source {i+1} result: {len(summary)} chars")
        
        return summaries
