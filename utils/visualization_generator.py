import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import re
import os

class VisualizationGenerator:
    def __init__(self):
        # Set better style
        plt.style.use('default')
        sns.set_palette("husl")
        self.output_dir = "reports/visualizations"
        os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_keyword_frequency_chart(self, summaries, topic, top_n=10):
        """Generate improved keyword frequency bar chart"""
        # Extract keywords
        text = " ".join(summaries)
        words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
        
        # Enhanced stop words list
        stop_words = {
            'this', 'that', 'with', 'have', 'will', 'from', 'they', 'been', 'were', 
            'said', 'each', 'which', 'their', 'time', 'more', 'very', 'what', 'know', 
            'just', 'first', 'into', 'over', 'think', 'also', 'your', 'work', 'life', 
            'only', 'can', 'still', 'should', 'after', 'being', 'now', 'made', 'before', 
            'here', 'through', 'when', 'where', 'much', 'some', 'these', 'many', 'would', 
            'there', 'research', 'study', 'analysis', 'data', 'information', 'content',
            'source', 'text', 'summary', 'report', 'topic'
        }
        
        filtered_words = [word for word in words if word not in stop_words and len(word) > 4]
        word_counts = Counter(filtered_words).most_common(top_n)
        
        if not word_counts:
            return None
        
        # Create improved chart
        words, counts = zip(*word_counts)
        
        plt.figure(figsize=(14, 8))
        colors = sns.color_palette("viridis", len(words))
        bars = plt.bar(words, counts, color=colors, alpha=0.8, edgecolor='black', linewidth=0.5)
        
        plt.title(f'Top {top_n} Keywords in {topic} Research', fontsize=18, fontweight='bold', pad=20)
        plt.xlabel('Keywords', fontsize=14, fontweight='bold')
        plt.ylabel('Frequency', fontsize=14, fontweight='bold')
        plt.xticks(rotation=45, ha='right', fontsize=12)
        plt.yticks(fontsize=12)
        
        # Add value labels on bars
        for bar, count in zip(bars, counts):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                    str(count), ha='center', va='bottom', fontweight='bold', fontsize=11)
        
        # Add grid for better readability
        plt.grid(axis='y', alpha=0.3, linestyle='--')
        plt.tight_layout()
        
        # Save chart
        filename = f"{topic.replace(' ', '_')}_keywords.png"
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()
        
        return filepath
    
    def generate_word_cloud(self, summaries, topic):
        """Generate improved word cloud visualization"""
        text = " ".join(summaries)
        
        if len(text) < 50:
            return None
        
        # Enhanced word cloud
        wordcloud = WordCloud(
            width=1200, height=600,
            background_color='white',
            colormap='plasma',
            max_words=150,
            relative_scaling=0.6,
            min_font_size=12,
            max_font_size=100,
            prefer_horizontal=0.7
        ).generate(text)
        
        plt.figure(figsize=(15, 8))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title(f'{topic} Research - Concept Cloud', fontsize=20, fontweight='bold', pad=30)
        
        # Add border
        plt.gca().add_patch(plt.Rectangle((0, 0), wordcloud.width, wordcloud.height, 
                                        fill=False, edgecolor='black', linewidth=2))
        
        # Save word cloud
        filename = f"{topic.replace(' ', '_')}_wordcloud.png"
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()
        
        return filepath
    
    def generate_source_quality_chart(self, sources_data):
        """Generate improved source quality distribution chart"""
        if not sources_data:
            return None
        
        # Extract quality scores and types
        quality_scores = []
        source_types = []
        
        for source in sources_data:
            score = source.get('credibility_score', 0.5)
            source_type = source.get('source_type', 'web')
            quality_scores.append(score)
            source_types.append(source_type)
        
        if not quality_scores:
            return None
        
        # Create improved quality visualization
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
        
        # Quality score histogram
        ax1.hist(quality_scores, bins=8, color='lightblue', alpha=0.7, 
                edgecolor='black', linewidth=1)
        ax1.set_title('Source Quality Distribution', fontsize=16, fontweight='bold')
        ax1.set_xlabel('Credibility Score', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Number of Sources', fontsize=12, fontweight='bold')
        ax1.grid(axis='y', alpha=0.3)
        
        # Add quality labels
        ax1.axvline(x=0.7, color='green', linestyle='--', alpha=0.7, label='High Quality')
        ax1.axvline(x=0.5, color='orange', linestyle='--', alpha=0.7, label='Medium Quality')
        ax1.axvline(x=0.3, color='red', linestyle='--', alpha=0.7, label='Low Quality')
        ax1.legend()
        
        # Source type pie chart
        type_counts = Counter(source_types)
        colors = sns.color_palette("Set3", len(type_counts))
        wedges, texts, autotexts = ax2.pie(type_counts.values(), labels=type_counts.keys(), 
                                          autopct='%1.1f%%', startangle=90, colors=colors)
        ax2.set_title('Source Type Distribution', fontsize=16, fontweight='bold')
        
        # Improve pie chart text
        for autotext in autotexts:
            autotext.set_color('black')
            autotext.set_fontweight('bold')
        
        plt.tight_layout()
        
        # Save chart
        filename = "source_quality_analysis.png"
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()
        
        return filepath
    
    def generate_research_metrics_dashboard(self, result):
        """Generate comprehensive research metrics dashboard"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        
        # Metric 1: Quality Score Gauge
        quality_score = result.get('quality_score', 0.5)
        ax1.pie([quality_score, 1-quality_score], labels=['Quality', 'Remaining'], 
               colors=['green', 'lightgray'], startangle=90, counterclock=False)
        ax1.set_title(f'Quality Score: {quality_score:.2f}', fontsize=14, fontweight='bold')
        
        # Metric 2: Source Count
        sources_count = result.get('sources_count', 0)
        categories = ['Sources Found', 'Target (10)']
        values = [sources_count, max(10-sources_count, 0)]
        ax2.bar(categories, [sources_count, 10], color=['blue', 'lightgray'], alpha=0.7)
        ax2.set_title('Sources Analysis', fontsize=14, fontweight='bold')
        ax2.set_ylabel('Count')
        
        # Metric 3: Key Points
        key_points_count = len(result.get('summary', []))
        ax3.bar(['Key Points'], [key_points_count], color='orange', alpha=0.7)
        ax3.set_title('Research Insights', fontsize=14, fontweight='bold')
        ax3.set_ylabel('Count')
        
        # Metric 4: Category Distribution (placeholder)
        category = result.get('category', 'Unknown')
        categories = ['Science', 'Technology', 'Medical', 'Mathematics', 'Historical']
        values = [1 if cat in category else 0 for cat in categories]
        ax4.bar(categories, [1, 1, 1, 1, 1], color='lightgray', alpha=0.3)
        if category in categories:
            idx = categories.index(category)
            ax4.bar([categories[idx]], [1], color='red', alpha=0.8)
        ax4.set_title('Research Category', fontsize=14, fontweight='bold')
        ax4.set_xticklabels(categories, rotation=45)
        
        plt.suptitle('Research Analysis Dashboard', fontsize=18, fontweight='bold')
        plt.tight_layout()
        
        # Save dashboard
        filename = "research_dashboard.png"
        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()
        
        return filepath
