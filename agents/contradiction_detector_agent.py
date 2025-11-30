import re
from typing import Dict, List, Tuple
from difflib import SequenceMatcher
import google.generativeai as genai
from config import GOOGLE_API_KEY

class ContradictionDetectorAgent:
    def __init__(self):
        genai.configure(api_key=GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-pro')
        self.claim_patterns = [
            r'(\w+(?:\s+\w+)*)\s+(is|are|has|have|will|can|cannot|shows|demonstrates|proves)\s+([^.!?]+)',
            r'(According to|Research shows|Studies indicate|Evidence suggests)\s+([^.!?]+)',
            r'(\d+%|\d+\.\d+%)\s+of\s+([^.!?]+)'
        ]
    
    def extract_claims(self, text: str, source_info: Dict) -> List[Dict]:
        """Extract factual claims from text"""
        claims = []
        sentences = re.split(r'[.!?]+', text)
        
        for i, sentence in enumerate(sentences):
            sentence = sentence.strip()
            if len(sentence) < 20:
                continue
                
            # Check for claim patterns
            for pattern in self.claim_patterns:
                matches = re.findall(pattern, sentence, re.IGNORECASE)
                if matches:
                    claims.append({
                        'claim_id': f"{source_info.get('url', 'unknown')}_{i}",
                        'text': sentence,
                        'source': source_info,
                        'confidence': self._calculate_claim_confidence(sentence),
                        'type': self._classify_claim_type(sentence)
                    })
        
        return claims[:15]  # Top 15 claims per source
    
    def detect_contradictions(self, all_claims: List[Dict]) -> List[Dict]:
        """Detect contradictions between claims from different sources"""
        contradictions = []
        
        for i, claim1 in enumerate(all_claims):
            for j, claim2 in enumerate(all_claims[i+1:], i+1):
                if claim1['source'].get('url') == claim2['source'].get('url'):
                    continue  # Skip same source
                
                similarity = self._semantic_similarity(claim1['text'], claim2['text'])
                
                if similarity > 0.6:  # Similar topics
                    contradiction_score = self._detect_contradiction_ai(claim1['text'], claim2['text'])
                    
                    if contradiction_score > 0.7:
                        contradictions.append({
                            'claim1': claim1,
                            'claim2': claim2,
                            'contradiction_score': contradiction_score,
                            'resolution': self._resolve_contradiction(claim1, claim2)
                        })
        
        return contradictions
    
    def _semantic_similarity(self, text1: str, text2: str) -> float:
        """Calculate semantic similarity between two texts"""
        return SequenceMatcher(None, text1.lower(), text2.lower()).ratio()
    
    def _detect_contradiction_ai(self, claim1: str, claim2: str) -> float:
        """Use AI to detect contradiction between claims"""
        try:
            prompt = f"""
            Analyze these two claims for contradictions. Return only a number 0.0-1.0:
            
            Claim 1: {claim1}
            Claim 2: {claim2}
            
            Score: 0.0 = No contradiction, 1.0 = Direct contradiction
            """
            
            response = self.model.generate_content(prompt)
            score_text = response.text.strip()
            
            # Extract number from response
            score_match = re.search(r'(\d+\.?\d*)', score_text)
            return float(score_match.group(1)) if score_match else 0.0
            
        except:
            return 0.0
    
    def _calculate_claim_confidence(self, claim: str) -> float:
        """Calculate confidence score for a claim"""
        confidence_indicators = {
            'high': ['proven', 'demonstrated', 'confirmed', 'established', 'verified'],
            'medium': ['suggests', 'indicates', 'shows', 'evidence', 'research'],
            'low': ['might', 'could', 'possibly', 'perhaps', 'may']
        }
        
        claim_lower = claim.lower()
        if any(word in claim_lower for word in confidence_indicators['high']):
            return 0.9
        elif any(word in claim_lower for word in confidence_indicators['medium']):
            return 0.7
        elif any(word in claim_lower for word in confidence_indicators['low']):
            return 0.4
        return 0.6
    
    def _classify_claim_type(self, claim: str) -> str:
        """Classify the type of claim"""
        claim_lower = claim.lower()
        if any(word in claim_lower for word in ['experiment', 'test', 'study']):
            return 'experimental'
        elif any(word in claim_lower for word in ['theory', 'model', 'hypothesis']):
            return 'theoretical'
        elif re.search(r'\d+%|\d+\.\d+', claim):
            return 'statistical'
        return 'general'
    
    def _resolve_contradiction(self, claim1: Dict, claim2: Dict) -> Dict:
        """Resolve contradiction based on source credibility"""
        source1_score = claim1['source'].get('credibility_score', 0.5)
        source2_score = claim2['source'].get('credibility_score', 0.5)
        
        if source1_score > source2_score:
            preferred = claim1
            reason = f"Higher source credibility ({source1_score:.2f} vs {source2_score:.2f})"
        elif source2_score > source1_score:
            preferred = claim2
            reason = f"Higher source credibility ({source2_score:.2f} vs {source1_score:.2f})"
        else:
            # Use claim confidence as tiebreaker
            if claim1['confidence'] > claim2['confidence']:
                preferred = claim1
                reason = f"Higher claim confidence ({claim1['confidence']:.2f})"
            else:
                preferred = claim2
                reason = f"Higher claim confidence ({claim2['confidence']:.2f})"
        
        return {
            'preferred_claim': preferred,
            'resolution_reason': reason,
            'recommendation': 'Further verification needed for conflicting claims'
        }
