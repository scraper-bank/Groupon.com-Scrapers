# Groupon Product Search Scraper - Playwright (Python)

This powerful Python-based scraper allows you to efficiently extract search result data from Groupon using the Playwright framework. It is designed to navigate through search listings, handle pagination, and extract comprehensive deal information while utilizing ScrapeOps for robust anti-bot bypass and proxy management.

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

- **Breadcrumbs (array)**: Navigation path including names and URLs.
- **Pagination (object)**: Details on current page, total pages, and next/previous page availability.
- **Products (array)**: List of deals containing titles, images (primary and additional), pricing, and merchant info.
- **Related Searches (array)**: Suggested search terms provided by Groupon.
- **Search Metadata (object)**: Contextual data about the search query and result count.

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install playwright beautifulsoup4
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/playwright/product_search
```

2. Edit the URLs in `scraper/groupon_scraper_product_search_v1.py`:

```python
# In groupon_scraper_product_search_v1.py
url = "https://www.groupon.com/search?query=sofa+sets"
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

- `https://www.groupon.com/search?query=[KEYWORD]`
- `https://www.groupon.com/browse/[CATEGORY]`
- General Groupon search and category result pages.

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters, including concurrency limits and timeout settings.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```python
# ScrapeOps proxy configuration
proxy_url = f"https://proxy.scrapeops.io/v1/?api_key={API_KEY}"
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
| `breadcrumbs` | array | List of navigation links (name and URL) leading to the current page. |
| `pagination` | object | Contains `currentPage`, `totalPages`, and boolean flags for next/prev pages. |
| `products` | array | List of deal objects including title, price, images, and merchant details. |
| `relatedSearches` | array | List of strings or objects representing related search queries. |
| `searchMetadata` | object | Metadata including the original query string and total results found. |

### Field Descriptions

- **breadcrumbs** (array): Contains a list of object items representing the site hierarchy.
- **pagination** (object): Contains nested data regarding the result set's paging state.
- **products** (array): Contains a list of object items, each representing a specific Groupon deal.
- **relatedSearches** (array): Contains a list of object items for suggested alternative queries.
- **searchMetadata** (object): Contains nested data about the search execution context.

### Field Details
- **Products Array**: Each item includes an `additionalImages` array containing `altText` and `url` for product gallery views.
- **Pagination Object**: Includes `hasNextPage` (boolean) to facilitate automated crawling of multiple result pages.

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

The scraper uses **Playwright** to launch a headless browser instance, which allows it to render JavaScript-heavy content that traditional HTML parsers might miss. 

1. **Navigation**: It opens the specified Groupon search URL and waits for the network to become idle.
2. **Stealth**: It utilizes `playwright_stealth` to reduce the chances of being detected as an automated script.
3. **Extraction**: Once the page is loaded, it uses CSS selectors and regex to locate the JSON-LD or internal state objects containing the deal data.
4. **Processing**: It cleans the data, converts relative URLs to absolute URLs using the `make_absolute_url` helper, and detects currency symbols.
5. **Data Saving**: The `DataPipeline` class handles deduplication and appends each batch of results to a JSONL file.

## Error Handling & Troubleshooting

### Troubleshooting
- **Empty Results**: Ensure the `API_KEY` is valid and that Groupon hasn't updated its DOM selectors. Check if the page requires a specific location cookie.
- **Timeouts**: Increase the `timeout` in the Playwright `goto` command if the page loads slowly.
- **IP Blocks**: If you encounter 403 errors, ensure the ScrapeOps Residential Proxy configuration is active.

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

The scraper includes retry logic with configurable retry attempts and exponential backoff, ensuring that transient network issues do not stop the entire scraping process.

## Alternative Implementations

This repository provides multiple implementations for scraping Groupon Product Search pages:

### Python Implementations

- [BeautifulSoup - Product Search](./python/BeautifulSoup/product_search/README.md)
- [Selenium - Product Search](./python/selenium/product_search/README.md)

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