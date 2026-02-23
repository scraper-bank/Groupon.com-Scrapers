# Groupon Scrapers - Python

[![Python](https://img.shields.io/badge/Python-3.7+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](../LICENSE)
[![ScrapeOps](https://img.shields.io/badge/ScrapeOps-Integrated-orange.svg)](https://scrapeops.io)

Efficient Python-based web scrapers for extracting product deals, search results, and category data from Groupon using BeautifulSoup, Playwright, and Selenium.

This repository provides a suite of high-performance Python scrapers designed to extract comprehensive data from Groupon. Whether you need to bypass complex JavaScript using Playwright/Selenium or perform high-speed extraction from static pages with BeautifulSoup, these tools are optimized for reliability and integrated with ScrapeOps for seamless proxy rotation and anti-bot bypass.

## 📊 What Data You Can Scrape

These Python scrapers extract data from Groupon.com:

*   **Product Data**: Extract detailed information from individual deal pages, including titles, descriptions, original/discounted prices, merchant details, and fine print.
*   **Product Search**: Scrape search result listings for specific keywords to monitor deal availability and competitor pricing.
*   **Product Category**: Automatically crawl through category-specific landing pages (e.g., "Things To Do", "Goods") to collect all available local and national deals.

## 📁 Scraper Structure

Each scraper type in the Groupon repository follows this structure:

```
{framework}/
├── product_data/
│   ├── scraper/
│   │   └── groupon_scraper_product_data_v1.py
│   ├── example-data/
│   │   └── product_data.json
│   └── README.md
├── product_search/
│   ├── scraper/
│   │   └── groupon_scraper_product_search_v1.py
│   ├── example-data/
│   │   └── product_search.json
│   └── README.md
├── product_category/
│   ├── scraper/
│   │   └── groupon_scraper_product_category_v1.py
│   ├── example-data/
│   │   └── product_category.json
│   └── README.md
├── reviews/          # Coming soon
└── sellers/          # Coming soon
```

Each scraper directory contains:
- `scraper/` - Implementation files
- `example-data/` - Sample JSON output files
- `README.md` - Detailed documentation for that scraper

## 🚀 Features

- **Multiple Framework Support**: BeautifulSoup, Playwright, Selenium
- **Production-Ready**: Battle-tested scrapers with error handling and retry logic
- **Anti-Bot Protection**: Optional ScrapeOps support that may help with proxy rotation and request optimization
- **Comprehensive Data Extraction**: Product data, search results, and category listings
- **JSONL Output Format**: Efficient, line-by-line JSON output for easy processing
- **Well-Documented**: Detailed READMEs for each scraper with examples and troubleshooting
- **Active Maintenance**: Regular updates to handle Groupon's changing HTML structure

## 📋 Requirements

- **Python**: Python 3.7 or higher
- **pip**: pip
- **ScrapeOps API Key**: Free tier available at [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)
- **Virtual Environment** (recommended): For dependency isolation

## 🎯 Quick Start

1. **Choose a framework** based on your needs (see comparison below)
2. **Navigate to the framework directory** and follow its README for setup
3. **Get your ScrapeOps API key** from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

For framework-specific setup and usage, see:
- [BeautifulSoup](./BeautifulSoup/README.md)
- [Playwright](./playwright/README.md)
- [Selenium](./selenium/README.md)

## 📚 Supported Frameworks

| Framework | Type | Best For | Performance | Complexity | JavaScript Support |
|-----------|------|----------|-------------|------------|-------------------|
| BeautifulSoup | HTTP | Static pages, SEO content | Fast | Easy | No |
| Playwright | Browser | Modern JS-heavy pages | Medium | Medium | Yes |
| Selenium | Browser | Legacy automation, UI testing | Slow | Medium | Yes |

### Framework Documentation

- **BeautifulSoup**: [README](./BeautifulSoup/README.md) | [Official Docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- **Playwright**: [README](./playwright/README.md) | [Official Docs](https://playwright.dev/)
- **Selenium**: [README](./selenium/README.md) | [Official Docs](https://www.selenium.dev/documentation/)

## 🛡️ Anti-Bot Protection

All scrapers can integrate with **ScrapeOps** to help handle Groupon's anti-bot measures:

- **Proxy Rotation**: May help distribute requests across multiple IP addresses
- **Request Header Optimization**: May optimize headers to reduce detection
- **Rate Limiting Management**: Built-in rate limiting and retry logic

**Note**: Anti-bot measures vary by site and may change over time. CAPTCHA challenges may occur and cannot be guaranteed to be resolved automatically. Using proxies and browser automation can help reduce blocking, but effectiveness depends on the target site's specific anti-bot measures.

**Free Tier Available**: ScrapeOps offers a generous free tier perfect for testing and small-scale scraping.

Get your API key at [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

## 📦 Output Format

All scrapers output data in **JSONL format** (one JSON object per line):

- **Efficient**: Each line is a complete JSON object
- **Streamable**: Process line-by-line without loading entire file
- **Database-Friendly**: Easy to import into databases
- **Large Dataset Support**: Handles millions of records efficiently

Example output file: `groupon_com_product_page_scraper_data_20260114_120000.jsonl`

## 🤔 Choosing the Right Framework

Choosing the right Python framework depends on your specific Groupon scraping requirements:

*   **Use BeautifulSoup** when speed is your priority and the data is available in the initial HTML source. It is the most resource-efficient method and works great for bulk scraping of static deal links.
*   **Use Playwright** for modern, high-performance browser automation. It is faster than Selenium and handles Groupon's dynamic content, lazy-loading images, and interactive elements (like clicking "Show More") much more reliably.
*   **Use Selenium** if you have existing legacy infrastructure or require specific browser plugins. While slower than Playwright, it is the industry standard for general browser automation.
*   **Performance vs. Capability**: HTTP-based scrapers (BeautifulSoup) can handle 10x more requests per second than browser-based scrapers, but they cannot execute JavaScript. If Groupon serves "blank" pages that populate data via JS, you must use Playwright or Selenium.

## ⚠️ Common Issues & Solutions

*   **Installation Problems**: Ensure you run `pip install -r requirements.txt`. For Playwright, remember to run `playwright install` to download the required browser binaries.
*   **Anti-Bot Blocking**: Groupon uses sophisticated bot detection. If you receive 403 Forbidden errors, ensure you are using the ScrapeOps proxy integration and rotating your User-Agents.
*   **Selector Changes**: Web scrapers are fragile. If data returns as `null`, Groupon likely updated their CSS classes. Check the `scraper/` files and update the selectors.
*   **Dependency Conflicts**: Always use a Python Virtual Environment (`python -m venv venv`) to avoid version mismatches between libraries like `urllib3` or `selenium`.
*   **Timeout Issues**: Browser automation can be slow. Increase the `timeout` settings in your Playwright or Selenium scripts if pages are loading slowly due to high-resolution deal images.

## 🔗 Alternative Implementations

This repository also provides Node.js implementations:

- [Node.js Scrapers](../node/README.md)

## 📖 Best Practices

1. **Use Virtual Environments**: Isolate dependencies per project
2. **Respect Rate Limits**: Use appropriate delays and concurrency settings
3. **Monitor ScrapeOps Usage**: Track your API usage in the ScrapeOps dashboard
4. **Handle Errors Gracefully**: Implement proper error handling and logging
5. **Validate URLs**: Ensure URLs are valid Groupon pages before scraping
6. **Update Selectors Regularly**: Groupon may change HTML structure
7. **Test Regularly**: Test scrapers regularly to catch breaking changes early
8. **Handle Missing Data**: Some products may not have all fields; handle null values appropriately
9. **Browser Management**: For browser automation, ensure proper cleanup and resource management
10. **Use JSONL Format**: Efficient for large datasets and streaming processing

## 📚 Resources & Documentation

### Framework Documentation
- **BeautifulSoup Documentation**: [https://www.crummy.com/software/BeautifulSoup/bs4/doc/](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- **Playwright Python Documentation**: [https://playwright.dev/python/docs/intro](https://playwright.dev/python/docs/intro)
- **Selenium Python Documentation**: [https://selenium-python.readthedocs.io/](https://selenium-python.readthedocs.io/)

### External Resources
- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Python Documentation**: https://docs.python.org/3/

### Project Resources
- **Root README**: [../README.md](../README.md) - Overview of all implementations
- **Framework READMEs**: See individual framework directories for specific guides
- **Scraper READMEs**: See individual scraper directories for detailed documentation

## ⚖️ License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Groupon's Terms of Service and robots.txt when using these scrapers.

See [LICENSE](../LICENSE) for full license details.

## ⚠️ Disclaimer

This software is provided for educational and commercial purposes. Users are responsible for ensuring their use complies with:

- Groupon's Terms of Service
- Groupon's robots.txt
- Applicable laws and regulations
- Rate limiting and respectful scraping practices

The authors and contributors are not responsible for any misuse of this software.