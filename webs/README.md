# 🕸️ Website Link Structure Analyzer

A comprehensive data science project that analyzes website link structures using advanced network analysis techniques and creates interactive visualizations.

## 🚀 Features

### Core Analysis
- **Web Scraping**: Extract internal links using BeautifulSoup and Requests
- **Network Analysis**: Build directed graphs using NetworkX
- **PageRank Analysis**: Identify most important pages
- **Link Metrics**: Comprehensive statistics and insights

### Visualizations
- **Interactive Network Graph**: PyVis visualization with node sizing and coloring
- **Plotly Dashboard**: Multi-panel analysis dashboard
- **Statistical Charts**: Link distributions, degree analysis, and more
- **Streamlit Web App**: Interactive web interface

### Data Science Techniques
- Network density analysis
- Centrality measures (degree, PageRank)
- Clustering coefficient calculation
- Link pattern analysis

## 📦 Installation

1. **Clone or download the project files**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## 🎯 Usage

### Option 1: Streamlit Web App (Recommended)
```bash
streamlit run streamlit_app.py
```
Then open your browser to `http://localhost:8501`

### Option 2: Command Line Analysis
```bash
python run_analysis.py
```

### Option 3: Custom Analysis
```python
from link_analyzer import WebsiteLinkAnalyzer

# Initialize analyzer
analyzer = WebsiteLinkAnalyzer("https://www.scrapingbee.com/blog/")

# Scrape links
analyzer.scrape_links(max_pages=30)

# Create visualizations
analyzer.create_network_visualization()
dashboard = analyzer.create_plotly_dashboard()
dashboard.show()

# Get analysis results
analysis = analyzer.analyze_link_structure()
print(f"Total links: {analysis['total_links']}")
```

## 🎨 Visualizations

### 1. Interactive Network Graph
- **Node Size**: Based on total degree (incoming + outgoing links)
- **Node Color**: Intensity based on PageRank score
- **Interactive**: Drag nodes, zoom, hover for details

### 2. Analysis Dashboard
- Link distribution charts
- Top linked pages analysis
- PageRank rankings
- Network density metrics
- Degree distribution histograms

### 3. Data Tables
- Complete link data export
- Top pages by various metrics
- Link text analysis

## 📊 Output Files

The analyzer generates several output files:

- `network_graph.html` - Interactive network visualization
- `analysis_dashboard.html` - Comprehensive dashboard
- `website_links.csv` - Raw link data
- `analysis_report.txt` - Text summary report

## 🔧 Configuration

### Key Parameters
- `max_pages`: Maximum number of pages to scrape (default: 30)
- `base_url`: Starting URL for analysis
- Network visualization settings (node size, colors, physics)

### Recommended Test URL
```
https://www.scrapingbee.com/blog/
```
This blog uses server-side rendering, making it perfect for demonstrating all features.

## 📈 Analysis Metrics

### Network Metrics
- **Network Density**: How interconnected the pages are
- **Average Clustering**: Local connectivity patterns
- **PageRank Scores**: Page importance rankings

### Link Metrics
- Total links analyzed
- Unique pages discovered
- Average links per page
- Most linked pages
- Pages with most outgoing links

### Centrality Measures
- **In-degree**: Number of incoming links
- **Out-degree**: Number of outgoing links
- **PageRank**: Google's page ranking algorithm

## 🛠️ Technical Stack

| Category | Tools/Packages |
|----------|----------------|
| **Language** | Python |
| **Web Scraping** | BeautifulSoup, Requests |
| **Data Analysis** | Pandas, NetworkX |
| **Visualization** | PyVis, Plotly, Matplotlib |
| **Frontend** | Streamlit |

## 📝 Project Structure

```
webs/
├── link_analyzer.py      # Main analyzer class
├── streamlit_app.py      # Web interface
├── run_analysis.py       # Command line script
├── requirements.txt      # Dependencies
├── README.md            # This file
└── output/              # Generated files
    ├── network_graph.html
    ├── analysis_dashboard.html
    ├── website_links.csv
    └── analysis_report.txt
```

## 🎯 Use Cases

1. **SEO Analysis**: Identify link structure issues
2. **Content Strategy**: Find most linked content
3. **Site Architecture**: Understand navigation patterns
4. **Academic Research**: Study web graph properties
5. **Competitive Analysis**: Compare site structures

## 🔍 Example Analysis Results

For `https://www.scrapingbee.com/blog/`:
- **Total Links**: ~200-300 internal links
- **Network Density**: ~0.02-0.05
- **Top Pages**: Homepage, popular blog posts
- **Link Patterns**: Hub-and-spoke structure typical of blogs

## 🚨 Important Notes

- **Respectful Scraping**: Includes delays between requests
- **Error Handling**: Robust error handling for failed requests
- **Memory Efficient**: Processes data in chunks
- **Scalable**: Can handle websites with hundreds of pages

## 🤝 Contributing

Feel free to enhance the project by:
- Adding new visualization types
- Implementing additional network metrics
- Improving the web interface
- Adding export formats

## 📄 License

This project is for educational and research purposes. Please respect website terms of service when scraping.

---

**Happy Analyzing! 🕸️📊**