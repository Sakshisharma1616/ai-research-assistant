import json
import os
from datetime import datetime
import streamlit as st

class HistoryManager:
    def __init__(self):
        self.history_file = "reports/history.json"
        self.ensure_history_file()
    
    def ensure_history_file(self):
        """Ensure history file exists"""
        os.makedirs(os.path.dirname(self.history_file), exist_ok=True)
        if not os.path.exists(self.history_file):
            with open(self.history_file, 'w') as f:
                json.dump([], f)
    
    def save_report(self, topic, result, report_content):
        """Save report to history"""
        history_entry = {
            "id": datetime.now().strftime("%Y%m%d_%H%M%S"),
            "topic": topic,
            "timestamp": datetime.now().isoformat(),
            "category": result.get('category', 'Unknown'),
            "sources_count": result.get('sources_count', 0),
            "quality_score": result.get('quality_score', 0.0),
            "report_content": report_content[:1000] + "..." if len(report_content) > 1000 else report_content,
            "full_result": result
        }
        
        # Load existing history
        history = self.load_history()
        
        # Add new entry at the beginning
        history.insert(0, history_entry)
        
        # Keep only last 50 reports
        history = history[:50]
        
        # Save updated history
        with open(self.history_file, 'w') as f:
            json.dump(history, f, indent=2)
    
    def load_history(self):
        """Load history from file"""
        try:
            with open(self.history_file, 'r') as f:
                return json.load(f)
        except:
            return []
    
    def delete_report(self, report_id):
        """Delete a specific report from history"""
        history = self.load_history()
        history = [report for report in history if report['id'] != report_id]
        
        with open(self.history_file, 'w') as f:
            json.dump(history, f, indent=2)
        
        return True
    
    def clear_all_history(self):
        """Clear all history"""
        with open(self.history_file, 'w') as f:
            json.dump([], f)
        return True
    
    def get_report_by_id(self, report_id):
        """Get full report by ID"""
        history = self.load_history()
        for report in history:
            if report['id'] == report_id:
                return report
        return None
