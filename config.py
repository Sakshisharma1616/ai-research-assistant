import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key'
    GOOGLE_API_KEY = os.environ.get('GOOGLE_API_KEY')  # Google AI Studio API key

# Export for direct import
GOOGLE_API_KEY = os.environ.get('GOOGLE_API_KEY') or 'demo-key'
