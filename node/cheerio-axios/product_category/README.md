# Groupon Product Category Scraper - Cheerio (Node.js)

This high-performance Node.js scraper is designed to extract comprehensive deal and product listings from Groupon category pages. Utilizing the Cheerio and Axios stack, the scraper efficiently parses HTML content to capture pricing, availability, and product metadata, integrated with ScrapeOps for robust anti-bot bypass capabilities.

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

- **Product Name**: The full title of the deal or product.
- **Pricing**: Current price and pre-discount (original) price.
- **Currency**: Automatically detected currency code (e.g., USD).
- **Availability**: Stock status (e.g., "in_stock").
- **Product Identifiers**: Unique Product ID and serial numbers.
- **Media**: Arrays of image URLs and video links.
- **Ratings & Reviews**: Aggregate rating scores and individual review data.
- **Descriptions**: Detailed product descriptions and feature lists.
- **Metadata**: Brand information, category classification, and seller details.
- **Specifications**: Technical details and product attributes.

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install cheerio axios
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/cheerio-axios/product_category
```

2. Edit the URLs in `scraper/groupon_scraper_product_category_v1.js`:

```javascript
// In groupon_scraper_product_category_v1.js
const url = "https://example.com/product";
```

3. Run the scraper:

```bash
node groupon_scraper_product_category_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Groupon_com_product_category_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_category.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.groupon.com`
- `https://www.groupon.com/`
- `https://proxy.scrapeops.io/v1/?`
- `https://www.groupon.com/goods/v1-outdoor-garden-decor`

Example URL: `https://proxy.scrapeops.io/v1/?`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```javascript
// ScrapeOps proxy configuration
const proxyUrl = `https://proxy.scrapeops.io/v1/?api_key=${API_KEY}`;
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
| `aggregateRating` | null | null value |
| `availability` | string | String value |
| `brand` | string | String value |
| `category` | string | String value |
| `currency` | string | String value |
| `description` | string | String value |
| `features` | array | Array |
| `images` | array | Array |
| `name` | string | String value |
| `preDiscountPrice` | null | null value |
| `price` | null | null value |
| `productId` | string | String value |
| `reviews` | array | Array |
| `seller` | null | null value |
| `serialNumbers` | array | Array |
| `specifications` | array | Array |
| `url` | string | String value |
| `videos` | array | Array |

### Field Descriptions

- **aggregateRating** (null): The overall rating score calculated from user reviews.
- **availability** (string): Current stock status, typically "in_stock".
- **brand** (string): The manufacturer or brand name of the product.
- **category** (string): The taxonomy or breadcrumb category the product belongs to.
- **currency** (string): The ISO currency code (e.g., USD).
- **description** (string): Full text description of the deal or product.
- **features** (array): A list of key product highlights or features.
- **images** (array): A collection of absolute URLs to product images.
- **name** (string): The title of the product listing.
- **preDiscountPrice** (null): The original "strike-through" price before the discount.
- **price** (null): The current purchase price.
- **productId** (string): Unique identifier for the product on Groupon.
- **reviews** (array): List of individual user reviews and ratings.
- **seller** (null): Information about the merchant providing the deal.
- **serialNumbers** (array): Manufacturer part numbers or unique identifiers.
- **specifications** (array): Technical specs and detailed attributes.
- **url** (string): The direct URL to the product page.
- **videos** (array): Links to video content associated with the listing.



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

The scraper follows a structured pipeline to extract data from Groupon:
1. **Request Initiation**: It uses `axios` to send HTTP GET requests. To bypass blocks, it routes these requests through the ScrapeOps Proxy API.
2. **HTML Parsing**: Once the HTML is retrieved, `cheerio` loads the document, allowing for jQuery-like selection of elements.
3. **Data Extraction**: The script identifies specific CSS selectors for product names, prices, and IDs. It includes helper functions like `makeAbsoluteURL` to clean up relative links and `detectCurrency` to normalize pricing data.
4. **Data Normalization**: Extracted values are cleaned (whitespace removed, types converted) and structured into a standard JSON format.
5. **Persistence**: The `DataPipeline` class manages the saving process, ensuring that duplicates are filtered out before appending the results to a `.jsonl` file.

## Error Handling & Troubleshooting

- **Missing Data**: If certain fields like `price` or `description` return null, Groupon may be serving a different HTML layout. Check if the selectors in the code match the current site structure.
- **Connection Timeouts**: If requests fail frequently, increase the `CONFIG.timeout` value or reduce `CONFIG.maxConcurrency`.
- **API Key Errors**: Ensure your ScrapeOps API key is active and correctly pasted into the `API_KEY` variable.
- **Rate Limiting**: If you receive 429 status codes, ScrapeOps will automatically handle retries, but you may need to slow down your request rate in the `CONFIG` object.

### Debugging

Enable detailed logging:

```javascript
// Enable debug logging
console.log('Debug mode enabled');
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
- [Selenium - Product Category](./python/selenium/product_category/README.md)

### Node.js Implementations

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
- **Scraper Code**: See `scraper/groupon_scraper_product_category_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Groupon's Terms of Service and robots.txt when using this scraper.