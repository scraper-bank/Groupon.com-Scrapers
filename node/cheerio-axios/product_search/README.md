# Groupon Product Search Scraper - Cheerio (Node.js)

This Node.js scraper is designed to extract comprehensive deal listings from Groupon search result pages. Utilizing Axios for HTTP requests and Cheerio for high-speed HTML parsing, it efficiently captures product details, pricing, ratings, and pagination metadata, making it ideal for market research and price monitoring.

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

- **breadcrumbs (array)**: Navigation path leading to the current search results.
- **pagination (object)**: Details including current page, total pages, and links to next/previous pages.
- **products (array)**: List of deals containing:
    - Product Name (string)
    - Product ID (string)
    - Price (number) and Pre-discount Price (number)
    - Currency (string)
    - Ratings (average value and review count)
    - Availability status
    - Brand and Seller information
    - Primary and additional image URLs (array)
    - Promotion details (discount percentages and types)
- **relatedSearches (array)**: Suggested search terms related to the current query.
- **searchMetadata (object)**: Internal metadata regarding the search execution.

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
cd node/cheerio-axios/product_search
```

2. Edit the URLs in `scraper/groupon_scraper_product_search_v1.js`:

```javascript
// In groupon_scraper_product_search_v1.js
const url = "https://www.groupon.com/search?query=sofa+sets";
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

- `https://www.groupon.com/search?query=[KEYWORD]`
- `https://www.groupon.com/browse/[CATEGORY]`
- `https://www.groupon.com/search?query=sofa+sets`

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
| `breadcrumbs` | array | Array of objects containing name and URL for site navigation |
| `pagination` | object | Object containing current page, total pages, and navigation booleans |
| `products` | array | Array of objects representing individual deals/products |
| `relatedSearches` | array | Array of objects containing suggested search terms |
| `searchMetadata` | object | Object containing internal search identifiers and counts |

### Field Descriptions

- **breadcrumbs** (array): Contains a list of object items representing the hierarchical path.
- **pagination** (object): Contains nested data like `currentPage`, `totalPages`, and `hasNextPage`.
- **products** (array): Contains a list of object items including `name`, `price`, `productId`, and `images`.
- **relatedSearches** (array): Contains a list of object items for alternative search queries.
- **searchMetadata** (object): Contains nested technical data about the search result set.

**Product Object Details:**
- `price`: Current sale price (number).
- `preDiscountPrice`: Original price before savings (number).
- `aggregateRating`: Object containing `ratingValue` (float) and `reviewCount` (integer).
- `images`: Array of objects with `url` and `altText`.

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

The scraper follows a structured workflow to extract data from Groupon:
1. **Request Initiation**: It uses `axios` to send a GET request to the target Groupon search URL. To bypass basic blocks, it routes requests through the ScrapeOps Proxy API.
2. **HTML Parsing**: Once the HTML content is retrieved, `cheerio` loads the document, allowing for jQuery-like selection of DOM elements.
3. **Data Extraction**:
    - It identifies the main product grid and iterates through each deal card.
    - It extracts structured data such as prices, titles, and ratings using specific CSS selectors.
    - It handles URL normalization (converting relative links to absolute ones).
4. **Data Pipeline**: Extracted items are passed through a `DataPipeline` class which checks for duplicates based on `productId` before appending the result as a new line in a `.jsonl` file.
5. **Pagination**: The script identifies pagination links to allow for multi-page crawling if extended.

## Error Handling & Troubleshooting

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

### Common Issues
- **Empty Results**: Groupon frequently updates its CSS classes. If the `products` array is empty, inspect the page to see if selectors like `.cui-content` or `[data-id]` have changed.
- **403 Forbidden**: This usually indicates an IP block. Ensure your ScrapeOps API key is valid and that you are using the proxy endpoint.
- **Timeout Errors**: Large search pages may take time to load. Increase the `timeout` value in the `CONFIG` object.

### Retry Logic

The scraper includes retry logic with configurable retry attempts and exponential backoff.

## Alternative Implementations

This repository provides multiple implementations for scraping Groupon Product Search pages:

### Python Implementations

- [BeautifulSoup - Product Search](./python/BeautifulSoup/product_search/README.md)
- [Playwright - Product Search](./python/playwright/product_search/README.md)
- [Selenium - Product Search](./python/selenium/product_search/README.md)

### Node.js Implementations

- [Playwright - Product Search](./node/playwright/product_search/README.md)
- [Puppeteer - Product Search](./node/puppeteer/product_search/README.md)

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