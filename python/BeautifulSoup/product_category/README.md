# Groupon Product Category Scraper - BeautifulSoup (Python)

This powerful Python scraper is designed to extract comprehensive deal listings from Groupon category and search pages using the BeautifulSoup library. It efficiently captures product details, pricing, ratings, and hierarchical metadata while leveraging ScrapeOps for enhanced request management and anti-bot bypass.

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

- **appliedFilters (array)**: List of active filters applied to the current view.
- **bannerImage**: URL of the category header or promotional banner image.
- **breadcrumbs (array)**: Navigation path showing the category hierarchy.
- **categoryId**: Unique identifier for the specific Groupon category.
- **categoryName**: The display name of the category (e.g., "Deals on Outdoor Décor").
- **categoryUrl**: The canonical URL of the category page.
- **description**: SEO description or introductory text for the category.
- **pagination (object)**: Details including `currentPage`, `totalResults`, and navigation links.
- **products (array)**: List of deals containing names, prices, pre-discount prices, ratings, review counts, and product IDs.
- **subcategories (array)**: Related sub-categories available for further filtering.

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install -r requirements.txt
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/beautifulsoup/product_category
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
- `https://www.groupon.com/local/[category-name]`
- `https://www.groupon.com/browse/[location]?category=[category]`

**Examples:**
- `https://www.groupon.com/goods/v1-outdoor-garden-decor`
- `https://www.groupon.com/goods`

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
| `appliedFilters` | array | Array of objects containing `filterName` and `filterValue`. |
| `bannerImage` | string | URL of the category's top banner image. |
| `breadcrumbs` | array | Array of objects with `name` and `url` for site navigation. |
| `categoryId` | string | Unique GUID for the category. |
| `categoryName` | string | Human-readable name of the category. |
| `categoryUrl` | string | Absolute URL of the scraped page. |
| `description` | string | Textual description of the category deals. |
| `pagination` | object | Contains `currentPage`, `totalPages`, and `totalResults`. |
| `products` | array | List of product objects including price, brand, and rating. |
| `subcategories` | array | List of related sub-category links and names. |

### Field Descriptions

- **appliedFilters** (array): Contains a list of object items representing active search/category filters.
- **bannerImage** (string): High-resolution image URL used for the category header.
- **breadcrumbs** (array): Contains a list of object items showing the path from Home to the current category.
- **categoryId** (string): The internal UUID used by Groupon to identify this product group.
- **categoryName** (string): The title of the page or category (e.g., Deals on Outdoor Décor).
- **categoryUrl** (string): The full absolute URL of the Groupon page.
- **description** (string): Short marketing text describing the types of deals found in this category.
- **pagination** (object): Contains nested data regarding result counts and page navigation.
- **products** (array): Contains a list of object items, each representing an individual deal with its price and metadata.
- **subcategories** (array): Contains a list of object items for narrowing down the search.

### Field Details
The `products` array contains objects with:
- `productId`: Unique ID for the deal.
- `price`: Current sale price (number).
- `preDiscountPrice`: Original price before savings (number).
- `rating`: Average user rating (number).
- `reviewCount`: Total number of reviews (integer).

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

This scraper uses **BeautifulSoup** and **Requests** to fetch and parse the HTML content of Groupon category pages.
1. **Request Phase**: It sends a request to the Groupon URL via the ScrapeOps Proxy API to mask the scraper's identity and handle rotation.
2. **Parsing Phase**: The HTML is loaded into BeautifulSoup. The scraper looks for specific CSS selectors and internal JSON data structures (often found in `<script>` tags) that Groupon uses to populate its grid.
3. **Data Extraction**: It iterates through the product grid to extract deal specifics (price, discount, rating) and captures category-wide metadata (breadcrumbs, total results).
4. **Processing**: Relative URLs are converted to absolute URLs using the `make_absolute_url` utility.
5. **Storage**: Data is validated against a Python `dataclass` and saved into a JSONL file for persistence.

## Error Handling & Troubleshooting

- **Missing Selectors**: If Groupon updates its layout, specific fields may return null. Check the logs to identify which selectors are failing.
- **Rate Limiting**: If you receive 403 or 429 errors, ensure your ScrapeOps API key is valid and consider increasing the retry count in the configuration.
- **Empty Results**: Some categories are location-dependent. Ensure the URL provided contains results for a general or specific geographic area.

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

- [Playwright - Product Category](./python/playwright/product_category/README.md)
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

The scraper supports concurrent requests using `ThreadPoolExecutor`. See the scraper code for configuration options.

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