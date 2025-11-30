import streamlit as st
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from enhanced_pipeline import EnhancedResearchPipeline
import time
import json

# Page config
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern design
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    
    .feature-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        text-align: center;
        border: 1px solid #e9ecef;
        color: #333 !important;
    }
    
    .metric-card h3, .metric-card h4, .metric-card p {
        color: #333 !important;
    }
    
    .success-box {
        background: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    .warning-box {
        background: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    .sidebar .sidebar-content {
        background: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

def load_history():
    """Load research history from file"""
    try:
        import json
        with open('reports/history.json', 'r') as f:
            return json.load(f)
    except:
        return []

def save_history(history):
    """Save research history to file"""
    try:
        import json
        import os
        os.makedirs('reports', exist_ok=True)
        with open('reports/history.json', 'w') as f:
            json.dump(history, f, indent=2)
    except:
        pass

def main():
    # Initialize session state
    if 'report_generated' not in st.session_state:
        st.session_state.report_generated = False
    if 'current_result' not in st.session_state:
        st.session_state.current_result = None
    if 'current_query' not in st.session_state:
        st.session_state.current_query = ""
    if 'research_history' not in st.session_state:
        st.session_state.research_history = load_history()
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🔬 AI Research Assistant</h1>
        <p>Advanced Multi-Agent Intelligence for Scholarly Research</p>
        <p><strong>Features:</strong> PDF Analysis • Contradiction Detection • Knowledge Graphs • Predictive Insights</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        # Tabs for settings and history
        tab1, tab2 = st.tabs(["⚙️ Settings", "📚 History"])
        
        with tab1:
            st.markdown("### ⚙️ Configuration")
        with tab1:
            st.markdown("### ⚙️ Configuration")
            
            # Research options
            include_pdfs = st.checkbox("📄 Include PDF Analysis", value=True, help="Extract content from academic PDFs")
            advanced_mode = st.checkbox("🧠 Advanced AI Analysis", value=True, help="Enable contradiction detection and knowledge inference")
            generate_graphs = st.checkbox("🕸️ Generate Knowledge Graphs", value=True, help="Create concept relationship maps")
            
            st.markdown("---")
            
            # Category selection
            st.markdown("### 📂 Research Categories")
            categories = ["🧬 Science & Research", "💻 Technology", "📊 Mathematics", "🏥 Medical/Health", "📚 Historical/General"]
            selected_category = st.selectbox("Preferred Category", ["Auto-detect"] + categories)
            
            st.markdown("---")
            
            # Quick examples
            st.markdown("### 💡 Example Topics")
            examples = [
                "Quantum Computing Applications",
                "Climate Change Mitigation", 
                "CRISPR Gene Editing",
                "Blockchain in Healthcare",
                "Artificial Intelligence Ethics",
                "Renewable Energy Storage"
            ]
            
            for i, example in enumerate(examples):
                if st.button(f"📝 {example}", key=f"ex_{i}", use_container_width=True):
                    st.session_state.example_query = example
        
        with tab2:
            st.markdown("### 📚 Research History")
            
            if st.session_state.research_history:
                st.markdown(f"**Total Reports:** {len(st.session_state.research_history)}")
                
                for i, item in enumerate(reversed(st.session_state.research_history[-10:])):  # Show last 10
                    with st.expander(f"🔍 {item['query'][:30]}..." if len(item['query']) > 30 else f"🔍 {item['query']}"):
                        st.write(f"**Date:** {item['timestamp']}")
                        st.write(f"**Category:** {item['category']}")
                        st.write(f"**Sources:** {item['sources_count']}")
                        
                        if 'filepath' in item:
                            st.write(f"**File:** `{item['filepath']}`")
                        
                        if st.button(f"🔄 Regenerate", key=f"regen_{i}"):
                            st.session_state.example_query = item['query']
                
                if st.button("🗑️ Clear History", type="secondary"):
                    st.session_state.research_history = []
                    save_history([])
                    st.rerun()
            else:
                st.info("No research history yet. Generate your first report!")
        
        # Max sources slider (outside tabs)
        st.markdown("---")
        
        for example in examples:
            if st.button(f"📝 {example}", key=f"example_{example}"):
                st.session_state.query_input = example
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 🔍 Research Query")
        
        # Query input
        query = st.text_input(
            "Enter your research topic:",
            value=st.session_state.get('example_query', st.session_state.get('query_input', '')),
            placeholder="e.g., Quantum machine learning applications in drug discovery",
            help="Enter any research topic for comprehensive analysis"
        )
        
        # Advanced options expander
        with st.expander("🔧 Advanced Options"):
            col_a, col_b = st.columns(2)
            with col_a:
                max_sources = st.slider("Max Sources", 5, 20, 12)
                quality_threshold = st.slider("Quality Threshold", 0.5, 1.0, 0.7)
            with col_b:
                report_format = st.selectbox("Report Format", ["Enhanced Markdown", "Basic Markdown", "JSON Data"])
                include_timeline = st.checkbox("Include Evolution Timeline", True)
        
        # Generate button
        if st.button("🚀 Generate Research Report", type="primary"):
            if query.strip():
                # Clear previous results
                st.session_state.report_generated = False
                generate_report(query, include_pdfs, advanced_mode, generate_graphs, max_sources)
            else:
                st.error("Please enter a research topic!")
    
    # Results display handled within generate_report function only
    
    with col2:
        st.markdown("### 📊 System Status")
        
        # Status indicators
        st.markdown("""
        <div class="metric-card" style="background: #d4edda; color: #333;">
            <h4 style="color: #155724;">🟢 System Online</h4>
            <p style="color: #155724;">All agents operational</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Feature status
        features = [
            ("🔍 Web Search", "Active"),
            ("📚 Scholarly Search", "Active"),
            ("📄 PDF Extraction", "Active" if include_pdfs else "Disabled"),
            ("🧠 AI Analysis", "Active" if advanced_mode else "Disabled"),
            ("🕸️ Knowledge Graphs", "Active" if generate_graphs else "Disabled")
        ]
        
        for feature, status in features:
            color = "🟢" if status == "Active" else "🔴"
            st.markdown(f"{color} **{feature}**: {status}")

def generate_report(query, include_pdfs, advanced_mode, generate_graphs, max_sources):
    """Generate research report with progress tracking"""
    
    # Progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        # Initialize pipeline
        status_text.text("🔄 Initializing AI Research Pipeline...")
        progress_bar.progress(10)
        
        pipeline = EnhancedResearchPipeline()
        
        # Start research process
        status_text.text("🔍 Gathering sources and analyzing content...")
        progress_bar.progress(30)
        
        # Generate report
        result = pipeline.process_query_advanced(query, include_pdfs=include_pdfs)
        progress_bar.progress(90)
        
        if result.get("success"):
            # Save report to file
            import os
            from datetime import datetime
            
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"research_report_{query.replace(' ', '_').lower()}_{timestamp}.md"
            filepath = f"reports/generated_reports/{filename}"
            
            # Ensure directory exists
            os.makedirs("reports/generated_reports", exist_ok=True)
            
            # Save report content
            report_content = result.get('report_content', '')
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(report_content)
            
            # Update result with file path
            result['report_path'] = filepath
            result['filename'] = filename
            
            progress_bar.progress(100)
            status_text.text("✅ Research completed successfully!")
            
            # Store result in session state
            st.session_state.current_result = result
            st.session_state.current_query = query
            st.session_state.report_generated = True
            
            # Add to history
            from datetime import datetime
            history_item = {
                'query': query,
                'category': result.get('category', 'Unknown'),
                'sources_count': result.get('sources_count', 0),
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'filepath': filepath,
                'filename': filename
            }
            st.session_state.research_history.append(history_item)
            save_history(st.session_state.research_history)
            
            # Display results
            display_results(result, query)
            st.stop()  # Prevent rerun after displaying results
            
        else:
            st.error(f"❌ Research failed: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        st.error(f"❌ System error: {str(e)}")
    
    finally:
        progress_bar.empty()
        status_text.empty()

def create_pdf_content(report_content, query, result):
    """Create proper PDF content using reportlab"""
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.lib.colors import black, blue
        from reportlab.lib.enums import TA_CENTER, TA_LEFT
        import tempfile
        import re
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            doc = SimpleDocTemplate(tmp_file.name, pagesize=A4, 
                                  rightMargin=72, leftMargin=72, 
                                  topMargin=72, bottomMargin=18)
            
            # Setup styles
            styles = getSampleStyleSheet()
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Title'],
                fontSize=20,
                spaceAfter=30,
                textColor=blue,
                alignment=TA_CENTER
            )
            
            header_style = ParagraphStyle(
                'CustomHeader',
                parent=styles['Heading1'],
                fontSize=14,
                spaceAfter=12,
                spaceBefore=20
            )
            
            story = []
            
            # Title page
            story.append(Paragraph(f"Research Report: {query}", title_style))
            story.append(Spacer(1, 0.5*inch))
            
            # Metadata
            metadata_text = f"""
            <b>Category:</b> {result.get('category', 'General')}<br/>
            <b>Generated:</b> {time.strftime('%Y-%m-%d %H:%M:%S')}<br/>
            <b>Sources Analyzed:</b> {result.get('sources_count', 0)}<br/>
            <b>Quality Score:</b> {result.get('quality_score', 0):.2f}<br/>
            """
            story.append(Paragraph(metadata_text, styles['Normal']))
            story.append(PageBreak())
            
            # Process content
            lines = report_content.split('\n')
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                    
                if line.startswith('# '):
                    text = line[2:].strip()
                    story.append(Paragraph(text, title_style))
                elif line.startswith('## '):
                    text = line[3:].strip()
                    story.append(Paragraph(text, header_style))
                elif line.startswith('### '):
                    text = line[4:].strip()
                    story.append(Paragraph(text, styles['Heading2']))
                else:
                    # Clean markdown
                    text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', line)
                    text = re.sub(r'\*(.*?)\*', r'<i>\1</i>', text)
                    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
                    
                    if text:
                        story.append(Paragraph(text, styles['Normal']))
                        story.append(Spacer(1, 6))
            
            # Build PDF
            doc.build(story)
            
            # Read PDF data
            with open(tmp_file.name, 'rb') as f:
                pdf_data = f.read()
            
            # Clean up
            os.unlink(tmp_file.name)
            
            return pdf_data
            
    except Exception as e:
        return None

def display_results(result, query):
    """Display research results in organized layout"""
    
    st.markdown("---")
    st.markdown("## 📋 Research Results")
    
    # Success message
    st.markdown(f"""
    <div class="success-box">
        <h3>✅ Research Completed Successfully!</h3>
        <p><strong>Topic:</strong> {query}</p>
        <p><strong>Category:</strong> {result.get('category', 'Unknown')}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Metrics overview
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card" style="background: #f8f9fa; color: #333;">
            <h3 style="color: #667eea;">📊</h3>
            <h4 style="color: #333;">{}</h4>
            <p style="color: #666;">Sources Analyzed</p>
        </div>
        """.format(result.get('sources_count', 0)), unsafe_allow_html=True)
    
    with col2:
        contradictions = len(result.get('contradictions', []))
        st.markdown("""
        <div class="metric-card" style="background: #f8f9fa; color: #333;">
            <h3 style="color: #f39c12;">⚠️</h3>
            <h4 style="color: #333;">{}</h4>
            <p style="color: #666;">Contradictions</p>
        </div>
        """.format(contradictions), unsafe_allow_html=True)
    
    with col3:
        hypotheses = len(result.get('hypotheses', []))
        st.markdown("""
        <div class="metric-card" style="background: #f8f9fa; color: #333;">
            <h3 style="color: #e74c3c;">💡</h3>
            <h4 style="color: #333;">{}</h4>
            <p style="color: #666;">Hypotheses</p>
        </div>
        """.format(hypotheses), unsafe_allow_html=True)
    
    with col4:
        insights = len(result.get('insights', []))
        st.markdown("""
        <div class="metric-card" style="background: #f8f9fa; color: #333;">
            <h3 style="color: #9b59b6;">🧠</h3>
            <h4 style="color: #333;">{}</h4>
            <p style="color: #666;">Insights</p>
        </div>
        """.format(insights), unsafe_allow_html=True)
    
    # Tabbed results
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["📄 Full Report", "🕸️ Knowledge Graph", "🔗 Resources", "⚠️ Contradictions", "💡 Insights", "📊 Data"])
    
    with tab1:
        st.markdown("### 📄 Complete Research Report")
        
        # Report content
        report_content = result.get('report_content', '')
        if report_content:
            # Show full report with proper formatting
            st.markdown(report_content)
            
            # Download options
            col_a, col_b, col_c = st.columns(3)
            
            with col_a:
                st.download_button(
                    "📥 Download Markdown",
                    data=report_content,
                    file_name=f"research_report_{query.replace(' ', '_').lower()}.md",
                    mime="text/markdown",
                    use_container_width=True
                )
            
            with col_b:
                # Generate PDF
                pdf_data = create_pdf_content(report_content, query, result)
                if pdf_data:
                    st.download_button(
                        "📄 Download PDF",
                        data=pdf_data,
                        file_name=f"research_report_{query.replace(' ', '_').lower()}.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
                else:
                    st.button("📄 PDF Error", disabled=True, use_container_width=True)
            
            with col_c:
                if result.get('report_path'):
                    st.success("📁 Report Saved")
                    st.caption(f"📂 {result['report_path']}")
                    st.caption(f"📄 {result.get('filename', 'report.md')}")
                else:
                    st.info("📁 Report Generated")
    
    with tab2:
        st.markdown("### 🕸️ Knowledge Graph & Analysis")
        
        kg_data = result.get('knowledge_graph', {})
        if kg_data:
            # Graph statistics
            stats = kg_data.get('statistics', {})
            if stats:
                col_a, col_b, col_c, col_d = st.columns(4)
                with col_a:
                    st.metric("Concepts", stats.get('total_concepts', 0))
                with col_b:
                    st.metric("Relationships", stats.get('total_relationships', 0))
                with col_c:
                    st.metric("Density", f"{stats.get('graph_density', 0):.2f}")
                with col_d:
                    st.metric("Clusters", stats.get('clusters', 0))
            
            # Concept map
            if 'concept_map' in kg_data:
                st.markdown("#### 🗺️ Concept Map")
                st.code(kg_data['concept_map'], language='text')
            
            # Evolution timeline
            if 'evolution_timeline' in kg_data:
                st.markdown("#### 📅 Evolution Timeline")
                timeline = kg_data['evolution_timeline']
                for event in timeline[:10]:
                    st.markdown(f"**{event.get('year', 'N/A')}:** {event.get('event', 'N/A')}")
            
            # Similarity clusters
            if 'similarity_clusters' in kg_data:
                st.markdown("#### 🔗 Source Clusters")
                clusters = kg_data['similarity_clusters']
                for i, cluster in enumerate(clusters[:5], 1):
                    with st.expander(f"Cluster {i}: {cluster.get('theme', 'Unknown')} ({cluster.get('size', 0)} sources)"):
                        for source in cluster.get('sources', [])[:3]:
                            st.markdown(f"• {source.get('title', 'N/A')}")
        else:
            st.info("Knowledge graph generation in progress...")
    
    with tab3:
        st.markdown("### 🔗 Research Resources & Sources")
        
        research_data = result.get('research_data', [])
        if research_data:
            st.markdown(f"**Total Sources Analyzed:** {len(research_data)}")
            
            # Source breakdown by type
            source_types = {}
            for source in research_data:
                stype = source.get('source_type', 'unknown')
                source_types[stype] = source_types.get(stype, 0) + 1
            
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.metric("Academic Sources", source_types.get('arxiv', 0) + source_types.get('academic', 0))
            with col_b:
                st.metric("Web Sources", source_types.get('web', 0))
            with col_c:
                st.metric("Wikipedia", source_types.get('wikipedia', 0))
            
            # Detailed source list
            st.markdown("#### 📚 All Sources")
            for i, source in enumerate(research_data, 1):
                with st.expander(f"Source {i}: {source.get('title', 'Untitled')[:60]}..."):
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.markdown(f"**Title:** {source.get('title', 'N/A')}")
                        st.markdown(f"**URL:** [{source.get('url', 'N/A')}]({source.get('url', '#')})")
                        st.markdown(f"**Type:** {source.get('source_type', 'N/A').title()}")
                        
                        # Show metadata if available
                        metadata = source.get('metadata', {})
                        if metadata:
                            st.markdown(f"**Author:** {metadata.get('author', 'N/A')}")
                            st.markdown(f"**Year:** {metadata.get('year', 'N/A')}")
                            st.markdown(f"**Domain:** {metadata.get('domain', 'N/A')}")
                    
                    with col2:
                        credibility = source.get('credibility_score', 0)
                        st.metric("Credibility", f"{credibility:.2f}")
                        
                        # Quality indicator
                        if credibility >= 0.8:
                            st.success("High Quality")
                        elif credibility >= 0.6:
                            st.warning("Good Quality")
                        else:
                            st.error("Basic Quality")
                    
                    # Show content preview
                    text = source.get('text', '')
                    if text:
                        st.markdown("**Content Preview:**")
                        st.text(text[:300] + "..." if len(text) > 300 else text)
        else:
            st.warning("No source data available")
    
    with tab4:
        st.markdown("### ⚠️ Contradiction Analysis")
        
        contradictions = result.get('contradictions', [])
        if contradictions:
            st.warning(f"Found {len(contradictions)} contradictions that need attention:")
            for i, contradiction in enumerate(contradictions, 1):
                with st.expander(f"Contradiction {i}: {contradiction.get('contradiction_type', 'Unknown')}"):
                    st.markdown(f"**Source A:** {contradiction.get('source1_title', 'N/A')}")
                    st.code(contradiction.get('summary1_excerpt', 'N/A'))
                    
                    st.markdown(f"**Source B:** {contradiction.get('source2_title', 'N/A')}")
                    st.code(contradiction.get('summary2_excerpt', 'N/A'))
                    
                    st.markdown(f"**Conflict Type:** {contradiction.get('contradiction_type', 'N/A')}")
        else:
            st.success("✅ No contradictions detected - sources show consistent findings")
    
    with tab5:
        st.markdown("### 💡 AI-Generated Insights")
        
        insights = result.get('insights', [])
        hypotheses = result.get('hypotheses', [])
        predictions = result.get('predictions', {})
        
        if insights and isinstance(insights, list) and len(insights) > 0 and 'error' not in str(insights[0]):
            st.markdown("#### 🧠 Original Insights")
            for i, insight in enumerate(insights, 1):
                with st.expander(f"Insight {i}: {insight.get('insight', 'N/A')[:50]}..."):
                    st.markdown(f"**Insight:** {insight.get('insight', 'N/A')}")
                    st.markdown(f"**Evidence:** {insight.get('evidence', 'N/A')}")
                    st.markdown(f"**Implications:** {insight.get('implications', 'N/A')}")
                    st.markdown(f"**Confidence:** {insight.get('confidence', 'N/A')}")
        
        if hypotheses and isinstance(hypotheses, list) and len(hypotheses) > 0 and 'error' not in str(hypotheses[0]):
            st.markdown("#### 💡 Research Hypotheses")
            for i, hypothesis in enumerate(hypotheses, 1):
                with st.expander(f"Hypothesis {i}: {hypothesis.get('hypothesis', 'N/A')[:50]}..."):
                    st.markdown(f"**Hypothesis:** {hypothesis.get('hypothesis', 'N/A')}")
                    st.markdown(f"**Testability:** {hypothesis.get('testability', 'N/A')}")
                    st.markdown(f"**Impact:** {hypothesis.get('impact', 'N/A')}")
                    st.markdown(f"**Resources:** {hypothesis.get('resources', 'N/A')}")
        
        if predictions and isinstance(predictions, dict):
            st.markdown("#### 🔮 Future Predictions")
            for timeframe, preds in predictions.items():
                if preds and isinstance(preds, list):
                    st.markdown(f"**{timeframe.replace('_', ' ').title()}:**")
                    for pred in preds[:2]:
                        st.markdown(f"• {pred.get('prediction', 'N/A')} (Probability: {pred.get('probability', 'N/A')})")
    
    with tab6:
        st.markdown("### 📊 Analysis Data & Metrics")
        
        # Quality metrics
        quality_score = result.get('quality_score', 0)
        st.metric("Overall Quality Score", f"{quality_score:.2f}")
        
        # Analysis data
        analysis_data = result.get('analysis_data', {})
        if analysis_data:
            st.markdown("#### 📈 Quality Metrics")
            quality_metrics = analysis_data.get('quality_metrics', {})
            if quality_metrics:
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Source Diversity", quality_metrics.get('source_diversity', 0))
                with col2:
                    st.metric("Avg Credibility", f"{quality_metrics.get('avg_credibility', 0):.2f}")
                with col3:
                    st.metric("Contradiction Rate", f"{quality_metrics.get('contradiction_rate', 0):.2f}")
            
            st.markdown("#### 🔍 Full Analysis Data")
            st.json(analysis_data)
        
        # Source summaries
        summaries = result.get('summary', [])
        if summaries:
            st.markdown("#### 📚 Source Summaries")
            for i, summary in enumerate(summaries, 1):
                with st.expander(f"Summary {i}"):
                    st.markdown(summary)

if __name__ == "__main__":
    main()
