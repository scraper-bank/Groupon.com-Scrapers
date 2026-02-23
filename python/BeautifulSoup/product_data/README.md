# Groupon Product Data Scraper - BeautifulSoup (Python)

This professional-grade Python scraper is designed to extract comprehensive product information from Groupon. Using the BeautifulSoup library and the ScrapeOps Proxy API, it efficiently captures structured data including pricing, ratings, seller details, and product specifications while navigating anti-bot protections.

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

- **Product Identity**: Name, Product ID, and Brand
- **Pricing**: Current Price and Pre-discount (Original) Price (numbers)
- **Ratings**: Aggregate rating values, review counts, and best/worst rating scales
- **Media**: Product images (array of objects with URLs and alt text) and videos
- **Availability**: Stock status and currency (USD)
- **Product Details**: Full description, category hierarchy, and feature lists
- **Seller Information**: Detailed seller metadata (object)
- **Technical Specs**: Specifications and Serial Numbers (arrays)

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
cd python/beautifulsoup/product_data
```

2. Edit the URLs in `scraper/groupon_scraper_product_data_v1.py`:

```python
# In groupon_scraper_product_data_v1.py
url = "https://www.groupon.com/deals/gg-mp-set-of-2-fabric-cover-swivel-bar-stools-adjustable-counter-height-bar-chairs"
```

3. Run the scraper:

```bash
python groupon_scraper_product_data_v1.py
```

The scraper will generate a timestamped JSONL file (e.g., `Groupon_com_product_data_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_data.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.groupon.com/deals/...`
- `https://www.groupon.com/goods/...`
- `https://www.groupon.com/[category]/...`

**Example valid URL:** `https://www.groupon.com/deals/gg-mp-set-of-2-fabric-cover-swivel-bar-stools-adjustable-counter-height-bar-chairs`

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
| `aggregateRating` | object | Object containing nested fields like ratingValue and reviewCount |
| `availability` | string | Current stock status (e.g., "in_stock") |
| `brand` | string | The brand name of the product |
| `category` | string | Breadcrumb or category path |
| `currency` | string | Currency code (e.g., "USD") |
| `description` | string | Full text product description |
| `features` | array | Array of strings highlighting key product features |
| `images` | array | Array of objects containing image URLs and alt text |
| `name` | string | The full title of the product |
| `preDiscountPrice` | number | The original price before any discounts |
| `price` | number | The current purchase price |
| `productId` | string | Unique identifier for the Groupon deal |
| `reviews` | array | List of individual review objects |
| `seller` | object | Object containing merchant details |
| `serialNumbers` | array | Array of objects for specific identifiers |
| `specifications` | array | Array of objects containing technical specs |
| `url` | string | The canonical URL of the product page |
| `videos` | array | Array of video links if available |

### Field Descriptions

- **aggregateRating** (object): Contains nested data including `bestRating`, `ratingValue`, and `reviewCount`.
- **availability** (string): Indicates if the deal is currently available (default: `in_stock`).
- **brand** (string): The manufacturer or brand name (e.g., `CityLove`).
- **category** (string): The hierarchical path (e.g., `Kitchen & Dining Furniture > Bars & Barstools`).
- **currency** (string): The currency used for the transaction (e.g., `USD`).
- **description** (string): Detailed HTML or text content describing the product.
- **features** (array): Contains a list of string items such as "Assembly Required" or "Weight Capacity".
- **images** (array): Contains a list of object items with `url` and `alt_text` keys.
- **name** (string): The descriptive name of the product or deal.
- **preDiscountPrice** (number): Numeric value representing the "Value" or "MSRP".
- **price** (number): Numeric value representing the actual price to pay.
- **productId** (string): The unique UUID or ID assigned by Groupon.
- **reviews** (array): Contains a list of individual customer feedback items.
- **seller** (object): Contains nested data about the third-party merchant or Groupon seller.
- **serialNumbers** (array): Contains a list of object items for SKU or MPN tracking.
- **specifications** (array): Contains a list of object items describing technical dimensions or materials.
- **url** (string): The final absolute URL of the scraped page.
- **videos** (array): Contains a list of video asset items.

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

This scraper uses **Python** and **BeautifulSoup** to extract data through a structured pipeline:
1. **Request Phase**: It sends HTTP requests via the ScrapeOps Proxy API to Groupon URLs.
2. **HTML Parsing**: It utilizes `BeautifulSoup` to parse the DOM. It specifically looks for JSON-LD scripts or specific HTML classes/IDs that contain product metadata.
3. **Data Extraction**: A dedicated `extract_data` function maps HTML elements to a structured `ScrapedData` dataclass. It includes helper functions to handle price parsing (converting strings to floats) and URL normalization (making relative paths absolute).
4. **Data Pipeline**: Extracted items are passed through a `DataPipeline` which checks for duplicates based on `productId` and saves unique items into a `.jsonl` file.
5. **Concurrency**: It uses `ThreadPoolExecutor` to handle multiple product URLs simultaneously, significantly increasing throughput.

## Error Handling & Troubleshooting

- **Missing Selectors**: If Groupon updates their layout, BeautifulSoup may return `None`. The script uses safe extraction methods to prevent crashes.
- **Connection Issues**: The script uses a retry mechanism. If a request fails, it will attempt to re-fetch the page via the proxy.
- **Duplicates**: The `DataPipeline` maintains a set of seen IDs to ensure that even if a URL is processed twice, it is only saved once.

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

This repository provides multiple implementations for scraping Groupon Product Data pages:

### Python Implementations

- [Playwright - Product Data](./python/playwright/product_data/README.md)
- [Selenium - Product Data](./python/selenium/product_data/README.md)

### Node.js Implementations

- [Cheerio - Product Data](./node/cheerio-axios/product_data/README.md)
- [Playwright - Product Data](./node/playwright/product_data/README.md)
- [Puppeteer - Product Data](./node/puppeteer/product_data/README.md)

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

The scraper supports concurrent requests using `ThreadPoolExecutor`.

**Recommendations:**
- Start with minimal concurrency (e.g., 5 threads) for testing.
- Gradually increase based on your ScrapeOps plan limits.
- Monitor for rate limiting or blocking.

### Output Format

Data is saved in JSONL format (one JSON object per line):
- Efficient for large datasets.
- Easy to process line-by-line.
- Can be imported into databases or data processing tools.
- Each line is a complete, valid JSON object.

### Memory Usage

The scraper processes data incrementally:
- Products are written to file immediately after extraction.
- No need to load entire dataset into memory.
- Suitable for scraping large pages.

## Best Practices

1. **Respect Rate Limits**: Use appropriate delays and concurrency settings.
2. **Monitor ScrapeOps Usage**: Track your API usage in the ScrapeOps dashboard.
3. **Handle Errors Gracefully**: Implement proper error handling and logging.
4. **Validate URLs**: Ensure URLs are valid Groupon pages before scraping.
5. **Update Selectors**: Groupon may change HTML structure; update selectors as needed.
6. **Test Regularly**: Test scrapers regularly to catch breaking changes early.

## Support & Resources

- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Framework Documentation**: See BeautifulSoup documentation.
- **Example Output**: See `example-data/product_data.json` for sample data structure.
- **Scraper Code**: See `scraper/groupon_scraper_product_data_v1.py` for implementation details.

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Groupon's Terms of Service and robots.txt when using this scraper.