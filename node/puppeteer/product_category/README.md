# Groupon Product Category Scraper - Puppeteer (Node.js)

Automate the extraction of deal listings and category metadata from Groupon using Puppeteer and Node.js. This high-performance scraper captures comprehensive product details, pricing, ratings, and pagination data while utilizing stealth plugins to navigate Groupon's web interface efficiently.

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

- **appliedFilters (array)**: List of active filters including category names and values.
- **bannerImage (string)**: URL to the category's header or promotional banner.
- **breadcrumbs (array)**: Navigation path objects containing page names and URLs.
- **categoryId (string)**: Unique UUID for the specific Groupon category.
- **categoryName (string)**: Human-readable name of the category (e.g., "Outdoor Décor").
- **categoryUrl (string)**: The canonical URL for the category page.
- **description (string)**: SEO description and marketing text for the category.
- **pagination (object)**: Details on current page, total results, and next/previous page links.
- **products (array)**: List of deal objects containing:
    - Product ID, Name, and Brand
    - Price and Pre-discount Price (numbers)
    - Currency (string)
    - Rating and Review Count (numbers)
    - Availability status and Product URL
    - Badges (IsPrime, IsSponsored)
- **subcategories (array)**: Related sub-category links and names.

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
cd node/puppeteer/product_category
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

- `https://www.groupon.com`
- `https://www.groupon.com/goods/v1-outdoor-garden-decor`
- `https://www.groupon.com/goods/[category-name]`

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
| `appliedFilters` | array | Array of objects containing filterName and filterValue |
| `bannerImage` | string | URL of the category banner image |
| `breadcrumbs` | array | List of parent categories with names and URLs |
| `categoryId` | string | Unique identifier for the category |
| `categoryName` | string | The title of the category page |
| `categoryUrl` | string | Full URL of the category |
| `description` | string | Text description of the category |
| `pagination` | object | Includes currentPage, totalResults, and navigation URLs |
| `products` | array | List of individual deal objects found on the page |
| `subcategories` | array | Related categories found within the current view |

### Field Descriptions

- **appliedFilters** (array): Contains a list of object items representing active search refinements.
- **bannerImage** (string): Direct link to the promotional image displayed at the top of the page.
- **breadcrumbs** (array): Hierarchical list of links showing the user's location on the site.
- **categoryId** (string): Internal Groupon UUID for the category.
- **categoryName** (string): The display name of the current category (e.g., Outdoor Décor).
- **categoryUrl** (string): The absolute URL of the category being scraped.
- **description** (string): The marketing or SEO text describing the deals in this section.
- **pagination** (object): Contains nested data regarding result counts and page navigation.
- **products** (array): Contains a list of object items, each representing a specific deal with price and rating data.
- **subcategories** (array): Contains a list of object items for further navigation into narrower categories.

### Field Details
The `products` array contains objects with detailed pricing: `preDiscountPrice` represents the original value, while `price` is the current deal price. `rating` is a float (0-5) and `reviewCount` is an integer.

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

The scraper uses **Puppeteer** with the **Stealth Plugin** to launch a headless browser instance that mimics human behavior. 
1. **Navigation**: It navigates to the provided Groupon category URL.
2. **Extraction**: Once the page is loaded, it utilizes **Cheerio** to parse the HTML DOM. This allows for fast and reliable extraction of structured data from the page source.
3. **Data Processing**: The `DataPipeline` class manages the extracted items, checking for duplicates and normalizing whitespace using helper functions.
4. **Persistence**: Results are streamed into a `.jsonl` file line-by-line to ensure memory efficiency even when dealing with large categories.
5. **Proxying**: All traffic is routed through **ScrapeOps Residential Proxies** to minimize the risk of IP bans.

## Error Handling & Troubleshooting

- **Timeout Errors**: Groupon pages can be heavy. The script includes a 180s timeout. If pages fail to load, check your internet connection or proxy status.
- **Selector Changes**: If fields return empty, Groupon may have updated their class names. Use the debug logging to inspect the HTML.
- **Rate Limiting**: If you receive 403 or 429 errors, increase the `maxRetries` in the `CONFIG` object or reduce `maxConcurrency`.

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

- [Cheerio - Product Category](./node/cheerio-axios/product_category/README.md)
- [Playwright - Product Category](./node/playwright/product_category/README.md)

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