# Groupon Product Category Scraper - Playwright (Python)

This powerful Python scraper allows you to extract comprehensive deal listings from Groupon category and search pages. Utilizing the Playwright framework and integrated with ScrapeOps, it efficiently captures product details, pricing, ratings, and category metadata while navigating through Groupon's dynamic content.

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

- **appliedFilters (array)**: List of active filters applied to the current view (e.g., Category, Price Range).
- **bannerImage (string)**: URL of the category header or promotional banner image.
- **breadcrumbs (array)**: Navigation path leading to the current category.
- **categoryId (string)**: Unique identifier for the Groupon category.
- **categoryName (string)**: Human-readable name of the category.
- **categoryUrl (string)**: The canonical URL of the category page.
- **description (string)**: The SEO description or introductory text for the category.
- **pagination (object)**: Details including `totalResults`, `totalPages`, and `nextPageUrl`.
- **products (array)**: List of deal objects containing:
    - Product Name, ID, and URL
    - Price and Pre-discount Price (numbers)
    - Brand and Availability status
    - Ratings and Review counts
    - Image URLs
- **subcategories (array)**: Related sub-groups or sibling categories available for further filtering.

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
cd python/playwright/product_category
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

- `https://www.groupon.com/goods/[category-name]`
- `https://www.groupon.com/browse/[city]?category=[category]`
- `https://www.groupon.com/goods/v1-outdoor-garden-decor`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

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
| `appliedFilters` | array | Array of objects containing filterName and filterValue |
| `bannerImage` | string | URL of the primary category banner |
| `breadcrumbs` | array | List of parent categories with names and URLs |
| `categoryId` | string | Unique GUID for the category |
| `categoryName` | string | The display name of the category |
| `categoryUrl` | string | The full URL of the category |
| `description` | string | Short summary text describing the deals |
| `pagination` | object | Contains currentPage, totalPages, and totalResults |
| `products` | array | List of product objects (name, price, rating, etc.) |
| `subcategories` | array | List of related sub-category links |

### Field Descriptions

- **appliedFilters** (array): Contains a list of object items representing active search refinements.
- **bannerImage** (string): Direct link to the promotional image displayed at the top of the page.
- **breadcrumbs** (array): Hierarchical navigation links to help understand the site structure.
- **categoryId** (string): The internal unique identifier used by Groupon for this specific data set.
- **categoryName** (string): The title of the category (e.g., "Outdoor Décor").
- **categoryUrl** (string): The specific URL used to access this category.
- **description** (string): The marketing or SEO text found on the category landing page.
- **pagination** (object): Metadata regarding the number of items and page navigation.
- **products** (array): A collection of individual deal items, each with price and availability data.
- **subcategories** (array): Navigation nodes for narrower category subsets.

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

This scraper uses **Playwright** for browser automation, which allows it to render JavaScript-heavy components that traditional HTTP clients might miss. 

1. **Initialization**: It launches a headless browser instance and applies `playwright-stealth` to reduce the likelihood of detection.
2. **Navigation**: The scraper visits the specified Groupon category URL using ScrapeOps residential proxies to mask the origin IP.
3. **Extraction**: Once the page loads, it uses Playwright's selection engine to locate the structured data. It extracts category-level metadata (like breadcrumbs and IDs) and then iterates through the product grid to capture individual deal details.
4. **Data Processing**: The raw data is mapped into a `ScrapedData` dataclass. It includes a `DataPipeline` that checks for duplicate items to ensure clean data.
5. **Output**: Extracted items are appended line-by-line into a JSONL file, ensuring memory efficiency even for large categories.

## Error Handling & Troubleshooting

- **Missing Data**: If certain fields are empty, Groupon may have changed its CSS classes. Check the logs for extraction warnings.
- **Timeouts**: If the page fails to load, increase the `timeout` parameter in the Playwright `goto` function or check your proxy connectivity.
- **Blocking**: If you receive 403 or 401 errors, ensure your ScrapeOps API key is valid and that you are using residential proxies.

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
- [Selenium - Product Category](./python/selenium/product_category/README.md)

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