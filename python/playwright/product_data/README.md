# Groupon Product Data Scraper - Playwright (Python)

This powerful Python scraper is designed to extract comprehensive product information from Groupon using the Playwright framework. It features robust data extraction capabilities, including pricing, ratings, and detailed product specifications, while utilizing Playwright's browser automation to navigate complex page structures. Optimized for reliability, it integrates seamlessly with ScrapeOps for enhanced proxy management and anti-bot bypass.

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

- **Product ID**: Unique identifier for the Groupon deal (string)
- **Product Name**: Full title of the product or deal (string)
- **Brand**: Manufacturer or brand name (string)
- **Category**: Product classification or taxonomy (string)
- **Description**: Detailed text describing the offer (string)
- **Pricing**: Current price and pre-discount/original price (numbers)
- **Currency**: The currency code, e.g., USD (string)
- **Availability**: Stock status, e.g., "in_stock" (string)
- **Aggregate Rating**: Rating value, review count, and scale (object)
- **Images**: List of image URLs and their associated alt text (array)
- **Features**: Key product highlights and bullet points (array)
- **Specifications**: Technical details and product attributes (array)
- **Seller Information**: Merchant name, rating, and store URL (object)
- **Serial Numbers**: Related identifiers like GTIN or MPN (array)
- **Media**: Associated videos and reviews (arrays)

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
cd python/playwright/product_data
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
- `https://www.groupon.com/merchant/[merchant-name]`
- Example: `https://www.groupon.com/deals/gg-mp-set-of-2-fabric-cover-swivel-bar-stools-adjustable-counter-height-bar-chairs`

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
| `aggregateRating` | object | Object containing ratingValue, reviewCount, bestRating, and worstRating |
| `availability` | string | Current stock status (e.g., "in_stock") |
| `brand` | string | The brand name of the product |
| `category` | string | The breadcrumb or category path |
| `currency` | string | Three-letter currency code |
| `description` | string | Full HTML or text description of the product |
| `features` | array | Array of strings highlighting specific product features |
| `images` | array | Array of objects containing "url" and "alt_text" keys |
| `name` | string | The full title of the product |
| `preDiscountPrice` | number | The original price before any savings |
| `price` | number | The current purchase price |
| `productId` | string | The unique UUID or ID for the specific deal |
| `reviews` | array | List of customer reviews |
| `seller` | object | Object containing merchant name, rating, and URL |
| `serialNumbers` | array | List of product identifiers (GTIN, MPN) |
| `specifications` | array | List of technical attribute objects |
| `url` | string | The source URL of the scraped page |
| `videos` | array | List of associated video content URLs |

### Field Descriptions

- **aggregateRating** (object): Contains nested data including the average score and total number of reviews.
- **availability** (string): Indicates if the item is currently purchasable (e.g., in_stock).
- **brand** (string): The manufacturer or brand associated with the deal.
- **category** (string): The primary department or category the item belongs to.
- **currency** (string): The currency used for the pricing fields (e.g., USD).
- **description** (string): The long-form text describing the product details and terms.
- **features** (array): A list of key selling points or physical attributes.
- **images** (array): A collection of image objects with direct links to hosted assets.
- **name** (string): The descriptive name of the Groupon deal.
- **preDiscountPrice** (number): The "was" price or MSRP.
- **price** (number): The actual "sale" price on Groupon.
- **productId** (string): The unique internal identifier used by Groupon for the listing.
- **reviews** (array): A list of individual user ratings and comments.
- **seller** (object): Details about the third-party merchant or Groupon partner.
- **serialNumbers** (array): Industry-standard identifiers for physical goods.
- **specifications** (array): Detailed technical specs (dimensions, materials, etc.).
- **url** (string): The canonical URL of the product page.
- **videos** (array): Any promotional or review videos found on the page.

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

This scraper utilizes **Playwright** for high-fidelity browser automation. It launches a headless browser instance and uses `playwright-stealth` to reduce the likelihood of detection by anti-bot systems. 

1. **Navigation**: The scraper opens a new page and navigates to the target Groupon URL using residential proxies.
2. **Extraction**: Once the page content is loaded, it utilizes a combination of Playwright's locator API and BeautifulSoup to parse the DOM. It specifically looks for JSON-LD data blocks and specific CSS selectors to extract structured data.
3. **Data Processing**: Extracted data is mapped to a `ScrapedData` dataclass, ensuring consistent types and default values.
4. **Persistence**: The `DataPipeline` class handles de-duplication (based on `productId`) and saves each item immediately to a JSONL file.

## Error Handling & Troubleshooting

- **Timeout Errors**: Groupon pages can be heavy. If the scraper fails to load, try increasing the `timeout` in the `goto` function.
- **Selector Changes**: If fields return empty, Groupon may have updated their HTML. Check the logs to see where extraction is failing.
- **Proxy Issues**: If you receive 403 or 407 errors, ensure your ScrapeOps API key is valid and you have remaining credits.
- **Headless Detection**: If you are being blocked, try running with `headless=False` to see if a CAPTCHA is appearing.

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
- **Example Output**: See `example-data/product_data.json` for sample data structure
- **Scraper Code**: See `scraper/groupon_scraper_product_data_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Groupon's Terms of Service and robots.txt when using this scraper.