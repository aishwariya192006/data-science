import streamlit as st
import pandas as pd
import networkx as nx
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns
from link_analyzer import WebsiteLinkAnalyzer
import time
from urllib.parse import urlparse
from demo_data import create_demo_data, create_demo_graph

st.set_page_config(
    page_title="Website Link Structure Analyzer",
    page_icon="🕸️",
    layout="wide"
)

st.title("🕸️ Website Link Structure Analyzer")
st.markdown("Analyze website link structures using data science and network analysis")

# Sidebar for input
st.sidebar.header("Configuration")
url_input = st.sidebar.text_input(
    "Website URL", 
    value="https://httpbin.org",
    help="Enter the website URL to analyze"
)

max_pages = st.sidebar.slider(
    "Maximum pages to scrape", 
    min_value=5, 
    max_value=100, 
    value=30,
    help="Limit the number of pages to analyze"
)

analyze_button = st.sidebar.button("🚀 Start Analysis", type="primary")

# Main content
if analyze_button and url_input:
    try:
        # Validate URL
        parsed_url = urlparse(url_input)
        if not parsed_url.scheme or not parsed_url.netloc:
            st.error("Please enter a valid URL with http:// or https://")
            st.stop()
        
        # Initialize analyzer
        with st.spinner("Initializing analyzer..."):
            analyzer = WebsiteLinkAnalyzer(url_input)
        
        # Progress tracking
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Scrape links
        status_text.text("Scraping website links...")
        progress_bar.progress(20)
        
        analyzer.scrape_links(max_pages=max_pages)
        progress_bar.progress(60)
        
        # Create dataframe
        df = analyzer.create_dataframe()
        
        if df.empty:
            st.warning("No links found from the website. Loading demo data instead...")
            st.info("This could be due to network issues or website blocking. Using sample data to demonstrate functionality.")
            
            # Load demo data
            analyzer.links_data = create_demo_data()
            analyzer.graph = create_demo_graph()
            df = analyzer.create_dataframe()
            
            st.success("Demo mode activated! Showing sample website analysis.")
        
        # Analysis
        status_text.text("Performing network analysis...")
        analysis = analyzer.analyze_link_structure()
        progress_bar.progress(80)
        
        # Create visualizations
        status_text.text("Creating visualizations...")
        dashboard_fig = analyzer.create_plotly_dashboard()
        progress_bar.progress(100)
        
        status_text.text("Analysis complete!")
        time.sleep(1)
        status_text.empty()
        progress_bar.empty()
        
        # Display results
        st.success(f"Successfully analyzed {analysis['total_links']} links from {analysis['unique_pages']} pages!")
        
        # Metrics row
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Links", analysis['total_links'])
        
        with col2:
            st.metric("Unique Pages", analysis['unique_pages'])
        
        with col3:
            st.metric("Avg Links/Page", f"{analysis['avg_links_per_page']:.1f}")
        
        with col4:
            st.metric("Network Density", f"{analysis.get('network_density', 0):.3f}")
        
        # Tabs for different views
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📊 Dashboard", 
            "🕸️ Network Graph", 
            "📈 Detailed Analysis", 
            "📋 Data Table", 
            "📄 Report"
        ])
        
        with tab1:
            st.plotly_chart(dashboard_fig, use_container_width=True)
        
        with tab2:
            st.subheader("Interactive Network Visualization")
            
            # Create network visualization
            network_file = analyzer.create_network_visualization('temp_network.html')
            
            # Read and display the HTML file
            with open(network_file, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            st.components.v1.html(html_content, height=600)
            
            st.info("💡 **Network Visualization Guide:**\n"
                   "- **Node size**: Represents total degree (incoming + outgoing links)\n"
                   "- **Node color**: Intensity based on PageRank score\n"
                   "- **Hover**: Shows URL and degree information\n"
                   "- **Drag**: Move nodes around\n"
                   "- **Zoom**: Mouse wheel to zoom in/out")
        
        with tab3:
            st.subheader("Detailed Network Analysis")
            
            # Two columns for analysis
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Top Pages by Incoming Links**")
                incoming_df = pd.DataFrame(
                    list(analysis['most_linked_pages'].head(10).items()),
                    columns=['URL', 'Incoming Links']
                )
                incoming_df['Short URL'] = incoming_df['URL'].apply(
                    lambda x: x.split('/')[-1][:30] if '/' in x else x[:30]
                )
                st.dataframe(incoming_df[['Short URL', 'Incoming Links']], use_container_width=True)
                
                if 'top_pagerank' in analysis:
                    st.write("**Top Pages by PageRank**")
                    pagerank_df = pd.DataFrame(
                        analysis['top_pagerank'][:10],
                        columns=['URL', 'PageRank Score']
                    )
                    pagerank_df['Short URL'] = pagerank_df['URL'].apply(
                        lambda x: x.split('/')[-1][:30] if '/' in x else x[:30]
                    )
                    st.dataframe(pagerank_df[['Short URL', 'PageRank Score']], use_container_width=True)
            
            with col2:
                st.write("**Top Pages by Outgoing Links**")
                outgoing_df = pd.DataFrame(
                    list(analysis['pages_with_most_outlinks'].head(10).items()),
                    columns=['URL', 'Outgoing Links']
                )
                outgoing_df['Short URL'] = outgoing_df['URL'].apply(
                    lambda x: x.split('/')[-1][:30] if '/' in x else x[:30]
                )
                st.dataframe(outgoing_df[['Short URL', 'Outgoing Links']], use_container_width=True)
                
                st.write("**Most Common Link Texts**")
                link_text_df = pd.DataFrame(
                    list(analysis['link_text_analysis'].head(10).items()),
                    columns=['Link Text', 'Frequency']
                )
                st.dataframe(link_text_df, use_container_width=True)
            
            # Network metrics
            st.subheader("Network Metrics")
            metrics_col1, metrics_col2 = st.columns(2)
            
            with metrics_col1:
                st.metric("Network Density", f"{analysis.get('network_density', 0):.4f}")
                st.metric("Average Clustering", f"{analysis.get('avg_clustering', 0):.4f}")
            
            with metrics_col2:
                if len(analyzer.graph.nodes()) > 0:
                    degrees = [d for n, d in analyzer.graph.degree()]
                    st.metric("Max Degree", max(degrees))
                    st.metric("Average Degree", f"{sum(degrees)/len(degrees):.2f}")
        
        with tab4:
            st.subheader("Raw Link Data")
            st.dataframe(df, use_container_width=True)
            
            # Download button
            csv = df.to_csv(index=False)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name=f"link_analysis_{urlparse(url_input).netloc}.csv",
                mime="text/csv"
            )
        
        with tab5:
            st.subheader("Analysis Report")
            report = analyzer.generate_report()
            st.text(report)
            
            # Download report
            st.download_button(
                label="📥 Download Report",
                data=report,
                file_name=f"link_analysis_report_{urlparse(url_input).netloc}.txt",
                mime="text/plain"
            )
    
    except Exception as e:
        st.error(f"An error occurred during analysis: {str(e)}")
        st.info("Please try with a different URL or check your internet connection.")

else:
    # Welcome screen
    st.markdown("""
    ## Welcome to the Website Link Structure Analyzer! 🚀
    
    This tool uses advanced data science techniques to analyze website link structures and provide insights into:
    
    ### 🔍 **Analysis Features:**
    - **Web Scraping**: Extract all internal links from a website
    - **Network Analysis**: Build and analyze link networks using NetworkX
    - **Interactive Visualizations**: PyVis network graphs and Plotly dashboards
    - **PageRank Analysis**: Identify most important pages
    - **Link Metrics**: Comprehensive statistics and insights
    
    ### 📊 **Visualizations Include:**
    - Interactive network graph with node sizing and coloring
    - Link distribution charts
    - PageRank analysis
    - Degree distribution histograms
    - Network density metrics
    
    ### 🛠️ **Technologies Used:**
    - **BeautifulSoup & Requests**: Web scraping
    - **Pandas**: Data analysis
    - **NetworkX**: Network analysis
    - **PyVis**: Interactive network visualization
    - **Plotly**: Interactive dashboards
    - **Streamlit**: Web interface
    
    ### 🎯 **Recommended Test URL:**
    `https://www.scrapingbee.com/blog/`
    
    This blog uses server-side rendering, making it perfect for demonstrating all features of the analyzer.
    
    **👈 Enter a URL in the sidebar and click "Start Analysis" to begin!**
    """)
    
    # Example results preview
    st.subheader("📸 Preview of Analysis Results")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("""
        **Network Graph Features:**
        - Node size = Total degree
        - Node color = PageRank score
        - Interactive dragging & zooming
        - Hover for detailed info
        """)
    
    with col2:
        st.info("""
        **Dashboard Metrics:**
        - Link distribution analysis
        - Top linked pages
        - PageRank rankings
        - Network density metrics
        """)