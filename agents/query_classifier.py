class QueryClassifier:
    def __init__(self):
        self.categories = {
            "Science & Research": ["research", "study", "experiment", "theory", "physics", "chemistry", "biology"],
            "Technology": ["technology", "software", "hardware", "AI", "computer", "digital", "tech"],
            "Mathematics": ["math", "equation", "formula", "theorem", "calculation", "statistics"],
            "Medical/Health": ["medical", "health", "disease", "treatment", "medicine", "therapy"],
            "Historical/General": ["history", "historical", "past", "ancient", "timeline", "era"]
        }
    
    def classify(self, query):
        query_lower = query.lower()
        scores = {}
        
        for category, keywords in self.categories.items():
            score = sum(1 for keyword in keywords if keyword in query_lower)
            scores[category] = score
        
        # Return category with highest score, default to General
        best_category = max(scores, key=scores.get)
        return best_category if scores[best_category] > 0 else "Historical/General"
