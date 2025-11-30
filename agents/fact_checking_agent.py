import google.generativeai as genai
from config import Config
import re
from datetime import datetime

class FactCheckingAgent:
    def __init__(self):
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    def validate_statements(self, summaries, sources_data):
        """Validate key statements from summaries"""
        validation_results = []
        
        for i, (summary, source) in enumerate(zip(summaries, sources_data), 1):
            # Extract key claims from summary
            claims = self._extract_claims(summary)
            
            # Validate each claim
            claim_validations = []
            for claim in claims:
                validation = self._validate_claim(claim, source)
                claim_validations.append(validation)
            
            validation_results.append({
                "source_index": i,
                "source_url": source.get('url', ''),
                "source_title": source.get('title', ''),
                "claims": claim_validations,
                "overall_reliability": self._calculate_reliability(claim_validations),
                "date_check": self._check_date_relevance(source)
            })
        
        return validation_results
    
    def _extract_claims(self, summary):
        """Extract verifiable claims from summary"""
        prompt = f"""Extract 3-5 specific, factual claims from this summary that can be fact-checked:

{summary}

List only concrete, verifiable statements (not opinions or general descriptions):"""
        
        try:
            response = self.model.generate_content(prompt)
            if response.text:
                # Split into individual claims
                claims = [claim.strip() for claim in response.text.split('\n') if claim.strip() and len(claim.strip()) > 20]
                return claims[:5]  # Limit to 5 claims
            return []
        except:
            return []
    
    def _validate_claim(self, claim, source):
        """Validate individual claim"""
        # Check for potential red flags
        red_flags = self._check_red_flags(claim)
        
        # Assess claim credibility based on source
        source_credibility = source.get('credibility_score', 0.5)
        
        # Use AI to assess claim plausibility
        plausibility = self._assess_plausibility(claim)
        
        return {
            "claim": claim,
            "red_flags": red_flags,
            "source_credibility": source_credibility,
            "plausibility_score": plausibility,
            "validation_status": self._determine_status(red_flags, source_credibility, plausibility)
        }
    
    def _check_red_flags(self, claim):
        """Check for common misinformation patterns"""
        red_flags = []
        
        # Absolute statements
        if any(word in claim.lower() for word in ['always', 'never', 'all', 'none', 'every', 'completely']):
            red_flags.append("Absolute statement - may be oversimplified")
        
        # Unsupported superlatives
        if any(word in claim.lower() for word in ['best', 'worst', 'most', 'least', 'fastest', 'slowest']):
            red_flags.append("Superlative claim - requires verification")
        
        # Vague timeframes
        if any(phrase in claim.lower() for phrase in ['recently', 'soon', 'in the future', 'lately']):
            red_flags.append("Vague timeframe - needs specific dates")
        
        # Unattributed statistics
        if re.search(r'\d+%|\d+\s*(percent|times|fold)', claim) and 'study' not in claim.lower():
            red_flags.append("Unattributed statistic - source needed")
        
        return red_flags
    
    def _assess_plausibility(self, claim):
        """Use AI to assess claim plausibility"""
        prompt = f"""Assess the plausibility of this claim on a scale of 0.0 to 1.0:

Claim: {claim}

Consider:
- Scientific consensus
- Logical consistency
- Known facts
- Potential for verification

Return only a number between 0.0 and 1.0:"""
        
        try:
            response = self.model.generate_content(prompt)
            if response.text:
                # Extract number from response
                score_match = re.search(r'0\.\d+|1\.0|0\.0', response.text)
                if score_match:
                    return float(score_match.group())
            return 0.5  # Default neutral score
        except:
            return 0.5
    
    def _determine_status(self, red_flags, source_credibility, plausibility):
        """Determine overall validation status"""
        if len(red_flags) >= 3:
            return "HIGH_RISK"
        elif len(red_flags) >= 2 or source_credibility < 0.3:
            return "MODERATE_RISK"
        elif source_credibility >= 0.7 and plausibility >= 0.7:
            return "VERIFIED"
        elif source_credibility >= 0.5 and plausibility >= 0.5:
            return "LIKELY_ACCURATE"
        else:
            return "NEEDS_VERIFICATION"
    
    def _calculate_reliability(self, claim_validations):
        """Calculate overall source reliability"""
        if not claim_validations:
            return 0.5
        
        status_scores = {
            "VERIFIED": 1.0,
            "LIKELY_ACCURATE": 0.8,
            "NEEDS_VERIFICATION": 0.5,
            "MODERATE_RISK": 0.3,
            "HIGH_RISK": 0.1
        }
        
        total_score = sum(status_scores.get(claim['validation_status'], 0.5) for claim in claim_validations)
        return total_score / len(claim_validations)
    
    def _check_date_relevance(self, source):
        """Check if source information is current"""
        metadata = source.get('metadata', {})
        year = metadata.get('year', '2024')
        
        try:
            source_year = int(year)
            current_year = datetime.now().year
            age = current_year - source_year
            
            if age <= 1:
                return "CURRENT"
            elif age <= 3:
                return "RECENT"
            elif age <= 5:
                return "SOMEWHAT_DATED"
            else:
                return "OUTDATED"
        except:
            return "UNKNOWN_DATE"
    
    def generate_fact_check_report(self, validation_results):
        """Generate comprehensive fact-check report"""
        total_sources = len(validation_results)
        high_risk_count = sum(1 for result in validation_results 
                             if any(claim['validation_status'] == 'HIGH_RISK' 
                                   for claim in result['claims']))
        
        verified_count = sum(1 for result in validation_results 
                           if result['overall_reliability'] >= 0.7)
        
        report = f"""
# Fact-Check Analysis Report

## Summary
- **Total Sources Analyzed**: {total_sources}
- **High Reliability Sources**: {verified_count}
- **Sources with Risk Flags**: {high_risk_count}
- **Overall Reliability**: {(verified_count/total_sources)*100:.1f}%

## Detailed Analysis
"""
        
        for result in validation_results:
            report += f"""
### Source {result['source_index']}: {result['source_title'][:50]}...
- **URL**: {result['source_url']}
- **Overall Reliability**: {result['overall_reliability']:.2f}
- **Date Status**: {result['date_check']}
- **Claims Analyzed**: {len(result['claims'])}

"""
            
            for claim in result['claims']:
                status_emoji = {
                    "VERIFIED": "✅",
                    "LIKELY_ACCURATE": "✅",
                    "NEEDS_VERIFICATION": "⚠️",
                    "MODERATE_RISK": "⚠️",
                    "HIGH_RISK": "❌"
                }.get(claim['validation_status'], "❓")
                
                report += f"- {status_emoji} {claim['claim'][:100]}...\n"
                if claim['red_flags']:
                    report += f"  - Flags: {', '.join(claim['red_flags'])}\n"
        
        return report
