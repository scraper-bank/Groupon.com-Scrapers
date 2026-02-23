# Groupon Product Search Scraper - Puppeteer (Node.js)

This efficient Node.js scraper uses Puppeteer and Cheerio to extract comprehensive deal listings from Groupon search result pages. It is designed to navigate Groupon's search interface, handle pagination, and capture detailed product information including pricing, ratings, and merchant details while utilizing ScrapeOps for robust anti-bot bypass.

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

- **Breadcrumbs (array)**: Navigation path leading to the current search results.
- **Pagination (object)**: Details on current page, total pages, and links to next/previous pages.
- **Products (array)**: List of deals including Name (string), Product ID (string), and Deal URL (string).
- **Pricing (numbers)**: Current price, pre-discount price, and currency (e.g., USD).
- **Ratings (object)**: Aggregate rating value, review count, and best/worst rating scales.
- **Images (array)**: Main and additional product image URLs with alt text.
- **Promotions (array)**: Discount percentages and savings descriptions.
- **Seller information (object)**: Name of the merchant providing the deal.
- **Search Metadata (object)**: Internal metadata related to the search query and execution.
- **Related Searches (array)**: Suggested alternative search terms.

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
cd node/puppeteer/product_search
```

2. Edit the URLs in `scraper/groupon_scraper_product_search_v1.js`:

```javascript
// In groupon_scraper_product_search_v1.js
const url = "https://www.groupon.com/search?query=patio+furniture";
```

3. Run the scraper:

```bash
node groupon_scraper_product_search_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Groupon_com_product_search_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_search.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.groupon.com`
- `https://www.groupon.com/`
- `https://www.groupon.com/search`
- `https://www.groupon.com/search?query=[SEARCH_TERM]`

Example URL: `https://www.groupon.com/search?query=massage`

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
| `breadcrumbs` | array | Array of objects representing the site hierarchy |
| `pagination` | object | Contains current page, total pages, and navigation state |
| `products` | array | List of individual deal objects found on the page |
| `relatedSearches` | array | Suggested terms related to the current search |
| `searchMetadata` | object | Technical metadata about the search result set |

### Field Descriptions

- **breadcrumbs** (array): Contains a list of object items including `name` and `url`.
- **pagination** (object): Contains nested data such as `currentPage`, `totalPages`, and `hasNextPage`.
- **products** (array): Contains a list of object items including `name`, `price`, `productId`, `images`, and `seller`.
- **relatedSearches** (array): Contains a list of object items representing related keywords.
- **searchMetadata** (object): Contains nested data regarding the search context.

### Field Details
- **Products Array**: Each item includes an `aggregateRating` object with `ratingValue` and `reviewCount`, and a `promotions` array detailing the `discountPercentage`.
- **Images**: Provided as an array of objects containing the absolute `url` and `altText`.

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

This scraper employs a hybrid extraction strategy. It uses **Puppeteer** (with the `stealth` plugin) to launch a headless browser instance, which handles JavaScript execution and mimics real user behavior. Once the page is loaded, the HTML content is passed to **Cheerio**, a fast jQuery-like library, to parse the structured data.

The process follows these steps:
1. **Navigation**: The scraper connects via the ScrapeOps Residential Proxy to the Groupon search URL.
2. **Rendering**: Puppeteer waits for the dynamic content (deal cards) to load.
3. **Extraction**: Cheerio identifies elements like `.card-ui` or search result containers to pull product IDs, prices, and ratings.
4. **Data Pipeline**: Extracted items are passed through a `DataPipeline` class which checks for duplicates before appending them to a JSONL file.

## Error Handling & Troubleshooting

- **Timeout Errors**: Groupon pages can be heavy. Increase the `CONFIG.timeout` value if pages fail to load.
- **Empty Results**: If the scraper returns no products, check if the CSS selectors have changed (Groupon frequently updates their UI).
- **IP Blocks**: If you receive 403 errors, ensure your ScrapeOps API key is valid and that you are using the residential proxy port.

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

This repository provides multiple implementations for scraping Groupon Product Search pages:

### Python Implementations

- [BeautifulSoup - Product Search](./python/BeautifulSoup/product_search/README.md)
- [Playwright - Product Search](./python/playwright/product_search/README.md)
- [Selenium - Product Search](./python/selenium/product_search/README.md)

### Node.js Implementations

- [Cheerio - Product Search](./node/cheerio-axios/product_search/README.md)
- [Playwright - Product Search](./node/playwright/product_search/README.md)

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
- **Example Output**: See `example-data/product_search.json` for sample data structure
- **Scraper Code**: See `scraper/groupon_scraper_product_search_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Groupon's Terms of Service and robots.txt when using this scraper.