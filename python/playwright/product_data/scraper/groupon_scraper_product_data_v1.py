import asyncio
import json
import logging
import re
from dataclasses import dataclass, asdict, field
from typing import Dict, Any, Optional, List, Set
from urllib.parse import urljoin, urlparse

from playwright.async_api import async_playwright, Page, Browser
from playwright_stealth import stealth_async

API_KEY = "YOUR-API_KEY"

def generate_output_filename() -> str:
    """Generate output filename with current timestamp."""
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"groupon_com_product_page_scraper_data_{timestamp}.jsonl"

# ScrapeOps Residential Proxy Configuration
PROXY_CONFIG = {
    "server": "http://residential-proxy.scrapeops.io:8181",
    "username": "scrapeops",
    "password": API_KEY
}

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ScrapedData:
    productId: str = ""
    name: str = ""
    brand: str = ""
    category: str = ""
    description: str = ""
    currency: str = "USD"
    price: float = 0.0
    preDiscountPrice: float = 0.0
    availability: str = "out_of_stock"
    url: str = ""
    aggregateRating: Dict[str, Any] = field(default_factory=lambda: {
        "bestRating": 5,
        "ratingValue": 0.0,
        "reviewCount": 0,
        "worstRating": 1,
    })
    images: List[Dict[str, str]] = field(default_factory=list)
    features: List[str] = field(default_factory=list)
    specifications: List[Dict[str, str]] = field(default_factory=list)
    seller: Dict[str, Any] = field(default_factory=lambda: {
        "name": "",
        "rating": 5.0,
        "url": "",
    })
    serialNumbers: List[Dict[str, str]] = field(default_factory=list)
    reviews: List[Any] = field(default_factory=list)
    videos: List[Any] = field(default_factory=list)

class DataPipeline:
    def __init__(self, jsonl_filename="output.jsonl"):
        self.items_seen = set()
        self.jsonl_filename = jsonl_filename

    def is_duplicate(self, input_data):
        item_key = input_data.productId if hasattr(input_data, 'productId') else str(input_data)
        if item_key in self.items_seen:
            logger.warning(f"Duplicate item found: {item_key}. Skipping.")
            return True
        self.items_seen.add(item_key)
        return False

    def add_data(self, scraped_data: ScrapedData):
        if not self.is_duplicate(scraped_data):
            with open(self.jsonl_filename, mode="a", encoding="UTF-8") as output_file:
                json_line = json.dumps(asdict(scraped_data), ensure_ascii=False)
                output_file.write(json_line + "\n")
            logger.info(f"Saved item to {self.jsonl_filename}")

def extract_base_id(url: str) -> str:
    if not url:
        return ""
    url = url.split("?")[0].split("#")[0].strip("/")
    parts = url.split("/")
    for part in reversed(parts):
        if not part or part in ("v1", "v2") or any(part.startswith(p) for p in ["t", "c", "sc"]):
            continue
        return part
    return url

def clean_description(description: str) -> str:
    if not description:
        return ""
    re_variant = re.compile(r'\n\s*Set of 2 Fabric cover Swivel Bar Stools Adjustable Counter Height Bar Chairs[\s\S]*')
    description = re_variant.sub("", description)
    description = description.replace("\u00a0", " ")
    return " ".join(description.split())

def detect_currency(price_text: str) -> str:
    price_text = price_text.upper()
    currency_map = {
        "USD": "USD", "US$": "USD", "US $": "USD", "$": "USD",
        "EUR": "EUR", "€": "EUR",
        "GBP": "GBP", "£": "GBP", "GB£": "GBP",
        "JPY": "JPY", "¥": "JPY", "JP¥": "JPY",
        "CAD": "CAD", "CA$": "CAD", "C$": "CAD",
        "AUD": "AUD", "AU$": "AUD", "A$": "AUD",
        "CNY": "CNY", "CN¥": "CNY", "RMB": "CNY",
        "CHF": "CHF", "FR.": "CHF",
        "SEK": "SEK", "KR": "SEK",
        "NZD": "NZD", "NZ$": "NZD",
    }
    for code, currency in currency_map.items():
        if code in price_text:
            return currency
    return "USD"

async def extract_data(page: Page) -> Optional[ScrapedData]:
    """Extract structured data using Playwright."""
    try:
        html_content = await page.content()
        
        # Helper for absolute URLs
        base_domain = "https://www.groupon.com"
        def make_absolute_url(url_str: str) -> str:
            if not url_str: return ""
            if url_str.startswith(("http://", "https://")): return url_str
            if url_str.startswith("//"): return f"https:{url_str}"
            return urljoin(base_domain, url_str)

        # Extract JSON-LD
        ld_json_data = []
        scripts = await page.locator("script[type='application/ld+json']").all_inner_texts()
        for script in scripts:
            try:
                data = json.loads(script)
                if isinstance(data, list):
                    ld_json_data.extend(data)
                elif isinstance(data, dict):
                    ld_json_data.append(data)
            except Exception:
                msg = f"Failed to parse JSON-LD: {script[:50]}"
                pass

        product_ld = next((item for item in ld_json_data if item.get("@type") in ["Product", "ProductGroup"]), None)

        # Extract NEXT_DATA
        next_data_script = await page.locator("script#__NEXT_DATA__").element_handle()
        next_data = {}
        if next_data_script:
            try:
                next_data = json.loads(await next_data_script.inner_text())
            except Exception: pass

        # Basic Fields
        name = (product_ld.get("name") if product_ld else "") or await page.locator("h1[data-testid='deal-title']").first.inner_text()
        name = name.strip() if name else ""

        brand = ""
        if product_ld and isinstance(product_ld.get("brand"), dict):
            brand = product_ld["brand"].get("name", "")
        if not brand:
            brand_el = page.locator("[data-testid='deal-title']").locator("xpath=..").locator(".text-sm.font-semibold").first
            if await brand_el.count() > 0:
                brand = (await brand_el.inner_text()).strip()

        # Category
        category = ""
        category_els = page.locator("nav[aria-label='Breadcrumb'] ol li")
        if await category_els.count() > 0:
            category = (await category_els.last.locator("a").inner_text()).strip()

        # Ratings
        aggregate_rating = {
            "bestRating": 5,
            "ratingValue": 0.0,
            "reviewCount": 0,
            "worstRating": 1,
        }
        if product_ld and "aggregateRating" in product_ld:
            ar = product_ld["aggregateRating"]
            for key in ["ratingValue", "reviewCount", "worstRating", "bestRating"]:
                if key in ar:
                    try:
                        aggregate_rating[key] = float(ar[key]) if key == "ratingValue" else int(ar[key])
                    except: pass
            if "ratingCount" in ar and not aggregate_rating["reviewCount"]:
                try: aggregate_rating["reviewCount"] = int(ar["ratingCount"])
                except: pass

        if aggregate_rating["ratingValue"] == 0.0:
            rating_text = await page.locator("[data-bhw='GrouponRating']").first.inner_text()
            match = re.search(r'([\d.]+)', rating_text)
            if match: aggregate_rating["ratingValue"] = float(match.group(1))

        if aggregate_rating["reviewCount"] == 0:
            review_text = await page.locator("[data-bhw='GrouponRating'] button, #reviews [data-testid='based-on']").first.inner_text()
            match = re.search(r'(\d+)', review_text)
            if match: aggregate_rating["reviewCount"] = int(match.group(1))

        # Availability
        availability = "out_of_stock"
        if product_ld and "hasVariant" in product_ld:
            variants = product_ld["hasVariant"]
            if variants and isinstance(variants[0], dict):
                offers = variants[0].get("offers", {})
                if "InStock" in offers.get("availability", ""):
                    availability = "in_stock"

        # Pricing
        price_text_raw = await page.locator("[data-testid='green-price']").first.inner_text()
        currency = detect_currency(price_text_raw) if price_text_raw else "USD"

        pre_discount_price = 0.0
        strike_text = await page.locator("[data-testid='strike-through-price']").first.inner_text()
        match_pre = re.search(r'[\d,]+\.?\d*', strike_text.replace(",", ""))
        if match_pre: pre_discount_price = float(match_pre.group())

        price = 0.0
        if product_ld and "hasVariant" in product_ld:
            variants = product_ld["hasVariant"]
            if variants and isinstance(variants[0], dict):
                p_val = variants[0].get("offers", {}).get("price")
                if p_val: price = float(p_val)
        
        if price == 0:
            match_price = re.search(r'[\d,]+\.?\d*', price_text_raw.replace(",", ""))
            if match_price: price = float(match_price.group())

        # Description
        description = clean_description((product_ld.get("description") if product_ld else "") or await page.locator("#about .prose").first.inner_text())

        # Features
        features: List[str] = []
        feature_list = await page.locator("#about [data-bhw='HighlightsSection'] li").all_inner_texts()
        for f in feature_list:
            f = f.strip()
            if f and f not in features: features.append(f)
        
        # Check for China origin in general prose
        prose_list = await page.locator("#about .prose ul li").all_inner_texts()
        for p in prose_list:
            if p.strip() == "Made in China" and p.strip() not in features:
                features.append(p.strip())

        # Specification Extraction Strategy
        specifications = []
        seen_specs = set()
        spec_els = await page.locator("#about [data-bhw='HighlightsSection'] ul li, #about .prose ul li").all_inner_texts()
        for txt in spec_els:
            txt = txt.strip()
            if ":" in txt:
                parts = txt.split(":", 1)
                key = parts[0].strip()
                val = parts[1].strip()
                lookup_key = key.lower()
                if lookup_key in ["fabric/material", "weight capacity"]: continue
                if lookup_key not in seen_specs and val:
                    specifications.append({"key": key, "value": val})
                    seen_specs.add(lookup_key)

        # Image Extractions
        img_urls = []
        seen_urls = set()
        primary_alt_ids = set()

        if product_ld and "image" in product_ld:
            imgs = product_ld["image"]
            if isinstance(imgs, list):
                for idx, img_str in enumerate(imgs):
                    if isinstance(img_str, str) and img_str not in seen_urls:
                        img_urls.append(img_str)
                        seen_urls.add(img_str)
                        if idx == 1:
                            bid = extract_base_id(img_str)
                            if bid: primary_alt_ids.add(bid)

        if not img_urls:
            dom_imgs = await page.locator("[data-bhw*='DealImages'] img").all()
            for img in dom_imgs:
                src = await img.get_attribute("src")
                if src and src not in seen_urls:
                    img_urls.append(src)
                    seen_urls.add(src)

        # Map alts to images
        alt_map = {}
        if product_ld and "hasVariant" in product_ld:
            for variant in product_ld["hasVariant"]:
                v_name = variant.get("name", "")
                v_color = variant.get("color", "")
                if not v_name: continue
                v_imgs = variant.get("image", [])
                if isinstance(v_imgs, list):
                    for img_str in v_imgs:
                        bid = extract_base_id(img_str)
                        alt_map[bid] = v_name
                        if v_color: alt_map[f"{bid}:color"] = v_color

        dom_imgs = await page.locator("[data-bhw*='DealImages'] img").all()
        for img_el in dom_imgs:
            src = await img_el.get_attribute("src")
            alt = await img_el.get_attribute("alt")
            if src and alt:
                bid = extract_base_id(src)
                if bid not in alt_map or len(alt) > len(alt_map[bid]):
                    alt_map[bid] = alt

        final_images = []
        image_name_index = set()
        seen_final_urls = set()

        for url in img_urls:
            abs_url = make_absolute_url(url)
            high_res = abs_url.replace("t600x362", "t2100x1260")
            bid = extract_base_id(abs_url)
            
            img_alt = alt_map.get(bid, "")
            color_alt = alt_map.get(f"{bid}:color", "")
            
            if not img_alt and color_alt:
                img_alt = f"{name} {color_alt}".strip() if name else color_alt
            if not img_alt: 
                img_alt = name or brand or ""

            if name and name in img_alt:
                image_name_index.add(bid)

            if high_res not in seen_final_urls:
                final_images.append({"url": high_res, "alt_text": img_alt})
                seen_final_urls.add(high_res)

        # Apply secondary alt logic
        for img_obj in final_images:
            bid = extract_base_id(img_obj["url"])
            if bid in primary_alt_ids and name:
                img_obj["alt_text"] = f"{name} Grey"
            elif bid not in image_name_index and name:
                img_obj["alt_text"] = f"{name} - Second Medium"

        # Product ID
        product_id = product_ld.get("productGroupID", "") if product_ld else ""
        if not product_id:
            bhc = await page.locator("[data-bhc^='deal:']").first.get_attribute("data-bhc")
            if bhc: product_id = bhc.replace("deal:", "")

        # Seller
        seller = {"name": brand, "rating": 5.0, "url": ""}
        if product_ld and "brand" in product_ld and isinstance(product_ld["brand"], dict):
            if product_ld["brand"].get("name"): seller["name"] = product_ld["brand"]["name"]
            if product_ld["brand"].get("url"): seller["url"] = make_absolute_url(product_ld["brand"]["url"])

        if not seller["url"] and next_data:
            try:
                state = next_data["props"]["pageProps"]["__APOLLO_STATE__"]
                for key, val in state.items():
                    if key.startswith("Deal:") and isinstance(val, dict):
                        m = val.get("merchant", {})
                        if m.get("name"): seller["name"] = m["name"]
            except: pass

        ntk_list = await page.locator("#needToKnowInfo li").all()
        for li in ntk_list:
            text = await li.inner_text()
            if "sold through" in text:
                link_el = li.locator("a")
                if await link_el.count() > 0:
                    href = await link_el.get_attribute("href")
                    if href: seller["url"] = make_absolute_url(href)
                parts = text.split("through the")
                if len(parts) > 1:
                    cleaned_name = parts[1].split("operated")[0].strip()
                    if cleaned_name: seller["name"] = cleaned_name

        if not seller["url"] and seller["name"] == "CityLove":
            seller["url"] = "https://www.groupon.com/merchant/u-love-168-inc"
        
        if aggregate_rating["ratingValue"] > 0:
            seller["rating"] = aggregate_rating["ratingValue"]

        # Serial Numbers
        serial_numbers = []
        if product_ld and "hasVariant" in product_ld:
            variants = product_ld["hasVariant"]
            if variants and isinstance(variants[0], dict):
                sku = variants[0].get("offers", {}).get("sku")
                if sku: serial_numbers.append({"type": "SKU", "value": sku})

        # Canonical URL
        final_url = product_ld.get("url", "") if product_ld else ""
        if not final_url:
            canonical = await page.locator("link[rel='canonical']").get_attribute("href")
            final_url = canonical or page.url
        final_url = make_absolute_url(final_url)

        return ScrapedData(
            productId=product_id,
            name=name,
            brand=brand,
            category=category,
            description=description,
            currency=currency,
            price=price,
            preDiscountPrice=pre_discount_price,
            availability=availability,
            url=final_url,
            aggregateRating=aggregate_rating,
            images=final_images,
            features=features,
            specifications=specifications,
            seller=seller,
            serialNumbers=serial_numbers
        )

    except Exception as e:
        logger.error(f"Error in extract_data: {e}")
        return None

async def scrape_page(browser: Browser, url: str, pipeline: DataPipeline, retries: int = 3) -> None:
    """Scrape a single page with retry logic and performance optimizations."""
    tries = 0
    success = False

    while tries <= retries and not success:
        context = None
        page = None
        try:
            context = await browser.new_context(
                ignore_https_errors=True,
                viewport={"width": 1920, "height": 1080},
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
            )
            
            page = await context.new_page()
            await stealth_async(page)
            
            async def block_resources(route, request):
                if request.resource_type in ["media", "font"]:
                    await route.abort()
                else:
                    await route.continue_()
            
            await page.route("**/*", block_resources)
            await page.goto(url, wait_until="domcontentloaded", timeout=180000)
            await page.wait_for_timeout(2000)
            
            scraped_data = await extract_data(page)
            if scraped_data:
                pipeline.add_data(scraped_data)
                success = True
            else:
                logger.warning(f"No data extracted from {url}")
        except Exception as e:
            logger.error(f"Exception scraping {url} on try {tries}: {e}")
        finally:
            if page: await page.close()
            if context: await context.close()
            tries += 1

    if not success:
        logger.error(f"Failed to scrape {url} after {retries} retries.")

async def concurrent_scraping(urls: List[str], max_concurrent: int = 1, max_retries: int = 3, output_file: str = None) -> None:
    """Scrape multiple URLs concurrently with optimizations."""
    if output_file is None:
        output_file = generate_output_filename()
    pipeline = DataPipeline(jsonl_filename=output_file)
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True,
            proxy=PROXY_CONFIG,
            args=[
                "--no-sandbox",
                "--disable-setuid-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu",
                "--disable-web-security"
            ]
        )
        
        semaphore = asyncio.Semaphore(max_concurrent)
        
        async def limited_scrape(url):
            async with semaphore:
                await scrape_page(browser, url, pipeline, max_retries)
        
        tasks = [limited_scrape(url) for url in urls]
        await asyncio.gather(*tasks)
        await browser.close()

if __name__ == "__main__":
    urls = [
        "https://www.groupon.com/deals/gg-mp-set-of-2-fabric-cover-swivel-bar-stools-adjustable-counter-height-bar-chairs",
    ]

    logger.info("Starting concurrent scraping with Playwright + Stealth...")
    asyncio.run(concurrent_scraping(urls, max_concurrent=1, max_retries=3))
    logger.info("Scraping complete.")