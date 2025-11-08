import pandas as pd
import networkx as nx

def create_demo_data():
    """Create sample link data for demonstration"""
    demo_links = [
        # Homepage links
        {'source_url': 'https://example.com/', 'source_title': 'Example Domain', 'target_url': 'https://example.com/about', 'link_text': 'About Us', 'link_length': 8},
        {'source_url': 'https://example.com/', 'source_title': 'Example Domain', 'target_url': 'https://example.com/contact', 'link_text': 'Contact', 'link_length': 7},
        {'source_url': 'https://example.com/', 'source_title': 'Example Domain', 'target_url': 'https://example.com/services', 'link_text': 'Services', 'link_length': 8},
        {'source_url': 'https://example.com/', 'source_title': 'Example Domain', 'target_url': 'https://example.com/blog', 'link_text': 'Blog', 'link_length': 4},
        {'source_url': 'https://example.com/', 'source_title': 'Example Domain', 'target_url': 'https://example.com/products', 'link_text': 'Products', 'link_length': 8},
        
        # About page links
        {'source_url': 'https://example.com/about', 'source_title': 'About Us', 'target_url': 'https://example.com/', 'link_text': 'Home', 'link_length': 4},
        {'source_url': 'https://example.com/about', 'source_title': 'About Us', 'target_url': 'https://example.com/team', 'link_text': 'Our Team', 'link_length': 8},
        {'source_url': 'https://example.com/about', 'source_title': 'About Us', 'target_url': 'https://example.com/history', 'link_text': 'Company History', 'link_length': 15},
        {'source_url': 'https://example.com/about', 'source_title': 'About Us', 'target_url': 'https://example.com/contact', 'link_text': 'Contact Us', 'link_length': 10},
        
        # Services page links
        {'source_url': 'https://example.com/services', 'source_title': 'Services', 'target_url': 'https://example.com/', 'link_text': 'Home', 'link_length': 4},
        {'source_url': 'https://example.com/services', 'source_title': 'Services', 'target_url': 'https://example.com/pricing', 'link_text': 'Pricing', 'link_length': 7},
        {'source_url': 'https://example.com/services', 'source_title': 'Services', 'target_url': 'https://example.com/consulting', 'link_text': 'Consulting', 'link_length': 10},
        {'source_url': 'https://example.com/services', 'source_title': 'Services', 'target_url': 'https://example.com/support', 'link_text': 'Support', 'link_length': 7},
        
        # Blog page links
        {'source_url': 'https://example.com/blog', 'source_title': 'Blog', 'target_url': 'https://example.com/', 'link_text': 'Home', 'link_length': 4},
        {'source_url': 'https://example.com/blog', 'source_title': 'Blog', 'target_url': 'https://example.com/blog/post1', 'link_text': 'Latest Post', 'link_length': 11},
        {'source_url': 'https://example.com/blog', 'source_title': 'Blog', 'target_url': 'https://example.com/blog/post2', 'link_text': 'Tech Trends', 'link_length': 11},
        {'source_url': 'https://example.com/blog', 'source_title': 'Blog', 'target_url': 'https://example.com/blog/archive', 'link_text': 'Archive', 'link_length': 7},
        
        # Product pages
        {'source_url': 'https://example.com/products', 'source_title': 'Products', 'target_url': 'https://example.com/', 'link_text': 'Home', 'link_length': 4},
        {'source_url': 'https://example.com/products', 'source_title': 'Products', 'target_url': 'https://example.com/products/software', 'link_text': 'Software', 'link_length': 8},
        {'source_url': 'https://example.com/products', 'source_title': 'Products', 'target_url': 'https://example.com/products/hardware', 'link_text': 'Hardware', 'link_length': 8},
        {'source_url': 'https://example.com/products', 'source_title': 'Products', 'target_url': 'https://example.com/pricing', 'link_text': 'View Pricing', 'link_length': 12},
        
        # Team page links
        {'source_url': 'https://example.com/team', 'source_title': 'Our Team', 'target_url': 'https://example.com/', 'link_text': 'Home', 'link_length': 4},
        {'source_url': 'https://example.com/team', 'source_title': 'Our Team', 'target_url': 'https://example.com/about', 'link_text': 'About', 'link_length': 5},
        {'source_url': 'https://example.com/team', 'source_title': 'Our Team', 'target_url': 'https://example.com/careers', 'link_text': 'Join Us', 'link_length': 7},
        
        # Contact page links
        {'source_url': 'https://example.com/contact', 'source_title': 'Contact', 'target_url': 'https://example.com/', 'link_text': 'Home', 'link_length': 4},
        {'source_url': 'https://example.com/contact', 'source_title': 'Contact', 'target_url': 'https://example.com/support', 'link_text': 'Support Center', 'link_length': 14},
        {'source_url': 'https://example.com/contact', 'source_title': 'Contact', 'target_url': 'https://example.com/locations', 'link_text': 'Our Locations', 'link_length': 13},
        
        # Additional interconnected pages
        {'source_url': 'https://example.com/pricing', 'source_title': 'Pricing', 'target_url': 'https://example.com/', 'link_text': 'Home', 'link_length': 4},
        {'source_url': 'https://example.com/pricing', 'source_title': 'Pricing', 'target_url': 'https://example.com/services', 'link_text': 'Services', 'link_length': 8},
        {'source_url': 'https://example.com/pricing', 'source_title': 'Pricing', 'target_url': 'https://example.com/contact', 'link_text': 'Get Quote', 'link_length': 9},
        
        # Blog posts with cross-links
        {'source_url': 'https://example.com/blog/post1', 'source_title': 'Latest Post', 'target_url': 'https://example.com/blog', 'link_text': 'Back to Blog', 'link_length': 12},
        {'source_url': 'https://example.com/blog/post1', 'source_title': 'Latest Post', 'target_url': 'https://example.com/products', 'link_text': 'Related Products', 'link_length': 16},
        {'source_url': 'https://example.com/blog/post2', 'source_title': 'Tech Trends', 'target_url': 'https://example.com/blog', 'link_text': 'Blog Home', 'link_length': 9},
        {'source_url': 'https://example.com/blog/post2', 'source_title': 'Tech Trends', 'target_url': 'https://example.com/services', 'link_text': 'Our Services', 'link_length': 12},
        
        # Support and additional pages
        {'source_url': 'https://example.com/support', 'source_title': 'Support', 'target_url': 'https://example.com/', 'link_text': 'Home', 'link_length': 4},
        {'source_url': 'https://example.com/support', 'source_title': 'Support', 'target_url': 'https://example.com/contact', 'link_text': 'Contact Support', 'link_length': 15},
        {'source_url': 'https://example.com/support', 'source_title': 'Support', 'target_url': 'https://example.com/faq', 'link_text': 'FAQ', 'link_length': 3},
        
        {'source_url': 'https://example.com/careers', 'source_title': 'Careers', 'target_url': 'https://example.com/', 'link_text': 'Home', 'link_length': 4},
        {'source_url': 'https://example.com/careers', 'source_title': 'Careers', 'target_url': 'https://example.com/team', 'link_text': 'Meet the Team', 'link_length': 13},
        {'source_url': 'https://example.com/careers', 'source_title': 'Careers', 'target_url': 'https://example.com/about', 'link_text': 'About Company', 'link_length': 13},
    ]
    return demo_links

def create_demo_graph():
    """Create sample network graph"""
    G = nx.DiGraph()
    demo_links = create_demo_data()
    
    for link in demo_links:
        G.add_edge(link['source_url'], link['target_url'], 
                  link_text=link['link_text'], weight=1)
    
    return G