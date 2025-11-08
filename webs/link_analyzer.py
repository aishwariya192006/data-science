import requests
from bs4 import BeautifulSoup
import pandas as pd
import networkx as nx
from pyvis.network import Network
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns
from urllib.parse import urljoin, urlparse
import re
from collections import Counter
import time

class WebsiteLinkAnalyzer:
    def __init__(self, base_url):
        self.base_url = base_url
        self.domain = urlparse(base_url).netloc
        self.links_data = []
        self.graph = nx.DiGraph()
        
    def scrape_links(self, max_pages=50):
        """Scrape links from the website"""
        visited = set()
        to_visit = [self.base_url]
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        while to_visit and len(visited) < max_pages:
            current_url = to_visit.pop(0)
            if current_url in visited:
                continue
                
            try:
                print(f"Scraping: {current_url}")
                response = requests.get(current_url, headers=headers, timeout=15)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.content, 'html.parser')
                visited.add(current_url)
                
                # Extract page info
                title = soup.find('title')
                title_text = title.text.strip() if title else "No Title"
                
                # Find all links with multiple selectors
                links = soup.find_all('a', href=True)
                
                page_links_found = 0
                for link in links:
                    href = link.get('href', '').strip()
                    if not href or href.startswith('#') or href.startswith('javascript:'):
                        continue
                        
                    full_url = urljoin(current_url, href)
                    parsed_url = urlparse(full_url)
                    
                    # Clean URL (remove fragments and query params for comparison)
                    clean_url = f"{parsed_url.scheme}://{parsed_url.netloc}{parsed_url.path}"
                    
                    # Filter internal links (same domain or subdomain)
                    if (parsed_url.netloc == self.domain or 
                        parsed_url.netloc.endswith('.' + self.domain) or
                        self.domain.endswith('.' + parsed_url.netloc)):
                        
                        link_text = link.get_text(strip=True)[:100]  # Limit text length
                        
                        self.links_data.append({
                            'source_url': current_url,
                            'source_title': title_text,
                            'target_url': clean_url,
                            'link_text': link_text or 'No text',
                            'link_length': len(link_text)
                        })
                        
                        # Add to graph
                        self.graph.add_edge(current_url, clean_url, 
                                          link_text=link_text, weight=1)
                        
                        page_links_found += 1
                        
                        # Add new URLs to visit
                        if (clean_url not in visited and clean_url not in to_visit and 
                            len(to_visit) < max_pages * 2):  # Limit queue size
                            to_visit.append(clean_url)
                
                print(f"  Found {page_links_found} internal links")
                time.sleep(0.5)  # Be respectful
                
            except Exception as e:
                print(f"Error scraping {current_url}: {e}")
                continue
        
        print(f"Scraping complete. Total links found: {len(self.links_data)}")
    
    def create_dataframe(self):
        """Convert scraped data to pandas DataFrame"""
        return pd.DataFrame(self.links_data)
    
    def analyze_link_structure(self):
        """Perform comprehensive link analysis"""
        df = self.create_dataframe()
        
        analysis = {
            'total_links': len(df),
            'unique_pages': df['source_url'].nunique(),
            'unique_targets': df['target_url'].nunique(),
            'avg_links_per_page': len(df) / df['source_url'].nunique() if df['source_url'].nunique() > 0 else 0,
            'most_linked_pages': df['target_url'].value_counts().head(10),
            'pages_with_most_outlinks': df['source_url'].value_counts().head(10),
            'link_text_analysis': df['link_text'].value_counts().head(10)
        }
        
        # Network metrics
        if len(self.graph.nodes()) > 0:
            analysis['network_density'] = nx.density(self.graph)
            analysis['avg_clustering'] = nx.average_clustering(self.graph.to_undirected())
            
            # PageRank
            pagerank = nx.pagerank(self.graph)
            analysis['top_pagerank'] = sorted(pagerank.items(), key=lambda x: x[1], reverse=True)[:10]
            
            # Centrality measures
            in_degree = dict(self.graph.in_degree())
            out_degree = dict(self.graph.out_degree())
            analysis['top_in_degree'] = sorted(in_degree.items(), key=lambda x: x[1], reverse=True)[:10]
            analysis['top_out_degree'] = sorted(out_degree.items(), key=lambda x: x[1], reverse=True)[:10]
        
        return analysis
    
    def create_network_visualization(self, output_file='network.html'):
        """Create interactive network visualization using PyVis"""
        net = Network(height="600px", width="100%", bgcolor="#222222", font_color="white")
        
        # Add nodes with size based on degree
        for node in self.graph.nodes():
            in_degree = self.graph.in_degree(node)
            out_degree = self.graph.out_degree(node)
            total_degree = in_degree + out_degree
            
            # Node size based on total degree
            size = max(10, min(50, total_degree * 2))
            
            # Color based on PageRank
            pagerank = nx.pagerank(self.graph)
            color_intensity = pagerank.get(node, 0) * 255
            color = f"rgb({int(color_intensity)}, {int(100 + color_intensity/2)}, {int(150 + color_intensity/3)})"
            
            # Truncate URL for display
            label = node.split('/')[-1][:20] if '/' in node else node[:20]
            
            net.add_node(node, label=label, size=size, color=color, 
                        title=f"URL: {node}<br>In-degree: {in_degree}<br>Out-degree: {out_degree}")
        
        # Add edges
        for edge in self.graph.edges(data=True):
            net.add_edge(edge[0], edge[1], title=edge[2].get('link_text', ''))
        
        # Configure physics
        net.set_options("""
        var options = {
          "physics": {
            "enabled": true,
            "stabilization": {"iterations": 100}
          }
        }
        """)
        
        net.save_graph(output_file)
        return output_file
    
    def create_plotly_dashboard(self):
        """Create comprehensive Plotly dashboard"""
        df = self.create_dataframe()
        analysis = self.analyze_link_structure()
        
        # Create subplots
        fig = make_subplots(
            rows=3, cols=2,
            subplot_titles=('Link Distribution', 'Top Linked Pages', 
                          'PageRank Distribution', 'Link Text Word Cloud Data',
                          'Network Metrics', 'Degree Distribution'),
            specs=[[{"type": "bar"}, {"type": "bar"}],
                   [{"type": "scatter"}, {"type": "bar"}],
                   [{"type": "indicator"}, {"type": "histogram"}]]
        )
        
        # 1. Link distribution by source
        source_counts = df['source_url'].value_counts().head(10)
        fig.add_trace(
            go.Bar(x=source_counts.values, y=[url.split('/')[-1][:30] for url in source_counts.index],
                   orientation='h', name="Outlinks"),
            row=1, col=1
        )
        
        # 2. Top linked pages
        target_counts = df['target_url'].value_counts().head(10)
        fig.add_trace(
            go.Bar(x=target_counts.values, y=[url.split('/')[-1][:30] for url in target_counts.index],
                   orientation='h', name="Inlinks"),
            row=1, col=2
        )
        
        # 3. PageRank scatter
        if 'top_pagerank' in analysis:
            pagerank_data = analysis['top_pagerank'][:20]
            urls = [item[0] for item in pagerank_data]
            scores = [item[1] for item in pagerank_data]
            fig.add_trace(
                go.Scatter(x=list(range(len(urls))), y=scores,
                          mode='markers+lines', name="PageRank",
                          text=[url.split('/')[-1][:20] for url in urls]),
                row=2, col=1
            )
        
        # 4. Link text analysis
        link_text_counts = df['link_text'].value_counts().head(10)
        fig.add_trace(
            go.Bar(x=link_text_counts.values, y=link_text_counts.index,
                   orientation='h', name="Link Text Frequency"),
            row=2, col=2
        )
        
        # 5. Network metrics indicator
        fig.add_trace(
            go.Indicator(
                mode="gauge+number+delta",
                value=analysis.get('network_density', 0) * 100,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "Network Density (%)"},
                gauge={'axis': {'range': [None, 100]},
                       'bar': {'color': "darkblue"},
                       'steps': [{'range': [0, 50], 'color': "lightgray"},
                                {'range': [50, 100], 'color': "gray"}],
                       'threshold': {'line': {'color': "red", 'width': 4},
                                   'thickness': 0.75, 'value': 90}}),
            row=3, col=1
        )
        
        # 6. Degree distribution
        if len(self.graph.nodes()) > 0:
            degrees = [d for n, d in self.graph.degree()]
            fig.add_trace(
                go.Histogram(x=degrees, name="Degree Distribution"),
                row=3, col=2
            )
        
        fig.update_layout(height=1200, showlegend=False, 
                         title_text="Website Link Structure Analysis Dashboard")
        
        return fig
    
    def generate_report(self):
        """Generate comprehensive analysis report"""
        analysis = self.analyze_link_structure()
        df = self.create_dataframe()
        
        report = f"""
# Website Link Structure Analysis Report

## Overview
- **Website**: {self.base_url}
- **Total Links Analyzed**: {analysis['total_links']}
- **Unique Pages**: {analysis['unique_pages']}
- **Unique Target Pages**: {analysis['unique_targets']}
- **Average Links per Page**: {analysis['avg_links_per_page']:.2f}

## Network Metrics
- **Network Density**: {analysis.get('network_density', 0):.4f}
- **Average Clustering Coefficient**: {analysis.get('avg_clustering', 0):.4f}

## Top Pages by Incoming Links
"""
        for i, (url, count) in enumerate(analysis['most_linked_pages'].head(5).items(), 1):
            report += f"{i}. {url} ({count} links)\n"
        
        report += "\n## Top Pages by Outgoing Links\n"
        for i, (url, count) in enumerate(analysis['pages_with_most_outlinks'].head(5).items(), 1):
            report += f"{i}. {url} ({count} links)\n"
        
        if 'top_pagerank' in analysis:
            report += "\n## Top Pages by PageRank\n"
            for i, (url, score) in enumerate(analysis['top_pagerank'][:5], 1):
                report += f"{i}. {url} (Score: {score:.4f})\n"
        
        return report

def main():
    # Test with multiple URLs
    test_urls = [
        "https://www.scrapingbee.com/blog/",
        "https://example.com",
        "https://httpbin.org"
    ]
    
    url = input(f"Enter URL to analyze (or press Enter for {test_urls[0]}): ").strip()
    if not url:
        url = test_urls[0]
    
    analyzer = WebsiteLinkAnalyzer(url)
    
    print("Starting website link structure analysis...")
    
    # Scrape links
    analyzer.scrape_links(max_pages=20)
    
    if not analyzer.links_data:
        print("No links found. Trying alternative scraping...")
        return None
    
    # Create visualizations
    print("Creating network visualization...")
    network_file = analyzer.create_network_visualization()
    
    print("Creating dashboard...")
    dashboard = analyzer.create_plotly_dashboard()
    dashboard.write_html("dashboard.html")
    
    # Generate report
    print("Generating report...")
    report = analyzer.generate_report()
    with open("analysis_report.txt", "w", encoding="utf-8") as f:
        f.write(report)
    
    # Save data
    df = analyzer.create_dataframe()
    df.to_csv("links_data.csv", index=False)
    
    print(f"Analysis complete!")
    print(f"- Network visualization: {network_file}")
    print(f"- Dashboard: dashboard.html")
    print(f"- Report: analysis_report.txt")
    print(f"- Data: links_data.csv")
    
    return analyzer

if __name__ == "__main__":
    analyzer = main()