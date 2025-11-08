from link_analyzer import WebsiteLinkAnalyzer

# Test with a simple URL
analyzer = WebsiteLinkAnalyzer("https://example.com")
analyzer.scrape_links(max_pages=5)

print(f"Links found: {len(analyzer.links_data)}")
for link in analyzer.links_data:
    print(f"  {link['source_url']} -> {link['target_url']}")

if analyzer.links_data:
    df = analyzer.create_dataframe()
    print(f"\nDataFrame shape: {df.shape}")
    print(df.head())
else:
    print("No links found - testing with ScrapingBee blog...")
    
    # Try ScrapingBee blog
    analyzer2 = WebsiteLinkAnalyzer("https://www.scrapingbee.com/blog/")
    analyzer2.scrape_links(max_pages=3)
    print(f"ScrapingBee links found: {len(analyzer2.links_data)}")