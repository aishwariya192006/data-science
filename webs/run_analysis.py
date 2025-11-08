#!/usr/bin/env python3
"""
Quick script to run the website link analysis without Streamlit
"""

from link_analyzer import WebsiteLinkAnalyzer
import webbrowser
import os

def main():
    # Configuration
    url = "https://www.scrapingbee.com/blog/"
    max_pages = 30
    
    print("🕸️ Website Link Structure Analyzer")
    print("=" * 50)
    print(f"Analyzing: {url}")
    print(f"Max pages: {max_pages}")
    print()
    
    # Initialize and run analysis
    analyzer = WebsiteLinkAnalyzer(url)
    
    print("📡 Scraping website links...")
    analyzer.scrape_links(max_pages=max_pages)
    
    # Get basic stats
    df = analyzer.create_dataframe()
    analysis = analyzer.analyze_link_structure()
    
    print(f"✅ Analysis complete!")
    print(f"   - Total links: {analysis['total_links']}")
    print(f"   - Unique pages: {analysis['unique_pages']}")
    print(f"   - Network density: {analysis.get('network_density', 0):.4f}")
    print()
    
    # Create visualizations
    print("🎨 Creating visualizations...")
    
    # Network graph
    network_file = analyzer.create_network_visualization('network_graph.html')
    print(f"   - Network graph: {network_file}")
    
    # Dashboard
    dashboard = analyzer.create_plotly_dashboard()
    dashboard.write_html("analysis_dashboard.html")
    print("   - Dashboard: analysis_dashboard.html")
    
    # Save data and report
    df.to_csv("website_links.csv", index=False)
    print("   - Data saved: website_links.csv")
    
    report = analyzer.generate_report()
    with open("analysis_report.txt", "w", encoding="utf-8") as f:
        f.write(report)
    print("   - Report saved: analysis_report.txt")
    
    print()
    print("🚀 Opening visualizations in browser...")
    
    # Open files in browser
    try:
        webbrowser.open(f"file://{os.path.abspath('network_graph.html')}")
        webbrowser.open(f"file://{os.path.abspath('analysis_dashboard.html')}")
    except:
        print("   Could not open browser automatically")
        print("   Please open the HTML files manually")
    
    print()
    print("📊 Analysis Summary:")
    print("-" * 30)
    
    # Top pages by incoming links
    print("Top 5 most linked pages:")
    for i, (url, count) in enumerate(analysis['most_linked_pages'].head(5).items(), 1):
        short_url = url.split('/')[-1][:50] if '/' in url else url[:50]
        print(f"  {i}. {short_url} ({count} links)")
    
    print()
    print("Top 5 pages with most outgoing links:")
    for i, (url, count) in enumerate(analysis['pages_with_most_outlinks'].head(5).items(), 1):
        short_url = url.split('/')[-1][:50] if '/' in url else url[:50]
        print(f"  {i}. {short_url} ({count} links)")
    
    if 'top_pagerank' in analysis:
        print()
        print("Top 5 pages by PageRank:")
        for i, (url, score) in enumerate(analysis['top_pagerank'][:5], 1):
            short_url = url.split('/')[-1][:50] if '/' in url else url[:50]
            print(f"  {i}. {short_url} (Score: {score:.4f})")
    
    print()
    print("🎉 All done! Check the generated files for detailed analysis.")

if __name__ == "__main__":
    main()