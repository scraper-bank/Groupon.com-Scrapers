# Groupon Product Search Scraper - Selenium (Python)

This powerful Selenium-based Python scraper is designed to efficiently extract comprehensive deal and product listing data from Groupon search result pages. Utilizing undetected-chromedriver and ScrapeOps residential proxies, it bypasses sophisticated anti-bot detection to capture real-time pricing, discounts, ratings, and product metadata for market analysis and competitive intelligence.

## Table of Contents

- [What This Scraper Extracts](#what-this-scraper-extracts)
- [Quick Start](#quick-start)
- [Supported URLs](#supported-urls)
- [Configuration](#configuration)
- [Output Schema](#output-schema)
- [Anti-Bot Protection](#anti-bot-protection)
- [How It Works](#how-it-works)
- [Error Handling & Troubleshooting](#error-handling--troubleshooting)
- [Alternative Implementations](#alternative-implementations)

## What This Scraper Extracts

- **Breadcrumbs (array)**: Navigation path including names and URLs (e.g., Home > All Deals).
- **Pagination (object)**: Details on current page, total pages, and navigation availability.
- **Products (array)**: Comprehensive list of deals including:
    - Product Name (string) and Unique ID (string)
    - Price (number) and Pre-discount Price (number)
    - Currency (string)
    - Brand (string) and Seller information (object)
    - Aggregate Ratings (rating value and review count)
    - Badges and Promotions (discount percentages and labels)
    - Primary and Additional Images (URLs and alt text)
    - Product URL (string)
- **Related Searches (array)**: Suggested search terms provided by Groupon.
- **Search Metadata (object)**: Contextual information about the search query and result count.

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install selenium beautifulsoup4 selenium-wire undetected-chromedriver
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/selenium/product_search
```

2. Edit the URLs in `scraper/groupon_scraper_product_search_v1.py`:

```python
# In groupon_scraper_product_search_v1.py
url = "https://www.groupon.com/search?query=patio+furniture"
```

3. Run the scraper:

```bash
python groupon_scraper_product_search_v1.py
```

The scraper will generate a timestamped JSONL file (e.g., `Groupon_com_product_search_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_search.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.groupon.com/search?query={search_term}`
- `https://www.groupon.com/browse/{category}`
- `https://www.groupon.com/occasion/{event}`

Example: `https://www.groupon.com/search?query=massage`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```python
# ScrapeOps proxy configuration
PROXY_CONFIG = {
    'proxy': {
        'http': f'http://scrapeops:{API_KEY}@residential-proxy.scrapeops.io:8181',
        'https': f'http://scrapeops:{API_KEY}@residential-proxy.scrapeops.io:8181',
        'no_proxy': 'localhost:127.0.0.1'
    }
}
```

**ScrapeOps Features:**
- Proxy rotation (may help reduce IP blocking)
- Request header optimization (can help reduce detection)
- Rate limiting management
- Note: CAPTCHA challenges may occur depending on site behavior and cannot be guaranteed to be resolved automatically

## Output Schema

The scraper outputs data in JSONL format (one JSON object per line). Each object contains:

| Field | Type | Description |
| :--- | :--- | :--- |
| `breadcrumbs` | array | Array of objects containing name and URL for site navigation context |
| `pagination` | object | Object containing current page, total pages, and boolean flags for next/prev pages |
| `products` | array | Array of objects containing detailed deal information, pricing, and ratings |
| `relatedSearches` | array | Array of strings or objects representing suggested alternative queries |
| `searchMetadata` | object | Object containing total results found and search-specific identifiers |

### Field Descriptions

- **breadcrumbs** (array): Contains a list of object items representing the hierarchical path to the current page.
- **pagination** (object): Contains nested data such as `currentPage`, `totalPages`, and `hasNextPage`.
- **products** (array): Contains a list of object items, each representing a single deal or product found in results.
- **relatedSearches** (array): Contains a list of object items or strings suggesting similar searches.
- **searchMetadata** (object): Contains nested data about the search execution, such as result counts.

### Field Details
The `products` array contains complex objects. Each product includes a `promotions` array (listing discount types and percentages) and an `aggregateRating` object (containing `ratingValue` and `reviewCount`). Pricing is split into `price` (current) and `preDiscountPrice` (original).

## Anti-Bot Protection

This scraper can integrate with ScrapeOps to help handle Groupon's anti-bot measures:

### Why ScrapeOps?

Groupon may employ various anti-scraping measures including:
- Rate limiting and IP blocking
- Browser fingerprinting
- CAPTCHA challenges (may occur depending on site behavior)
- JavaScript rendering requirements
- Request pattern analysis

### ScrapeOps Integration

The scraper can use ScrapeOps proxy service which may provide:

1. **Proxy Rotation**: May help distribute requests across multiple IP addresses
2. **Request Optimization**: May optimize headers and request patterns to reduce detection
3. **Retry Logic**: Built-in retry mechanism with exponential backoff

**Note**: Anti-bot measures vary by site and may change over time. CAPTCHA challenges may occur and cannot be guaranteed to be resolved automatically. Using proxies and browser automation can help reduce blocking, but effectiveness depends on the target site's specific anti-bot measures.

### Getting Started with ScrapeOps

1. Sign up for a free account at [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)
2. Get your API key from the dashboard
3. Replace `YOUR-API-KEY` in the scraper code
4. The scraper can use ScrapeOps for requests (if configured)

**Free Tier**: ScrapeOps offers a generous free tier perfect for testing and small-scale scraping.

## How It Works

- **Navigation**: Uses `undetected_chromedriver` (Selenium) to open the browser and navigate to Groupon search URLs. This framework is specifically designed to avoid being detected as an automated tool.
- **Concurrency**: Implements a `ThreadPoolExecutor` to handle multiple pages or search terms simultaneously, using thread-local storage for WebDriver instances to ensure thread safety.
- **Extraction**: Combines Selenium's browser automation with BeautifulSoup for fast HTML parsing once the page has loaded and JavaScript has executed.
- **Data Processing**: Uses Python `dataclasses` to structure the scraped data and a `DataPipeline` to handle deduplication and incremental saving to a `.jsonl` file.
- **Proxy Integration**: Routes all traffic through ScrapeOps residential proxies via `selenium-wire` to ensure high success rates and geographic flexibility.

## Error Handling & Troubleshooting

### Troubleshooting
- **TimeoutErrors**: If pages fail to load, check your internet connection or increase the `WebDriverWait` duration in the code.
- **StaleElementReference**: The scraper includes logic to catch `StaleElementReferenceException`; however, ensure the page is fully loaded before extraction.
- **Blocking**: If you receive a 403 Forbidden or a CAPTCHA, ensure your ScrapeOps API key is valid and that you are using residential proxies.

### Debugging

Enable detailed logging:

```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)
```

This will show:
- Request URLs and responses
- Extraction steps
- Parsing errors
- Retry attempts

### Retry Logic

The scraper includes retry logic with configurable retry attempts and exponential backoff.

## Alternative Implementations

This repository provides multiple implementations for scraping Groupon Product Search pages:

### Python Implementations

- [BeautifulSoup - Product Search](./python/BeautifulSoup/product_search/README.md)
- [Playwright - Product Search](./python/playwright/product_search/README.md)

### Node.js Implementations

- [Cheerio - Product Search](./node/cheerio-axios/product_search/README.md)
- [Playwright - Product Search](./node/playwright/product_search/README.md)
- [Puppeteer - Product Search](./node/puppeteer/product_search/README.md)

### Choosing the Right Implementation

**Use BeautifulSoup/Cheerio** when:
- You need fast, lightweight scraping
- JavaScript rendering is not required
- You want minimal dependencies
- You're scraping simple HTML pages

**Use Playwright** when:
- You need modern browser automation with excellent API
- You want built-in waiting and auto-waiting features
- You need cross-browser support (Chromium, Firefox, WebKit)
- You want reliable network interception

**Use Puppeteer** when:
- You only need Chromium/Chrome support
- You want a mature, stable API
- You need Chrome DevTools Protocol features
- You prefer a smaller dependency footprint

**Use Selenium** when:
- You need maximum browser compatibility
- You're working with legacy systems
- You need WebDriver standard compliance
- You want the most widely-used framework


## Performance Considerations

### Concurrency

The scraper supports concurrent requests. See the scraper code for configuration options.

**Recommendations:**
- Start with minimal concurrency for testing
- Gradually increase based on your ScrapeOps plan limits
- Monitor for rate limiting or blocking

### Output Format

Data is saved in JSONL format (one JSON object per line):
- Efficient for large datasets
- Easy to process line-by-line
- Can be imported into databases or data processing tools
- Each line is a complete, valid JSON object

### Memory Usage

The scraper processes data incrementally:
- Products are written to file immediately after extraction
- No need to load entire dataset into memory
- Suitable for scraping large pages

## Best Practices

1. **Respect Rate Limits**: Use appropriate delays and concurrency settings
2. **Monitor ScrapeOps Usage**: Track your API usage in the ScrapeOps dashboard
3. **Handle Errors Gracefully**: Implement proper error handling and logging
4. **Validate URLs**: Ensure URLs are valid Groupon pages before scraping
5. **Update Selectors**: Groupon may change HTML structure; update selectors as needed
6. **Test Regularly**: Test scrapers regularly to catch breaking changes early

## Support & Resources

- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Framework Documentation**: See framework-specific documentation
- **Example Output**: See `example-data/product_search.json` for sample data structure
- **Scraper Code**: See `scraper/groupon_scraper_product_search_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Groupon's Terms of Service and robots.txt when using this scraper.