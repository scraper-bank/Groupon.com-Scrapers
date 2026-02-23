# Groupon Product Search Scraper - Playwright (Node.js)

This specialized Groupon scraper allows you to efficiently extract search results, product details, and metadata from Groupon search pages. Built with Node.js and Playwright, it features stealth browser automation and integrated ScrapeOps proxy support to navigate Groupon's search interface and capture structured data including product listings, pricing, and pagination.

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

- **Products (array)**: Detailed list of deals including titles, prices, and high-resolution images.
- **Pagination (object)**: Current page, total pages, and navigation URLs for crawling multiple result pages.
- **Breadcrumbs (array)**: Navigation hierarchy for the current search context.
- **Search Metadata (object)**: Contextual information about the search query and result count.
- **Related Searches (array)**: Suggested alternative search terms provided by Groupon.

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install playwright cheerio playwright-extra puppeteer-extra-plugin-stealth
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/playwright/product_search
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

- `https://www.groupon.com/search?query=[SEARCH_TERM]`
- `https://www.groupon.com/browse/[CATEGORY]`
- `https://www.groupon.com` (Homepage deals)

Example valid URLs:
- `https://www.groupon.com/search?query=massage`
- `https://www.groupon.com/search?query=sofa+sets`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```javascript
// ScrapeOps residential proxy configuration
const PROXY_CONFIG = {
    server: 'http://residential-proxy.scrapeops.io:8181',
    username: 'scrapeops',
    password: API_KEY
};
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
| `breadcrumbs` | array | Array of navigation links leading to the current page |
| `pagination` | object | Object containing nested fields like `currentPage`, `totalPages`, and navigation URLs |
| `products` | array | Array of objects containing deal titles, images, and pricing |
| `relatedSearches` | array | Array of objects containing suggested search terms and links |
| `searchMetadata` | object | Object containing result counts and query-specific metadata |

### Field Descriptions

- **breadcrumbs** (array): Contains a list of items representing the site hierarchy.
- **pagination** (object): Contains nested data regarding the result set's page state.
- **products** (array): Contains a list of object items, each representing a single Groupon deal/product.
- **relatedSearches** (array): Contains a list of object items suggesting similar queries.
- **searchMetadata** (object): Contains nested data about the search execution and results count.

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

This scraper uses **Playwright** with the **Stealth Plugin** to launch a headless Chromium browser. This setup mimics human behavior to bypass basic bot detection. 
1. **Navigation**: The scraper navigates to the specified Groupon search URL using ScrapeOps Residential Proxies.
2. **Extraction**: Once the page loads, the script retrieves the full HTML content and passes it to **Cheerio** for fast, server-side parsing.
3. **Data Processing**: It identifies product cards, extracts nested details (like image arrays and price objects), and formats them into a clean JSON structure.
4. **Persistence**: The `DataPipeline` class checks for duplicate items using a Set and appends each unique result as a new line in a `.jsonl` file to ensure memory efficiency.

## Error Handling & Troubleshooting

- **Timeout Errors**: Groupon pages can be heavy. The script is configured with a 180s timeout. If you experience timeouts, check your proxy connection or increase the `timeout` in the `CONFIG` object.
- **Empty Results**: This often happens if the CSS selectors have changed or the proxy is being blocked. Enable debug logging to inspect the response.
- **Rate Limiting**: If you receive 429 errors, reduce the `maxConcurrency` in the configuration or use a higher-quality proxy tier.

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

The scraper includes retry logic with configurable retry attempts (default: 3) and exponential backoff.

## Alternative Implementations

This repository provides multiple implementations for scraping Groupon Product Search pages:

### Python Implementations

- [BeautifulSoup - Product Search](./python/BeautifulSoup/product_search/README.md)
- [Playwright - Product Search](./python/playwright/product_search/README.md)
- [Selenium - Product Search](./python/selenium/product_search/README.md)

### Node.js Implementations

- [Cheerio - Product Search](./node/cheerio-axios/product_search/README.md)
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