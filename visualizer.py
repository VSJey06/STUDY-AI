import matplotlib.pyplot as plt
import networkx as nx
from wordcloud import WordCloud
import base64
from io import BytesIO
import random

class Visualizer:
    def __init__(self):
        plt.switch_backend('Agg')  # Use non-interactive backend
    
    def concept_map(self, concepts):
        if not concepts or len(concepts) < 2:
            return self._create_placeholder_image("Need at least 2 concepts for concept map")
            
        G = nx.Graph()
        for concept in concepts:
            G.add_node(concept)
        
        # Add some sample relationships
        for i in range(len(concepts)):
            for j in range(i+1, min(i+3, len(concepts))):
                if i != j:
                    G.add_edge(concepts[i], concepts[j])
        
        plt.figure(figsize=(10, 8))
        pos = nx.spring_layout(G)
        nx.draw(G, pos, with_labels=True, node_size=2000, node_color="skyblue", 
                font_size=8, font_weight="bold", alpha=0.8)
        plt.title("Concept Map")
        plt.tight_layout()
        
        return self._fig_to_base64(plt)
    
    def word_cloud(self, text):
        if not text or len(text.strip()) < 10:
            return self._create_placeholder_image("Not enough text for word cloud")
            
        wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
        plt.figure(figsize=(10, 5))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title("Key Terms Word Cloud")
        
        return self._fig_to_base64(plt)
    
    def knowledge_graph(self, concepts):
        if not concepts:
            return "<p>No concepts available for knowledge graph</p>"
            
        # Create a simple HTML representation
        html_content = """
        <div style='background: #f9f9f9; padding: 15px; border-radius: 8px; border: 1px solid #ddd;'>
            <h3 style='margin-top: 0;'>Knowledge Network</h3>
            <div style='display: flex; flex-wrap: wrap; gap: 10px;'>
        """
        
        for concept in concepts:
            color = "#{:06x}".format(random.randint(0, 0xFFFFFF))
            html_content += f"""
                <div style='
                    background: {color}; 
                    color: white; 
                    padding: 8px 12px; 
                    border-radius: 20px; 
                    font-weight: bold;
                    font-size: 12px;
                '>{concept}</div>
            """
        
        html_content += """
            </div>
            <p style='font-size: 12px; color: #666; margin-top: 10px;'>
                This visualization shows key concepts from your materials. 
                The concepts are represented as interconnected nodes in a knowledge network.
            </p>
        </div>
        """
        
        return html_content
    
    def _fig_to_base64(self, plt):
        buf = BytesIO()
        plt.savefig(buf, format='png', bbox_inches='tight', dpi=100)
        buf.seek(0)
        img_str = base64.b64encode(buf.read()).decode('utf-8')
        plt.close()
        return img_str
    
    def _create_placeholder_image(self, message):
        plt.figure(figsize=(8, 4))
        plt.text(0.5, 0.5, message, ha='center', va='center', fontsize=12)
        plt.axis('off')
        return self._fig_to_base64(plt)