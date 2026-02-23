# Groupon Product Data Scraper - Selenium (Python)

This powerful Python scraper is designed to extract comprehensive product information from Groupon deal pages using Selenium and ScrapeOps. It features advanced anti-bot bypass capabilities, handles dynamic content loading, and extracts detailed metadata including pricing, ratings, and seller specifications into structured JSONL format.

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

- **Product Identity**: Name, Product ID, Brand, and Category.
- **Pricing & Availability**: Current Price, Pre-discount Price, Currency (USD), and Stock Availability.
- **User Feedback**: Aggregate Ratings (Value, Count, Best/Worst ratings) and individual Reviews.
- **Media**: High-resolution Image URLs with alt text and Video links.
- **Product Details**: Full Description text, bulleted Features list, and technical Specifications.
- **Merchant Info**: Seller details and Serial Numbers where applicable.
- **Metadata**: Source URL and structured data objects.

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
cd python/selenium/product_data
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

- `https://www.groupon.com/deals/[deal-name]`
- `https://www.groupon.com/goods/[product-name]`
- `https://www.groupon.com/deals/gg-mp-set-of-2-fabric-cover-swivel-bar-stools-adjustable-counter-height-bar-chairs`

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
| `aggregateRating` | object | Object containing rating value, review count, and scale |
| `availability` | string | Stock status (e.g., "in_stock") |
| `brand` | string | The manufacturer or brand name |
| `category` | string | Product breadcrumb or category path |
| `currency` | string | Three-letter ISO currency code |
| `description` | string | Full HTML or text product description |
| `features` | array | List of key product highlights or features |
| `images` | array | List of objects containing image URLs and alt text |
| `name` | string | Full title of the product deal |
| `preDiscountPrice` | number | Original price before savings |
| `price` | number | Current purchase price |
| `productId` | string | Unique Groupon product identifier |
| `reviews` | array | List of individual customer reviews |
| `seller` | object | Information about the third-party merchant |
| `serialNumbers` | array | List of serial or identification numbers |
| `specifications` | array | Technical specs (dimensions, materials, etc.) |
| `url` | string | The source URL of the scraped page |
| `videos` | array | List of associated video content URLs |

### Field Descriptions

- **aggregateRating** (object): Contains nested data including `ratingValue` and `reviewCount`.
- **availability** (string): Current stock status, usually "in_stock".
- **brand** (string): The brand name, e.g., "CityLove".
- **category** (string): The department, e.g., "Bars & Barstools".
- **currency** (string): The currency used for pricing, e.g., "USD".
- **description** (string): Detailed text explaining the product and its usage.
- **features** (array): Contains a list of string items such as "Weight Capacity: 300lbs".
- **images** (array): Contains a list of objects with `url` and `alt_text`.
- **name** (string): The primary title of the deal.
- **preDiscountPrice** (number): The "was" price or MSRP.
- **price** (number): The actual "sale" price.
- **productId** (string): The unique GUID for the deal.
- **reviews** (array): List of user-submitted feedback.
- **seller** (object): Details about the business fulfilling the order.
- **serialNumbers** (array): Identifiers like GTIN or MPN if available.
- **specifications** (array): Key-value pairs of technical attributes.
- **url** (string): The full canonical URL of the deal page.
- **videos** (array): Links to embedded product videos.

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

This scraper uses **Selenium** with `undetected_chromedriver` to mimic a real user session, allowing it to bypass basic automated browser detection.

1. **Initialization**: The script sets up a Selenium WebDriver instance with `selenium-wire` to route traffic through ScrapeOps residential proxies.
2. **Navigation**: It navigates to the Groupon deal URL and uses `WebDriverWait` to ensure the page content is fully rendered.
3. **Extraction**:
   - It utilizes `BeautifulSoup` to parse the rendered HTML for static elements.
   - It uses Selenium selectors to find dynamic elements that might only appear after interaction.
   - It looks for JSON-LD scripts often found in Groupon pages to extract structured product metadata.
4. **Data Processing**: Extracted data is mapped to a `ScrapedData` dataclass, ensuring type safety and consistency.
5. **Output**: The `DataPipeline` class checks for duplicates (using `productId`) and appends the result to a `.jsonl` file.

## Error Handling & Troubleshooting

- **Timeout Errors**: If the page fails to load, the scraper will catch `TimeoutException` and attempt a retry.
- **Selector Changes**: If Groupon updates their UI, the scraper may fail to find specific fields. Check the logs to identify which selectors are failing.
- **Proxy Issues**: Ensure your ScrapeOps API key is active and has remaining credits if you encounter 403 or 407 errors.
- **Headless Detection**: Groupon sometimes blocks headless browsers. The script uses `undetected_chromedriver` to mitigate this.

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

- [BeautifulSoup - Product Data](./python/BeautifulSoup/product_data/README.md)
- [Playwright - Product Data](./python/playwright/product_data/README.md)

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

The scraper supports concurrent requests using `ThreadPoolExecutor`. See the scraper code for configuration options.

**Recommendations:**
- Start with minimal concurrency (2-3 threads) for testing.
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
- **Framework Documentation**: [Selenium Documentation](https://www.selenium.dev/documentation/)
- **Example Output**: See `example-data/product_data.json` for sample data structure
- **Scraper Code**: See `scraper/groupon_scraper_product_data_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Groupon's Terms of Service and robots.txt when using this scraper.