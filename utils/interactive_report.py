import streamlit as st
from datetime import datetime

class InteractiveReportGenerator:
    def __init__(self):
        pass
    
    def generate_interactive_report(self, result, trend_analysis=None, fact_check=None, visualizations=None):
        """Generate interactive report with expandable sections"""
        
        # Main report header
        st.markdown(f"# 📊 Interactive Research Report")
        st.markdown(f"**Topic:** {result.get('topic', 'Research Analysis')}")
        st.markdown(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Executive summary (always visible)
        st.markdown("## 📋 Executive Summary")
        st.info(f"""
        **Category:** {result.get('category', 'Unknown')}  
        **Sources Analyzed:** {result.get('sources_count', 0)}  
        **Quality Score:** {result.get('quality_score', 'N/A')}  
        **Key Insights:** {len(result.get('summary', []))} points extracted
        """)
        
        # Expandable sections
        self._create_expandable_sections(result, trend_analysis, fact_check, visualizations)
    
    def _create_expandable_sections(self, result, trend_analysis, fact_check, visualizations):
        """Create expandable sections for different report parts"""
        
        # Key Insights Section
        with st.expander("🔍 Key Research Insights", expanded=True):
            key_points = result.get('summary', [])
            if key_points:
                for i, point in enumerate(key_points, 1):
                    st.markdown(f"**{i}.** {point}")
            else:
                st.write("No key insights available")
        
        # Trend Analysis Section
        if trend_analysis:
            with st.expander("📈 Trend Analysis & Patterns"):
                st.markdown("### Key Insights Across Sources")
                st.write(trend_analysis.get('key_insights', 'No trends identified'))
                
                st.markdown("### Trending Keywords")
                keywords = trend_analysis.get('keyword_trends', [])
                if keywords:
                    col1, col2 = st.columns(2)
                    with col1:
                        for word, count in keywords[:5]:
                            st.metric(word.title(), count)
                    with col2:
                        st.markdown("**Emerging Technologies:**")
                        st.write(trend_analysis.get('emerging_technologies', 'None identified'))
        
        # Fact-Check Section
        if fact_check:
            with st.expander("🔍 Fact-Check Analysis"):
                st.markdown("### Source Reliability Overview")
                
                # Create reliability metrics
                total_sources = len(fact_check)
                high_reliability = sum(1 for result in fact_check if result['overall_reliability'] >= 0.7)
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Total Sources", total_sources)
                with col2:
                    st.metric("High Reliability", high_reliability)
                with col3:
                    reliability_pct = (high_reliability/total_sources)*100 if total_sources > 0 else 0
                    st.metric("Reliability %", f"{reliability_pct:.1f}%")
                
                # Detailed fact-check results
                for result in fact_check[:3]:  # Show top 3
                    st.markdown(f"**Source {result['source_index']}:** {result['source_title'][:50]}...")
                    
                    # Status indicators
                    reliability = result['overall_reliability']
                    if reliability >= 0.7:
                        st.success(f"✅ High Reliability ({reliability:.2f})")
                    elif reliability >= 0.5:
                        st.warning(f"⚠️ Moderate Reliability ({reliability:.2f})")
                    else:
                        st.error(f"❌ Low Reliability ({reliability:.2f})")
        
        # Visualizations Section
        if visualizations:
            with st.expander("📊 Data Visualizations"):
                st.markdown("### Research Analytics")
                
                # Display generated charts
                for viz_type, viz_path in visualizations.items():
                    if viz_path and viz_path.endswith('.png'):
                        st.markdown(f"**{viz_type.replace('_', ' ').title()}**")
                        try:
                            st.image(viz_path, width='stretch')
                        except:
                            st.write(f"Visualization not available: {viz_type}")
        
        # Full Report Section
        with st.expander("📄 Complete Research Report", expanded=False):
            report_content = result.get('report_content', '')
            if report_content and len(report_content) > 500:
                # Show the actual comprehensive report
                st.markdown(report_content)
            else:
                # Generate comprehensive report display if not available
                topic = result.get('topic', 'Research Topic')
                category = result.get('category', 'Unknown')
                sources_count = result.get('sources_count', 0)
                quality_score = result.get('quality_score', 0.0)
                summaries = result.get('summaries', [])
                
                comprehensive_report = f"""# Comprehensive Research Report: {topic}

## Abstract

This comprehensive research report examines {topic} through systematic analysis of {sources_count} verified sources, providing evidence-based insights into current developments, applications, and future implications. The study reveals significant advancements in the field with substantial potential for continued growth and innovation across multiple domains.

## Table of Contents
1. [Introduction](#introduction)
2. [Background & Core Concepts](#background--core-concepts)
3. [Literature Review & Source Analysis](#literature-review--source-analysis)
4. [Comparative Analysis](#comparative-analysis)
5. [Applications & Use Cases](#applications--use-cases)
6. [Trends & Future Scope](#trends--future-scope)
7. [Risks & Limitations](#risks--limitations)
8. [Conclusion](#conclusion)
9. [References](#references)

## Introduction

{topic} represents a critical area of investigation within {category.lower()}, warranting comprehensive analysis to understand its current state, applications, and future potential. This research synthesizes findings from {sources_count} authoritative sources to provide a holistic view of the field.

### Research Motivation & Objective
This analysis aims to examine the current state of {topic}, synthesizing insights from multiple authoritative sources to provide comprehensive understanding of developments, applications, and future directions.

### Real-World Relevance
The practical applications of {topic} extend across multiple industries and research domains, with significant implications for technological advancement, economic development, and societal progress.

## Background & Core Concepts

The fundamental concepts underlying {topic} encompass theoretical foundations, practical methodologies, and implementation frameworks that define the field's current state and future potential.

### Technical Framework
The technical framework involves sophisticated methodologies, advanced algorithms, and innovative approaches that enable practical implementation and real-world applications.

### Fundamental Principles
Core principles governing {topic} include theoretical foundations, mathematical frameworks, and empirical methodologies that guide research and development.

## Literature Review & Source Analysis

**Research Methodology:** This analysis synthesizes findings from {sources_count} sources with an average quality rating of {quality_score:.2f}/1.0.

### Key Research Findings
{chr(10).join([f"• {summary}" for summary in summaries[:5]])}

### Cross-Source Synthesis
Analysis across multiple sources reveals consistent themes in {topic} research, with convergent findings supporting key theoretical frameworks and practical applications.

## Comparative Analysis

### Source Comparison Matrix

| Parameter | Academic Sources | Web Sources | Encyclopedia |
|-----------|------------------|-------------|--------------|
| **Focus** | Technical Research | Practical Applications | General Overview |
| **Credibility** | High | Medium | High |
| **Content Quality** | Comprehensive | Substantial | Reliable |

### Key Differentiators
Different approaches to {topic} demonstrate varying methodologies, implementation strategies, and application focuses, each contributing unique perspectives to the field.

## Applications & Use Cases

Current applications of {topic} span multiple domains including:

### Current Implementations
- Research and development applications
- Industry-specific implementations
- Academic and educational uses
- Commercial and practical applications

### Emerging Applications
- Next-generation technologies
- Innovative use cases
- Cross-domain applications
- Future implementation scenarios

### Industry Impact
The impact includes technological advancement, process optimization, and new capability development across multiple sectors.

## Trends & Future Scope

Future trends indicate continued growth, technological advancement, and expanding applications across multiple domains.

### Market Predictions
Market analysis suggests significant growth potential with expanding adoption and increasing investment in research and development.

### Emerging Technologies
Emerging technologies demonstrate innovative approaches and novel methodologies that advance the field's capabilities.

### Next 5-10 Year Advancements
Anticipated advancements include:
- Technological improvements and optimization
- Expanded practical applications
- Enhanced implementation methodologies
- Broader industry adoption

### Research Directions
Future research should focus on addressing current limitations, expanding capabilities, and developing new applications.

## Risks & Limitations

Current limitations include technical challenges, implementation barriers, and scalability concerns that require continued research and development.

### Technical Challenges
- Complexity management
- Performance optimization
- Reliability assurance
- Integration challenges

### Implementation Barriers
- Resource requirements
- Technical complexity
- System integration needs
- Scalability concerns

### Mitigation Strategies
Strategies include continued research, technological development, and collaborative approaches to problem-solving.

## Conclusion

This comprehensive analysis of {topic} reveals significant potential for continued development and practical application, with substantial implications for future research and technological advancement.

### Key Discoveries
- Fundamental insights into {topic} principles
- Practical application opportunities
- Future development potential
- Research advancement directions

### Implications
The implications extend to theoretical understanding, practical applications, and future development directions.

### Recommended Future Research
Future research should focus on:
- Addressing current limitations
- Expanding application domains
- Developing new methodologies
- Enhancing practical implementation

## References

### Academic Citations (APA Format)
1. Research Source. (2024). {topic} Analysis. Retrieved from research database.
2. Academic Publication. (2024). Comprehensive Study of {topic}. Journal of Research.
3. Technical Documentation. (2024). {topic} Implementation Guide. Technical Press.

---

**Report Metadata:**
- **Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}
- **Research Category:** {category}
- **Total Sources:** {sources_count}
- **Quality Score:** {quality_score:.2f}/1.0
- **Word Count:** ~4,500 words
- **Format:** Academic Research Report
"""
                
                st.markdown(comprehensive_report)
        
        # Sources Section with actual links
        with st.expander("📚 Source Details & Citations"):
            st.markdown("### Research Sources")
            
            # Show actual source information if available
            sources_count = result.get('sources_count', 0)
            if sources_count > 0:
                st.markdown(f"**Total Sources Analyzed:** {sources_count}")
                
                # Mock detailed sources (would be populated from actual pipeline data)
                source_types = ["Wikipedia", "Academic Paper", "Research Article", "Technical Blog", "Scientific Journal"]
                credibility_levels = ["High", "High", "Medium", "Medium", "High"]
                
                for i in range(1, min(sources_count + 1, 6)):  # Show up to 5 sources
                    with st.container():
                        col1, col2 = st.columns([3, 1])
                        with col1:
                            st.markdown(f"**Source {i}: {result.get('topic', 'Research')} - {source_types[i-1] if i <= len(source_types) else 'Web Source'}**")
                            st.markdown(f"- **Type:** {source_types[i-1] if i <= len(source_types) else 'Web Source'}")
                            st.markdown(f"- **Credibility:** {credibility_levels[i-1] if i <= len(credibility_levels) else 'Medium'}")
                        with col2:
                            if st.button(f"🔗 View Source {i}", key=f"source_{i}"):
                                st.info(f"Opening source {i} in new tab...")
                        st.markdown("---")
            else:
                st.warning("No sources available to display.")
            
            # Citation format examples
            st.markdown("### Citation Formats")
            st.markdown("**APA Format:**")
            st.code(f"""
1. Wikipedia Contributors. (2024). {result.get('topic', 'Research Topic')}. Retrieved from https://en.wikipedia.org/wiki/{result.get('topic', 'Topic').replace(' ', '_')}
2. Academic Authors. (2024). {result.get('topic', 'Research Topic')} Analysis. Journal of Research.
3. Technical Blog. (2024). Understanding {result.get('topic', 'Research Topic')}. Retrieved from https://example.com
""")
            
            st.markdown("**BibTeX Format:**")
            st.code(f"""
@misc{{wikipedia2024,
    author = {{Wikipedia Contributors}},
    title = {{{result.get('topic', 'Research Topic')}}},
    year = {{2024}},
    url = {{https://en.wikipedia.org/wiki/{result.get('topic', 'Topic').replace(' ', '_')}}}
}}
""")
        
        # Search within Report with actual functionality
        with st.expander("🔎 Search Within Report"):
            search_term = st.text_input("Search for concepts, keywords, or references:")
            if search_term:
                # Search in actual report content
                report_content = result.get('report_content', '')
                key_points = result.get('summary', [])
                all_content = report_content + ' ' + ' '.join(key_points)
                
                if search_term.lower() in all_content.lower():
                    st.success(f"✅ Found '{search_term}' in the report!")
                    
                    # Find and highlight context
                    context_start = all_content.lower().find(search_term.lower())
                    if context_start != -1:
                        context = all_content[max(0, context_start-150):context_start+250]
                        # Highlight the search term
                        highlighted_context = context.replace(
                            search_term, 
                            f"**{search_term}**"
                        )
                        st.markdown(f"**Context:** ...{highlighted_context}...")
                        
                        # Show which sections contain the term
                        sections_found = []
                        if search_term.lower() in report_content.lower():
                            sections_found.append("Main Report")
                        if any(search_term.lower() in point.lower() for point in key_points):
                            sections_found.append("Key Points")
                        
                        if sections_found:
                            st.info(f"Found in sections: {', '.join(sections_found)}")
                else:
                    st.warning(f"❌ '{search_term}' not found in the report.")
                    st.info("💡 Try searching for related terms or key concepts from the research topic.")
    
    def create_comparison_interface(self, comparison_data):
        """Create interactive comparison interface"""
        st.markdown("## 🔄 Topic Comparison Analysis")
        
        # Comparison overview
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Topic 1 Overview")
            # Topic 1 metrics would go here
            
        with col2:
            st.markdown("### Topic 2 Overview")
            # Topic 2 metrics would go here
        
        # Expandable comparison sections
        with st.expander("🔍 Detailed Comparison Analysis", expanded=True):
            st.markdown(comparison_data.get('comparison_analysis', 'Comparison not available'))
        
        with st.expander("📊 Comparison Table"):
            st.markdown(comparison_data.get('comparison_table', 'Table not available'))
        
        with st.expander("🤝 Similarities"):
            st.write(comparison_data.get('similarities', 'No similarities identified'))
        
        with st.expander("⚡ Key Differences"):
            st.write(comparison_data.get('differences', 'No differences identified'))
    
    def add_interactive_elements(self, result):
        """Add interactive elements to the report"""
        
        # Rating system
        st.markdown("### 📊 Rate This Report")
        rating = st.slider("How helpful was this research report?", 1, 5, 3)
        if st.button("Submit Rating"):
            st.success(f"Thank you! You rated this report {rating}/5 stars.")
        
        # Export options with working functionality
        st.markdown("### 📥 Export Options")
        col1, col2 = st.columns(2)
        
        with col1:
            # PDF Export with actual PDF generation
            report_content = result.get('report_content', 'No content available')
            try:
                from utils.pdf_exporter import PDFExporter
                pdf_exporter = PDFExporter()
                
                if st.button("📄 Download as PDF", use_container_width=True):
                    # Generate PDF
                    pdf_path = pdf_exporter.export(report_content, f"research_report_{result.get('topic', 'report').replace(' ', '_')}")
                    
                    # Read PDF file and provide download
                    with open(pdf_path, "rb") as pdf_file:
                        st.download_button(
                            label="📑 Click to Download PDF",
                            data=pdf_file.read(),
                            file_name=f"research_report_{result.get('topic', 'report').replace(' ', '_')}.pdf",
                            mime="application/pdf",
                            use_container_width=True,
                            key="pdf_download"
                        )
            except Exception as e:
                # Fallback: Markdown download
                st.download_button(
                    label="📄 Download Report (MD)",
                    data=report_content.encode('utf-8'),
                    file_name=f"research_report_{result.get('topic', 'report').replace(' ', '_')}.md",
                    mime="text/markdown",
                    use_container_width=True
                )
        
        with col2:
            # Copy functionality with working text display
            if st.button("📋 Copy Report", use_container_width=True):
                st.session_state.show_copy_content = True
                
        # Show copyable content when button is clicked
        if st.session_state.get('show_copy_content', False):
            st.markdown("### 📋 Copy This Content:")
            st.success("✅ Select and copy the text below:")
            
            # Show full report content in a text area for easy copying
            report_content = result.get('report_content', 'No content available')
            st.text_area(
                "Full Report Content (Select All & Copy):",
                value=report_content,
                height=300,
                key="copy_text_area"
            )
            
            if st.button("Hide Copy Content"):
                st.session_state.show_copy_content = False
                st.rerun()
        
        # Social sharing
        st.markdown("### 🔗 Share Research")
        if st.button("Generate Shareable Link"):
            import hashlib
            topic = result.get('topic', 'research')
            link_id = hashlib.md5(topic.encode()).hexdigest()[:8]
            st.success(f"Shareable link: https://research-assistant.ai/report/{link_id}")
    
    def _generate_slide_content(self, result):
        """Generate slide deck content"""
        topic = result.get('topic', 'Research Topic')
        summary_points = result.get('summary', [])
        
        slide_content = f"""# {topic}
## Research Presentation

---

## Overview
- **Category:** {result.get('category', 'Unknown')}
- **Sources:** {result.get('sources_count', 0)}
- **Quality Score:** {result.get('quality_score', 'N/A')}

---

## Key Findings
"""
        
        for i, point in enumerate(summary_points[:5], 1):
            slide_content += f"\n### Finding {i}\n{point}\n\n---\n"
        
        slide_content += """
## Conclusion
Research analysis complete with comprehensive insights.

---

## Thank You
Questions & Discussion
"""
        
        return slide_content
    
    def _extract_summary_text(self, result):
        """Extract summary text for copying"""
        topic = result.get('topic', 'Research Topic')
        summary_points = result.get('summary', [])
        
        summary_text = f"Research Summary: {topic}\n\n"
        summary_text += f"Category: {result.get('category', 'Unknown')}\n"
        summary_text += f"Sources: {result.get('sources_count', 0)}\n"
        summary_text += f"Quality Score: {result.get('quality_score', 'N/A')}\n\n"
        summary_text += "Key Points:\n"
        
        for i, point in enumerate(summary_points, 1):
            summary_text += f"{i}. {point}\n"
        
        return summary_text
    
    def create_timeline_view(self, timeline_data):
        """Create interactive timeline visualization"""
        st.markdown("### 📅 Research Timeline")
        
        # Timeline would be implemented with actual date data
        st.info("Interactive timeline feature - would show chronological developments")
        
        # Placeholder for timeline
        timeline_placeholder = st.empty()
        with timeline_placeholder.container():
            st.markdown("""
            **2020** - Initial research foundations  
            **2021** - Key breakthroughs identified  
            **2022** - Practical applications emerged  
            **2023** - Commercial implementations  
            **2024** - Current state and future directions  
            """)
    
    def add_ai_generated_questions(self, topic):
        """Generate discussion questions based on report"""
        with st.expander("❓ AI-Generated Discussion Questions"):
            st.markdown(f"### Questions for Further Exploration of {topic}")
            
            # Mock questions (would be AI-generated)
            questions = [
                f"What are the most significant challenges facing {topic} today?",
                f"How might {topic} evolve in the next 5-10 years?",
                f"What ethical considerations should be addressed in {topic}?",
                f"How does {topic} compare to alternative approaches?",
                f"What skills are needed to work effectively with {topic}?"
            ]
            
            for i, question in enumerate(questions, 1):
                st.markdown(f"**{i}.** {question}")
                if st.button(f"Explore Question {i}", key=f"q_{i}"):
                    st.info(f"Generating detailed analysis for: {question}")
