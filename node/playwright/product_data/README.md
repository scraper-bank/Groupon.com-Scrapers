# Groupon Product Data Scraper - Playwright (Node.js)

This industrial-grade Node.js scraper leverages the Playwright framework to extract comprehensive product information from Groupon deal pages. It features built-in stealth capabilities, ScrapeOps proxy integration, and a robust data pipeline to handle dynamic content and anti-bot measures effectively.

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

- **Product Identity**: Name (string), Product ID (string), and Brand (string)
- **Pricing & Inventory**: Current price (number), Pre-discount price (number), Currency (string), and Availability status (string)
- **Content**: Detailed description (string) and Category (string)
- **Media**: Images (array of objects with URLs and alt text) and Videos (array)
- **Ratings & Reviews**: Aggregate rating (object with value, count, and scale) and individual Reviews (array)
- **Technical Specs**: Features (array of strings), Specifications (array of objects), and Serial Numbers (array)
- **Merchant Info**: Seller details (object with nested fields)
- **Metadata**: Source URL (string)

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install playwright cheerio
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/playwright/product_data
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
- `http://residential-proxy.scrapeops.io:8181` (Internal proxy testing)

Example: `https://www.groupon.com/deals/gg-mp-set-of-2-fabric-cover-swivel-bar-stools-adjustable-counter-height-bar-chairs`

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
| `aggregateRating` | object | Object containing nested fields (ratingValue, reviewCount, etc.) |
| `availability` | string | Stock status (e.g., "in_stock") |
| `brand` | string | Manufacturer or brand name |
| `category` | string | Product taxonomy/category path |
| `currency` | string | ISO currency code (e.g., "USD") |
| `description` | string | Full product description text |
| `features` | array | List of key product features |
| `images` | array | List of image objects containing URLs and alt text |
| `name` | string | Full title of the deal or product |
| `preDiscountPrice` | number | Original price before savings |
| `price` | number | Current purchase price |
| `productId` | string | Unique identifier for the product |
| `reviews` | array | List of customer review objects |
| `seller` | object | Details about the third-party merchant |
| `serialNumbers` | array | List of identifying serial/model numbers |
| `specifications` | array | Technical specification key-value pairs |
| `url` | string | The source URL of the scraped page |
| `videos` | array | List of product video links |

### Field Descriptions

- **aggregateRating** (object): Contains nested data including `ratingValue` (the score) and `reviewCount`.
- **availability** (string): Current stock status, usually "in_stock".
- **brand** (string): The brand name, such as "CityLove".
- **category** (string): The department or category, e.g., "Bars & Barstools".
- **currency** (string): The currency used for pricing, typically "USD".
- **description** (string): Detailed text content describing the product features and assembly.
- **features** (array): Contains a list of string items highlighting specific attributes like "Weight Capacity".
- **images** (array): Contains a list of object items with `url` and `alt_text`.
- **name** (string): The primary title displayed on the Groupon page.
- **preDiscountPrice** (number): The "was" price or MSRP.
- **price** (number): The actual price the user pays.
- **productId** (string): Groupon's internal unique ID (e.g., c29df1fd-e676-41bd-b87a-37b7789fbc84).
- **reviews** (array): Contains a list of individual review items.
- **seller** (object): Information regarding the merchant fulfilling the deal.
- **serialNumbers** (array): Contains a list of object items for model identification.
- **specifications** (array): Contains a list of object items for technical details.
- **url** (string): The absolute URL of the deal page.
- **videos** (array): Contains a list of video assets associated with the product.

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

This scraper uses **Playwright** to launch a headless browser and navigate to Groupon deal pages. It utilizes the `playwright-extra` package with the `StealthPlugin` to minimize detection by anti-bot systems. 

Once the page is loaded, the scraper captures the HTML content and passes it to **Cheerio** for efficient parsing. The extraction logic identifies specific JSON-LD schemas and HTML selectors to pull product details, pricing, and media. The data is then passed through a `DataPipeline` class which handles deduplication and saves the results incrementally to a JSONL file. This hybrid approach combines the power of browser automation (for JS rendering) with the speed of static parsing.

## Error Handling & Troubleshooting

- **Timeout Errors**: If the page fails to load, increase the `CONFIG.timeout` value.
- **Selector Failures**: Groupon frequently updates its UI. If fields return null, inspect the page and update the extraction selectors.
- **Rate Limiting**: If you encounter 429 errors or blocks, ensure your ScrapeOps API key is active and consider reducing `maxConcurrency`.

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

- [Cheerio - Product Data](./node/cheerio-axios/product_data/README.md)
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