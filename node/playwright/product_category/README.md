# Groupon Product Category Scraper - Playwright (Node.js)

This specialized Playwright scraper is designed to extract comprehensive deal listings from Groupon category pages. Built with Node.js, it leverages stealth plugins and ScrapeOps proxy integration to efficiently collect product data, pricing, ratings, and category metadata while navigating Groupon's dynamic content.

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

- **Category Metadata**: Name, ID, URL, and SEO description.
- **Applied Filters**: Active filter names and values (array).
- **Navigation Data**: Full breadcrumb trail with names and URLs (array).
- **Product Details**: Name, Product ID, Brand, and direct URL.
- **Pricing Information**: Current price, pre-discount price, and currency (USD).
- **Social Proof**: Star ratings (number) and total review counts (number).
- **Media**: High-resolution product images and category banner images.
- **Status Flags**: Availability status (e.g., "in_stock"), Prime eligibility, and Sponsored status.
- **Pagination**: Total results, results per page, and navigation links.
- **Subcategories**: Related sub-category links and names.

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install playwright-extra puppeteer-extra-plugin-stealth cheerio
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/playwright/product_category
```

2. Edit the URLs in `scraper/groupon_scraper_product_category_v1.js`:

```javascript
// In groupon_scraper_product_category_v1.js
const url = "https://www.groupon.com/goods/v1-outdoor-garden-decor";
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

- `https://www.groupon.com/goods/[category-name]`
- `https://www.groupon.com/local/[category-name]`
- `https://www.groupon.com/browse/[city]?category=[category]`

Example valid URL: `https://www.groupon.com/goods/v1-outdoor-garden-decor`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```javascript
// ScrapeOps proxy configuration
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
| `appliedFilters` | array | List of active filters applied to the search results |
| `bannerImage` | string | URL of the category header banner image |
| `breadcrumbs` | array | List of parent categories leading to the current page |
| `categoryId` | string | Unique UUID identifier for the category |
| `categoryName` | string | The display name of the current category |
| `categoryUrl` | string | Canonical URL of the category page |
| `description` | string | SEO or marketing description text for the category |
| `pagination` | object | Details including totalResults, totalPages, and current page |
| `products` | array | List of individual deal/product objects found on the page |
| `subcategories` | array | List of related child categories or sub-sections |

### Field Descriptions

- **appliedFilters** (array): Contains a list of object items representing active filters (e.g., `filterName: "category"`).
- **bannerImage** (string): Direct link to the promotional banner image at the top of the page.
- **breadcrumbs** (array): List of objects containing `name` and `url` for navigational hierarchy.
- **categoryId** (string): Internal Groupon identifier (e.g., `94453f0f-a048-4ef2-adf5-b3b99dfbf761`).
- **categoryName** (string): The human-readable title of the page (e.g., "Deals on Outdoor Décor").
- **categoryUrl** (string): The full web address of the scraped category.
- **description** (string): A text summary of the category used for SEO purposes.
- **pagination** (object): Contains `totalResults` (number), `resultsPerPage`, and navigation URL strings.
- **products** (array): The core data list containing individual deal objects (price, rating, reviews, etc.).
- **subcategories** (array): Links to more specific categories within the current view.

### Field Details
The `products` array contains objects with:
- `productId`: Unique ID for the specific deal.
- `price` & `preDiscountPrice`: Numerical values for current and original costs.
- `rating` & `reviewCount`: Numerical social proof metrics.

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

This scraper uses **Playwright** with the **Stealth Plugin** to launch a headless Chromium browser. This approach is necessary for Groupon because the site often relies on JavaScript to render its deal grid and pagination elements.

1. **Navigation**: The scraper initializes a browser context using ScrapeOps Residential Proxies to mask the source IP.
2. **Stealth**: It applies the `puppeteer-extra-plugin-stealth` (adapted for Playwright) to evade common bot-detection scripts.
3. **Extraction**: Once the page is loaded, the script captures the full HTML content and passes it to **Cheerio**. Cheerio is used for high-speed parsing of the DOM to extract specific fields like product names, prices, and IDs.
4. **Data Pipeline**: Extracted items are passed through a `DataPipeline` class which checks for duplicates in real-time and streams the results into a `.jsonl` file to ensure memory efficiency even during large scrapes.

## Error Handling & Troubleshooting

- **Timeout Errors**: Groupon pages can be heavy. The `CONFIG.timeout` is set to 180 seconds to allow for slow proxy responses or heavy JS rendering.
- **Selector Failures**: If Groupon updates their UI, the `extractData` function may return null. Check the console logs for "Error saving data" or "Duplicate item found".
- **Rate Limiting**: If you receive 403 or 429 errors, ensure your ScrapeOps API key is active and consider reducing `maxConcurrency`.

### Debugging

Enable detailed logging:

```javascript
// Enable debug logging
console.log('Debug mode enabled');
console.log('Current URL:', url);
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

- [Cheerio - Product Category](./node/cheerio-axios/product_category/README.md)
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