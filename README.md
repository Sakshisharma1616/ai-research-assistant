# 🔬 AI Research Assistant

## 📖 Overview

The **AI Research Assistant** is an advanced multi-agent system that transforms any research topic into comprehensive, professional research reports. Unlike basic search tools, this system uses AI-powered analysis, contradiction detection, and generates original insights like a research scientist.

## ✨ Key Features

### 🔍 **Multi-Source Research**
- Web search across multiple sources (DuckDuckGo, Wikipedia, arXiv)
- Academic paper extraction and analysis
- Real PDF content extraction using PyMuPDF
- Source credibility verification and spam filtering

### 🧠 **Advanced AI Analysis**
- **Contradiction Detection**: Identifies conflicting information between sources
- **Novel Hypothesis Generation**: Creates research directions for future studies
- **Predictive Analysis**: Forecasts future trends with probability estimates
- **Original Insights**: Generates interpretations beyond basic summarization

### 🕸️ **Knowledge Intelligence**
- Interactive knowledge graph generation
- Concept relationship mapping
- Evolution timeline tracking
- Source similarity clustering

### 📊 **Professional Reports**
- Structured academic format with all standard sections
- APA and BibTeX citation generation
- Quality scoring and validation metrics
- Multiple export formats (Markdown, PDF)

### 📚 **History & Management**
- Persistent research history across sessions
- File path tracking for all generated reports
- Quick regeneration of previous queries
- Export and download capabilities

### Quick Start
```cmd
git clone https://github.com/Sakshisharma1616/ai-research-assistant
cd ai-research-assistant
pip install -r requirements.txt
echo "GOOGLE_API_KEY=your_api_key_here" > .env
streamlit run ui/streamlit_app.py
```

## 🚀 How to Run

### Prerequisites

#### **Linux/Ubuntu/Debian**
```bash
# Check Python version (3.10+ required)
python3 --version

# Install pip if not available
sudo apt update
sudo apt install python3-pip

# Install dependencies
pip3 install -r requirements.txt
```

#### **Windows**
```cmd
# Check Python version (3.10+ required)
python --version

# Install dependencies
pip install -r requirements.txt
```

### Setup

#### **Linux Setup**
```bash
# 1. Clone/Download the project
git clone <repository-url>
cd AI-Research-Assistant

# 2. Install requirements
pip3 install -r requirements.txt

# 3. Set up Google AI API (optional but recommended)
echo "GOOGLE_API_KEY=your_api_key_here" > .env

# 4. Make startup script executable
chmod +x start_ui.sh
```

#### **Windows Setup**
```cmd
# 1. Download and extract the project
# Navigate to project folder
cd AI-Research-Assistant

# 2. Install requirements
pip install -r requirements.txt

# 3. Create .env file (optional but recommended)
echo GOOGLE_API_KEY=your_api_key_here > .env
```

### Running the Application

#### 🚀 **Quick Start (Recommended)**

**Linux:**
```bash
# Make executable and run
chmod +x start_linux.sh
./start_linux.sh
```

**Windows:**
```cmd
# Double-click or run from command prompt
AI_Research_Assistant.bat
```

#### 🌐 **Manual Web Interface**

**Linux:**
```bash
# Method 1: Direct command
streamlit run ui/streamlit_app.py

# Method 2: Using startup script
./start_ui.sh

# Method 3: With custom port
streamlit run ui/streamlit_app.py --server.port 8502
```

**Windows:**
```cmd
# Method 1: Direct command
streamlit run ui/streamlit_app.py

# Method 2: With custom port
streamlit run ui/streamlit_app.py --server.port 8502

# Method 3: Using Python module
python -m streamlit run ui/streamlit_app.py
```

Access at: `http://localhost:8501`

#### 💻 **Command Line Interface**

**Linux:**
```bash
# Interactive mode
python3 main.py

# Direct query
python3 main.py "quantum computing applications"

# Enhanced pipeline
python3 enhanced_pipeline.py
```

**Windows:**
```cmd
# Interactive mode
python main.py

# Direct query
python main.py "quantum computing applications"

# Enhanced pipeline
python enhanced_pipeline.py
```
python enhanced_pipeline.py
```

## 🎯 How It Works

### **Input Process**
1. Enter any research topic (e.g., "Quantum Computing", "Climate Change")
2. Configure analysis options (PDF extraction, advanced AI, knowledge graphs)
3. Set maximum sources and research depth

### **AI Processing Pipeline**
1. **Query Classification**: Categorizes research topic
2. **Multi-Source Search**: Gathers information from web, academic, and PDF sources
3. **Content Validation**: Filters spam and validates source credibility
4. **Contradiction Detection**: Identifies conflicting claims between sources
5. **Knowledge Inference**: Generates hypotheses, predictions, and insights
6. **Report Generation**: Creates comprehensive academic-style report

### **Output Generation**
- **Structured Report**: Complete academic format with citations
- **Knowledge Graph**: Visual concept relationships
- **File Storage**: Saved to `reports/generated_reports/`
- **History Tracking**: Persistent across sessions

## 📁 Project Structure

``` cmd
AI-Research-Assistant/
├── agents/                     # AI agent modules
│   ├── research_agent.py      # Web search and data extraction
│   ├── summarizer_agent.py    # AI-powered summarization
│   ├── report_agent.py        # Report generation
│   ├── scholarly_agent.py     # Academic paper search
│   ├── credibility_agent.py   # Source validation
│   └── [12 more specialized agents]
├── ui/
│   └── streamlit_app.py       # Web interface
├── utils/                     # Utility functions
│   ├── pdf_exporter.py       # PDF generation
│   ├── text_clean.py         # Text processing
│   └── visualization_generator.py
├── reports/                   # Generated reports
│   ├── generated_reports/     # Saved research reports
│   └── history.json          # Research history
├── pipeline.py               # Basic research pipeline
├── enhanced_pipeline.py      # Advanced AI pipeline
├── main.py                   # CLI interface
├── config.py                 # Configuration
└── requirements.txt          # Dependencies
```

## 🔧 Configuration Options

### **Research Settings**
- **PDF Analysis**: Extract content from academic PDFs
- **Advanced AI Analysis**: Enable contradiction detection and knowledge inference
- **Knowledge Graphs**: Generate concept relationship maps
- **Max Sources**: Control number of sources analyzed (1-20)

### **Output Formats**
- **Markdown**: Structured text format
- **PDF**: Professional document format
- **JSON**: Analysis data and metadata

## 📊 Example Usage

### **Web Interface**
1. Open `http://localhost:8501`
2. Enter topic: "Artificial Intelligence Ethics"
3. Configure options in sidebar
4. Click "🚀 Generate Research Report"
5. View results in organized tabs
6. Download reports in preferred format

### **Command Line**
```bash
# Generate report for quantum computing
python main.py "quantum computing applications"

# Interactive mode
python main.py
> Enter research topic: climate change mitigation
```

## 📈 Advanced Features

### **Contradiction Detection**
- Identifies conflicting claims between sources
- Provides resolution recommendations
- Highlights areas needing further research

### **Knowledge Inference**
- **Hypotheses**: Novel research directions
- **Predictions**: Future trend forecasts with probabilities
- **Insights**: Original interpretations and implications

### **Quality Metrics**
- Source diversity scoring
- Credibility assessment
- Contradiction rate analysis
- Overall quality scoring

## 🛠️ Dependencies

```txt
streamlit              # Web interface
google-generativeai    # AI processing
requests              # HTTP requests
beautifulsoup4        # Web scraping
reportlab             # PDF generation
PyMuPDF               # PDF extraction
networkx              # Graph analysis
scikit-learn          # Machine learning
pandas                # Data processing
matplotlib            # Visualization
```

## 🔑 API Keys

### **Google AI Studio** (Recommended)
1. Get API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Add to `.env` file:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```

### **Fallback Mode**
- System works without API keys using built-in fallbacks
- Reduced AI capabilities but full functionality maintained

## 📝 Output Examples

### **Generated Report Structure**
```markdown
# Enhanced Research Report: [Topic]

## Executive Summary
- Key findings and metrics
- Source analysis overview

## Knowledge Graph Overview
- Concept relationships
- Evolution timeline

## Research Findings & Analysis
- Source-by-source analysis
- Cross-reference validation

## Contradiction Analysis
- Conflicting claims identified
- Resolution recommendations

## Novel Hypotheses & Research Directions
- Future research opportunities
- Testability assessments

## Predictive Analysis & Future Trends
- Short/medium/long-term predictions
- Probability estimates

## References & Citations
- APA format citations
- BibTeX entries
```

## 🚨 Troubleshooting

### **Common Issues**
1. **Import Errors**: Run `pip install -r requirements.txt`
2. **API Errors**: Check Google AI API key in `.env`
3. **PDF Issues**: Ensure PyMuPDF is installed correctly
4. **Port Conflicts**: Use `streamlit run ui/streamlit_app.py --server.port 8502`

### **Performance Tips**
- Reduce max sources for faster processing
- Disable PDF analysis for quicker results
- Use basic mode for simple queries

## 🎯 Use Cases

### **Academic Research**
- Literature reviews and surveys
- Research gap identification
- Hypothesis generation

### **Business Intelligence**
- Market research and analysis
- Technology trend forecasting
- Competitive analysis

### **Educational**
- Study material generation
- Topic exploration
- Citation management

## 🔄 Updates & Maintenance

### **Regular Updates**
- AI models and capabilities
- Source integration improvements
- User interface enhancements

### **Data Management**
- Reports saved in `reports/generated_reports/`
- History tracked in `reports/history.json`
- Automatic cleanup and organization

## 📞 Support

For issues, improvements, or questions:
1. Check troubleshooting section
2. Review configuration settings
3. Verify all dependencies are installed
4. Test with simple queries first

---

**🔬 AI Research Assistant** - Transforming research through advanced AI intelligence.

*Generated reports are for research and educational purposes. Always verify critical information through primary sources.*
