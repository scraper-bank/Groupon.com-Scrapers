# Groupon Product Data Scraper - Puppeteer (Node.js)

This expert-level Node.js scraper is designed to extract comprehensive product information from Groupon deal pages. Utilizing Puppeteer for browser automation and Cheerio for high-speed HTML parsing, it efficiently captures pricing, ratings, seller details, and product specifications while navigating Groupon's dynamic content.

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

- **Product Identity**: Name, Product ID, Brand, and Category
- **Pricing Data**: Current price, Pre-discount price, and Currency (USD)
- **Ratings & Reviews**: Aggregate rating value, review count, and detailed reviews array
- **Media Content**: Product images (array of objects) and videos
- **Availability**: Stock status and serial numbers
- **Seller Information**: Detailed seller object including merchant name and ID
- **Product Details**: Full description, feature lists, and technical specifications

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install puppeteer cheerio
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/puppeteer/product_data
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

- `https://www.groupon.com`
- `https://www.groupon.com/u-love-168-inc`
- `https://www.groupon.com/deals/gg-mp-set-of-2-fabric-cover-swivel-bar-stools-adjustable-counter-height-bar-chairs`

Example URL: `https://www.groupon.com`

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
| `aggregateRating` | object | Object containing nested fields |
| `availability` | string | String value |
| `brand` | string | String value |
| `category` | string | String value |
| `currency` | string | String value |
| `description` | string | String value |
| `features` | array | Array of strings |
| `images` | array | Array of objects |
| `name` | string | String value |
| `preDiscountPrice` | number | Numeric value |
| `price` | number | Numeric value |
| `productId` | string | String value |
| `reviews` | array | Array |
| `seller` | object | Object containing nested fields |
| `serialNumbers` | array | Array of objects |
| `specifications` | array | Array of objects |
| `url` | string | String value |
| `videos` | array | Array |

### Field Descriptions

- **aggregateRating** (object): Contains nested data such as `ratingValue`, `reviewCount`, `bestRating`, and `worstRating`.
- **availability** (string): Current stock status (e.g., "in_stock").
- **brand** (string): The manufacturer or brand name (e.g., "CityLove").
- **category** (string): The breadcrumb or category the product belongs to.
- **currency** (string): The currency code (e.g., "USD").
- **description** (string): Full text description of the deal or product.
- **features** (array): Contains a list of string items highlighting product benefits.
- **images** (array): Contains a list of object items with image URLs and metadata.
- **name** (string): The full title of the Groupon deal.
- **preDiscountPrice** (number): The original price before any Groupon discounts.
- **price** (number): The current purchase price on Groupon.
- **productId** (string): Unique identifier for the product (UUID format).
- **reviews** (array): Contains a list of individual customer review items.
- **seller** (object): Contains nested data about the merchant providing the deal.
- **serialNumbers** (array): Contains a list of object items related to product identification.
- **specifications** (array): Contains a list of object items defining technical attributes (e.g., dimensions, weight).
- **url** (string): The canonical URL of the scraped product page.
- **videos** (array): Contains a list of video links or media items if available.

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

This scraper uses **Puppeteer** to launch a headless browser, which is essential for Groupon as the site often relies on JavaScript to render pricing and deal details. The `puppeteer-extra-plugin-stealth` is utilized to minimize detection by mimicking real user behavior. Once the page is fully loaded, the script passes the HTML content to **Cheerio** for efficient data extraction using CSS selectors.

The script follows a structured pipeline:
1. **Initialization**: Configures the browser and sets up the `DataPipeline` to handle file writing and de-duplication.
2. **Navigation**: Uses Puppeteer to visit the target Groupon URL with a high timeout to ensure heavy assets load.
3. **Extraction**: The `extractData` function uses Cheerio to parse complex nested structures like `aggregateRating` and `specifications`.
4. **Processing**: Extracted data is validated and then streamed into a `.jsonl` file to ensure memory efficiency even when scraping multiple products.

## Error Handling & Troubleshooting

### Common Issues
- **Timeout Errors**: Groupon pages can be heavy. If the scraper fails to load, increase the `CONFIG.timeout` value.
- **Selectors Breaking**: If Groupon updates their frontend UI, the CSS selectors in the `extractData` function may need adjustment.
- **Empty Results**: This usually indicates anti-bot detection. Ensure your ScrapeOps API key is active and residential proxies are enabled.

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
- [Playwright - Product Data](./node/playwright/product_data/README.md)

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