# Groupon Product Data Scraper - Cheerio (Node.js)

This efficient Node.js scraper allows you to extract detailed product information from Groupon using Axios and Cheerio. It is designed to capture comprehensive deal data, including pricing, ratings, merchant details, and product specifications, while utilizing ScrapeOps for optimized request handling and anti-bot bypass.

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

- **Product ID**: Unique identifier for the deal (string)
- **Name**: The full title of the product or deal (string)
- **Brand**: The manufacturer or brand name (string)
- **Category**: Full breadcrumb path of the product category (string)
- **Pricing**: Current price and pre-discount price (numbers)
- **Currency**: The currency code, e.g., USD (string)
- **Availability**: Stock status (string)
- **Description**: Detailed product description and features (string)
- **Aggregate Rating**: Rating value, review count, and scale (object)
- **Images**: List of product image URLs (array of objects)
- **Seller**: Information about the merchant providing the deal (object)
- **Specifications**: Technical details and product dimensions (array of objects)
- **Features**: Bulleted list of product highlights (array of strings)
- **Reviews**: Individual customer feedback data (array)
- **Serial Numbers & Videos**: Additional metadata and media (arrays)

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
cd node/cheerio-axios/product_data
```

2. Edit the URLs in `scraper/groupon_scraper_product_data_v1.js`:

```javascript
// In groupon_scraper_product_data_v1.js
const url = "https://www.groupon.com/deals/gg-mp-set-of-2-fabric-cover-swivel-bar-stools-adjustable-counter-height-bar-chairs";
```

3. Run the scraper:

```bash
node groupon_scraper_product_data_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Groupon_com_product_data_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_data.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.groupon.com/deals/[deal-name]`
- `https://www.groupon.com/goods/[product-name]`
- Generic Groupon deal pages and ScrapeOps proxy-wrapped URLs.

Example: `https://www.groupon.com/deals/gg-mp-set-of-2-fabric-cover-swivel-bar-stools-adjustable-counter-height-bar-chairs`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```javascript
// ScrapeOps proxy configuration
const proxyUrl = `https://proxy.scrapeops.io/v1/?api_key=${API_KEY}&url=${encodeURIComponent(targetUrl)}`;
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
| `aggregateRating` | object | Contains ratingValue, reviewCount, bestRating, and worstRating |
| `availability` | string | Stock availability status (e.g., "in_stock") |
| `brand` | string | The brand name of the product |
| `category` | string | Hierarchical category string separated by slashes |
| `currency` | string | Three-letter currency code (e.g., "USD") |
| `description` | string | Full text description of the deal |
| `features` | array | List of key features or highlights |
| `images` | array | Array of objects containing image URLs and metadata |
| `name` | string | The title of the product deal |
| `preDiscountPrice` | number | The original price before savings |
| `price` | number | The current sale price |
| `productId` | string | Unique UUID or identifier for the product |
| `reviews` | array | List of customer reviews |
| `seller` | object | Details about the merchant/seller |
| `serialNumbers` | array | List of identification numbers (GTIN, etc.) |
| `specifications` | array | List of technical specs (dimensions, weight, etc.) |
| `url` | string | The source URL of the product page |
| `videos` | array | List of associated video content |

### Field Descriptions

- **aggregateRating** (object): Contains nested data regarding the overall score and total number of reviews.
- **availability** (string): Indicates if the item is currently purchasable (e.g., "in_stock").
- **brand** (string): The manufacturer or label associated with the product.
- **category** (string): The breadcrumb path, useful for catalog mapping.
- **description** (string): Comprehensive text content describing the item and usage.
- **features** (array): A collection of strings highlighting specific product benefits.
- **images** (array): A list of objects containing URLs to various product views.
- **price/preDiscountPrice** (number): Numeric values representing the cost in the specified currency.
- **seller** (object): Information about the business fulfilling the deal.
- **specifications** (array): Detailed attributes such as "Weight", "Dimensions", and "Material".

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

This scraper uses a high-performance **Node.js** stack featuring **Axios** for HTTP requests and **Cheerio** for HTML parsing. 
1. **Request Phase**: The scraper sends a request to the target Groupon URL via the ScrapeOps Proxy API. This helps bypass basic IP filtering.
2. **Parsing Phase**: Once the HTML is returned, Cheerio loads the document. The scraper targets specific CSS selectors and JSON-LD scripts embedded in the page to extract structured data.
3. **Data Processing**: The `extractData` function maps HTML elements to a clean JSON object, handling edge cases like missing fields or relative URLs (converting them to absolute links).
4. **Data Pipeline**: Extracted items are passed through a `DataPipeline` class which checks for duplicates using the `productId` and appends the results to a `.jsonl` file in real-time.
5. **Concurrency**: The script is configured to handle requests sequentially or concurrently based on the `maxConcurrency` setting.

## Error Handling & Troubleshooting

### Common Issues
- **Empty Results**: This usually happens if Groupon updates its CSS classes. Check the `extractData` function and update selectors.
- **403 Forbidden**: Groupon has detected the scraper. Ensure your ScrapeOps API key is active and consider enabling "Advanced Anti-Bot" features in the ScrapeOps dashboard.
- **Timeouts**: If the page is large or the proxy is slow, increase the `timeout` value in the `CONFIG` object.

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

This repository provides multiple implementations for scraping Groupon Product Data pages:

### Python Implementations

- [BeautifulSoup - Product Data](./python/BeautifulSoup/product_data/README.md)
- [Playwright - Product Data](./python/playwright/product_data/README.md)
- [Selenium - Product Data](./python/selenium/product_data/README.md)

### Node.js Implementations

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
- **Scraper Code**: See `scraper/groupon_scraper_product_data_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Groupon's Terms of Service and robots.txt when using this scraper.