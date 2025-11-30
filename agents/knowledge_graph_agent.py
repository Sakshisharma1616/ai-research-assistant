import networkx as nx
import matplotlib.pyplot as plt
import json
from typing import Dict, List, Tuple
import re
from collections import defaultdict

class KnowledgeGraphAgent:
    def __init__(self):
        self.concept_patterns = [
            r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\b',  # Proper nouns
            r'\b(\w+ing|\w+tion|\w+ism|\w+ity)\b',     # Technical terms
        ]
        self.relationship_patterns = [
            ('causes', r'(\w+)\s+(?:causes?|leads?\s+to|results?\s+in)\s+(\w+)'),
            ('enables', r'(\w+)\s+(?:enables?|allows?|facilitates?)\s+(\w+)'),
            ('requires', r'(\w+)\s+(?:requires?|needs?|depends?\s+on)\s+(\w+)'),
            ('improves', r'(\w+)\s+(?:improves?|enhances?|increases?)\s+(\w+)'),
            ('part_of', r'(\w+)\s+(?:is\s+part\s+of|belongs\s+to|component\s+of)\s+(\w+)')
        ]
    
    def generate_knowledge_graph(self, research_data: List[Dict], topic: str) -> Dict:
        """Generate knowledge graph from research data"""
        try:
            # Extract concepts and relationships
            concepts = self._extract_concepts(research_data, topic)
            relationships = self._extract_relationships(research_data)
            
            # Build graph
            graph = nx.DiGraph()
            
            # Add nodes (concepts)
            for concept, weight in concepts.items():
                graph.add_node(concept, weight=weight, type='concept')
            
            # Add edges (relationships)
            for rel_type, source, target, confidence in relationships:
                if source in concepts and target in concepts:
                    graph.add_edge(source, target, 
                                 relationship=rel_type, 
                                 confidence=confidence)
            
            # Generate visualizations
            concept_map = self._create_concept_map(graph, topic)
            timeline = self._create_evolution_timeline(research_data, topic)
            similarity_clusters = self._create_similarity_clusters(research_data)
            
            return {
                'graph_data': self._graph_to_dict(graph),
                'concept_map': concept_map,
                'evolution_timeline': timeline,
                'similarity_clusters': similarity_clusters,
                'statistics': {
                    'total_concepts': len(concepts),
                    'total_relationships': len(relationships),
                    'graph_density': nx.density(graph),
                    'central_concepts': self._get_central_concepts(graph)
                }
            }
            
        except Exception as e:
            return {'error': f"Knowledge graph generation failed: {str(e)}"}
    
    def _extract_concepts(self, research_data: List[Dict], topic: str) -> Dict[str, float]:
        """Extract key concepts with importance weights"""
        concept_counts = defaultdict(int)
        
        # Add main topic as primary concept
        concept_counts[topic.title()] = 10
        
        for source in research_data:
            text = source.get('text', '')
            
            # Extract concepts using patterns
            for pattern in self.concept_patterns:
                matches = re.findall(pattern, text, re.IGNORECASE)
                for match in matches:
                    if isinstance(match, tuple):
                        match = match[0]
                    
                    concept = match.strip().title()
                    if len(concept) > 2 and concept.lower() not in ['the', 'and', 'for', 'with']:
                        concept_counts[concept] += 1
        
        # Convert to weights (normalize by max count)
        max_count = max(concept_counts.values()) if concept_counts else 1
        concepts = {concept: count/max_count for concept, count in concept_counts.items() 
                   if count >= 2}  # Filter low-frequency concepts
        
        return dict(sorted(concepts.items(), key=lambda x: x[1], reverse=True)[:50])
    
    def _extract_relationships(self, research_data: List[Dict]) -> List[Tuple]:
        """Extract relationships between concepts"""
        relationships = []
        
        for source in research_data:
            text = source.get('text', '')
            
            for rel_type, pattern in self.relationship_patterns:
                matches = re.findall(pattern, text, re.IGNORECASE)
                for match in matches:
                    if len(match) == 2:
                        source_concept = match[0].strip().title()
                        target_concept = match[1].strip().title()
                        confidence = 0.8  # Base confidence
                        
                        relationships.append((rel_type, source_concept, target_concept, confidence))
        
        return relationships[:100]  # Limit to top 100 relationships
    
    def _create_concept_map(self, graph: nx.DiGraph, topic: str) -> str:
        """Create ASCII concept map"""
        try:
            # Get most important nodes
            central_nodes = sorted(graph.nodes(data=True), 
                                 key=lambda x: x[1].get('weight', 0), 
                                 reverse=True)[:15]
            
            concept_map = f"{topic}\n"
            concept_map += "├── Core Concepts\n"
            
            for i, (node, data) in enumerate(central_nodes[:8]):
                prefix = "│   ├── " if i < 7 else "│   └── "
                concept_map += f"{prefix}{node}\n"
                
                # Add related concepts
                neighbors = list(graph.neighbors(node))[:3]
                for j, neighbor in enumerate(neighbors):
                    sub_prefix = "│   │   ├── " if j < len(neighbors)-1 else "│   │   └── "
                    concept_map += f"{sub_prefix}{neighbor}\n"
            
            concept_map += "└── Relationships\n"
            
            # Add key relationships
            edges = list(graph.edges(data=True))[:5]
            for i, (source, target, data) in enumerate(edges):
                prefix = "    ├── " if i < len(edges)-1 else "    └── "
                rel_type = data.get('relationship', 'related_to')
                concept_map += f"{prefix}{source} --{rel_type}--> {target}\n"
            
            return concept_map
            
        except Exception as e:
            return f"Concept map generation failed: {str(e)}"
    
    def _create_evolution_timeline(self, research_data: List[Dict], topic: str) -> List[Dict]:
        """Create evolution timeline from research data"""
        timeline_events = []
        
        # Extract year mentions and associated developments
        for source in research_data:
            text = source.get('text', '')
            
            # Find year patterns with context
            year_patterns = [
                r'(?:in\s+)?(\d{4})[,\s]+([^.!?]{20,100})',
                r'([^.!?]{20,100})\s+(?:in\s+)?(\d{4})'
            ]
            
            for pattern in year_patterns:
                matches = re.findall(pattern, text)
                for match in matches:
                    if len(match) == 2:
                        year_str = match[0] if match[0].isdigit() else match[1]
                        context = match[1] if match[0].isdigit() else match[0]
                        
                        try:
                            year = int(year_str)
                            if 1990 <= year <= 2030:  # Reasonable year range
                                timeline_events.append({
                                    'year': year,
                                    'event': context.strip(),
                                    'source': source.get('title', 'Unknown')
                                })
                        except ValueError:
                            continue
        
        # Sort by year and remove duplicates
        timeline_events = sorted(timeline_events, key=lambda x: x['year'])
        return timeline_events[:20]  # Top 20 events
    
    def _create_similarity_clusters(self, research_data: List[Dict]) -> List[Dict]:
        """Create similarity clusters of sources"""
        clusters = []
        
        # Simple clustering based on common keywords
        keyword_sources = defaultdict(list)
        
        for i, source in enumerate(research_data):
            text = source.get('text', '').lower()
            title = source.get('title', '').lower()
            
            # Extract keywords
            keywords = re.findall(r'\b\w{4,}\b', text + ' ' + title)
            common_keywords = [kw for kw in keywords if keywords.count(kw) > 1]
            
            for keyword in set(common_keywords[:10]):  # Top 10 keywords per source
                keyword_sources[keyword].append({
                    'index': i,
                    'title': source.get('title', f'Source {i+1}'),
                    'url': source.get('url', '')
                })
        
        # Create clusters from keywords with multiple sources
        for keyword, sources in keyword_sources.items():
            if len(sources) >= 2:
                clusters.append({
                    'theme': keyword.title(),
                    'sources': sources,
                    'size': len(sources)
                })
        
        return sorted(clusters, key=lambda x: x['size'], reverse=True)[:10]
    
    def _get_central_concepts(self, graph: nx.DiGraph) -> List[str]:
        """Get most central concepts in the graph"""
        try:
            centrality = nx.degree_centrality(graph)
            return sorted(centrality.keys(), key=lambda x: centrality[x], reverse=True)[:10]
        except:
            return list(graph.nodes())[:10]
    
    def _graph_to_dict(self, graph: nx.DiGraph) -> Dict:
        """Convert NetworkX graph to dictionary format"""
        return {
            'nodes': [
                {
                    'id': node,
                    'weight': data.get('weight', 0.5),
                    'type': data.get('type', 'concept')
                }
                for node, data in graph.nodes(data=True)
            ],
            'edges': [
                {
                    'source': source,
                    'target': target,
                    'relationship': data.get('relationship', 'related'),
                    'confidence': data.get('confidence', 0.5)
                }
                for source, target, data in graph.edges(data=True)
            ]
        }
    
    def save_graph_visualization(self, graph_data: Dict, output_path: str):
        """Save graph visualization as image"""
        try:
            graph = nx.DiGraph()
            
            # Add nodes and edges from graph_data
            for node in graph_data['nodes'][:20]:  # Limit for readability
                graph.add_node(node['id'], weight=node['weight'])
            
            for edge in graph_data['edges'][:30]:  # Limit edges
                graph.add_edge(edge['source'], edge['target'])
            
            # Create visualization
            plt.figure(figsize=(12, 8))
            pos = nx.spring_layout(graph, k=1, iterations=50)
            
            # Draw nodes
            node_sizes = [graph.nodes[node].get('weight', 0.5) * 1000 for node in graph.nodes()]
            nx.draw_networkx_nodes(graph, pos, node_size=node_sizes, 
                                 node_color='lightblue', alpha=0.7)
            
            # Draw edges
            nx.draw_networkx_edges(graph, pos, alpha=0.5, arrows=True)
            
            # Draw labels
            nx.draw_networkx_labels(graph, pos, font_size=8)
            
            plt.title("Knowledge Graph Visualization")
            plt.axis('off')
            plt.tight_layout()
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            plt.close()
            
            return output_path
            
        except Exception as e:
            return f"Visualization failed: {str(e)}"
