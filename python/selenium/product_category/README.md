# Groupon Product Category Scraper - Selenium (Python)

This powerful Python scraper is designed to extract comprehensive deal listings from Groupon category and browse pages using Selenium and Undetected Chromedriver. It leverages the ScrapeOps Residential Proxy network to navigate Groupon's anti-bot protections, allowing you to collect structured product data, pricing, and category hierarchies at scale.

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

- **appliedFilters (array)**: List of active filters applied to the current view (e.g., category slug).
- **bannerImage (string)**: URL of the category header or promotional banner image.
- **breadcrumbs (array)**: Navigation path leading to the current category, including names and URLs.
- **categoryId (string)**: Unique identifier for the Groupon category.
- **categoryName (string)**: The human-readable name of the category (e.g., "Deals on Outdoor Décor").
- **categoryUrl (string)**: The canonical URL of the category being scraped.
- **description (string)**: The SEO or marketing description of the category page.
- **pagination (object)**: Details about total results, current page, and navigation links.
- **products (array)**: Detailed list of deals including:
    - Product Name, ID, and Brand
    - Price and Pre-discount Price (numbers)
    - Ratings (number) and Review Count (integer)
    - Image URLs and Availability status
    - Seller information and Product URLs
- **subcategories (array)**: List of related or child categories available for further navigation.

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install selenium beautifulsoup4 undetected-chromedriver selenium-wire
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/selenium/product_category
```

2. Edit the URLs in `scraper/groupon_scraper_product_category_v1.py`:

```python
# In groupon_scraper_product_category_v1.py
url = "https://www.groupon.com/goods/v1-outdoor-garden-decor"
```

3. Run the scraper:

```bash
python groupon_scraper_product_category_v1.py
```

The scraper will generate a timestamped JSONL file (e.g., `Groupon_com_product_category_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_category.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.groupon.com/goods/[category-slug]`
- `https://www.groupon.com/browse/[location]?category=[category]`
- `https://www.groupon.com/goods/v1-outdoor-garden-decor`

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
- Note: CAPTCHA challenges may occur depending on site behavior and cannot be guaranteed to be resolved automatically.

## Output Schema

The scraper outputs data in JSONL format (one JSON object per line). Each object contains:

| Field | Type | Description |
| :--- | :--- | :--- |
| `appliedFilters` | array | Array of objects containing filter names and values |
| `bannerImage` | string | URL of the primary category banner |
| `breadcrumbs` | array | List of parent categories with names and URLs |
| `categoryId` | string | Internal unique ID for the category |
| `categoryName` | string | Display name of the category |
| `categoryUrl` | string | Full URL of the category page |
| `description` | string | Textual description of the category |
| `pagination` | object | Contains total results, total pages, and current page index |
| `products` | array | List of product/deal objects found on the page |
| `subcategories` | array | Related sub-category links and names |

### Field Descriptions

- **appliedFilters** (array): Contains a list of object items representing active search criteria.
- **bannerImage** (string): The direct image link for the category's hero section.
- **breadcrumbs** (array): Hierarchical navigation links to track the page location.
- **categoryId** (string): The specific UUID or slug identifying the category.
- **categoryName** (string): The title shown at the top of the Groupon page.
- **categoryUrl** (string): The verified URL from which data was pulled.
- **description** (string): Marketing text describing the deals in this section.
- **pagination** (object): Includes fields like `totalResults` (int) and `totalPages` (int).
- **products** (array): Array of deal objects including price, rating, and seller info.
- **subcategories** (array): List of nested category objects for deeper crawling.

### Field Details
The `products` array contains objects with `preDiscountPrice` and `price` as floats, `rating` as a float (0-5 scale), and `reviewCount` as an integer. The `seller` field is a nested object containing the merchant's name and URL.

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

This scraper uses **Selenium** with **Undetected Chromedriver** to mimic a real user session, which is essential for Groupon's JavaScript-heavy interface. 
- **Navigation**: It initializes a Chrome instance configured with ScrapeOps Residential Proxies via `selenium-wire`.
- **Extraction**: It uses a combination of Selenium's `By.CSS_SELECTOR` and `BeautifulSoup` to parse the DOM after the page has fully loaded.
- **Concurrency**: The script uses a `ThreadPoolExecutor` to manage multiple browser instances (thread-local storage) for faster data collection.
- **Processing**: Data is validated via Python `dataclasses` and passed through a `DataPipeline` that handles de-duplication before writing to a JSONL file.

## Error Handling & Troubleshooting

If you encounter issues, check the following:
1. **Timeout Errors**: Groupon pages can be slow. Increase the `WebDriverWait` duration in the code.
2. **Selector Changes**: If fields return empty, Groupon may have updated their class names. Use the debug logs to see the HTML structure.
3. **Proxy Issues**: Ensure your ScrapeOps API key is active and has remaining credits.
4. **Chrome Version**: `undetected_chromedriver` usually handles versioning, but ensure your local Chrome browser is up to date.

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

This repository provides multiple implementations for scraping Groupon Product Category pages:

### Python Implementations

- [BeautifulSoup - Product Category](./python/BeautifulSoup/product_category/README.md)
- [Playwright - Product Category](./python/playwright/product_category/README.md)

### Node.js Implementations

- [Cheerio - Product Category](./node/cheerio-axios/product_category/README.md)
- [Playwright - Product Category](./node/playwright/product_category/README.md)
- [Puppeteer - Product Category](./node/puppeteer/product_category/README.md)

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
- **Example Output**: See `example-data/product_category.json` for sample data structure
- **Scraper Code**: See `scraper/groupon_scraper_product_category_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Groupon's Terms of Service and robots.txt when using this scraper.