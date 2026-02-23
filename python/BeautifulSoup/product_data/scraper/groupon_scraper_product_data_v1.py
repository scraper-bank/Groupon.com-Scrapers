import requests
from bs4 import BeautifulSoup, Tag
from urllib.parse import urlencode, urljoin
import json
import re
from concurrent.futures import ThreadPoolExecutor
import logging
from dataclasses import dataclass, asdict, field
from typing import Dict, Any, Optional, List, Union

API_KEY = "YOUR-API_KEY"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ScrapedData:
    aggregateRating: Dict[str, Any] = field(default_factory=dict)
    availability: str = "in_stock"
    brand: str = ""
    category: str = ""
    currency: str = "USD"
    description: str = ""
    features: List[str] = field(default_factory=list)
    images: List[Dict[str, str]] = field(default_factory=list)
    name: str = ""
    preDiscountPrice: float = 0.0
    price: float = 0.0
    productId: str = ""
    reviews: List[Any] = field(default_factory=list)
    seller: Dict[str, Any] = field(default_factory=dict)
    serialNumbers: List[Dict[str, str]] = field(default_factory=list)
    specifications: List[Dict[str, str]] = field(default_factory=list)
    url: str = ""
    videos: List[Any] = field(default_factory=list)

class DataPipeline:
    def __init__(self, jsonl_filename="output.jsonl"):
        self.items_seen = set()
        self.jsonl_filename = jsonl_filename

    def is_duplicate(self, input_data: ScrapedData) -> bool:
        item_key = input_data.productId or input_data.url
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

def generate_output_filename() -> str:
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"groupon_com_product_page_scraper_data_{timestamp}.jsonl"

def extract_data(soup: BeautifulSoup) -> Optional[ScrapedData]:
    """Extract structured data from HTML using BeautifulSoup, replicating Go logic."""
    
    def make_absolute_url(url_str: str) -> str:
        if not url_str:
            return ""
        if url_str.startswith(("http://", "https://")):
            return url_str
        if url_str.startswith("//"):
            return "https:" + url_str
        domain = "https://www.groupon.com"
        if url_str.startswith("/"):
            return domain + url_str
        return f"{domain}/{url_str}"

    def parse_price(price_text: str) -> float:
        if not price_text:
            return 0.0
        clean_text = price_text.replace(",", "")
        match = re.search(r"[\d,]+\.?\d*", clean_text)
        if match:
            try:
                return float(match.group())
            except ValueError:
                return 0.0
        return 0.0

    def collapse_spaces(text: str) -> str:
        if not text:
            return ""
        return " ".join(text.split()).strip()

    def normalize_image_url(url_str: str, size: str) -> str:
        if not url_str:
            return ""
        if "grouponcdn.com" in url_str:
            normalized = re.sub(r"/v1/(c|t|sc)\d+x\d+", f"/v1/{size}", url_str)
            if normalized == url_str and "/v1/" in url_str:
                if url_str.endswith("/v1/"):
                    normalized = url_str + size + ".webp"
                elif url_str.endswith("/v1"):
                    normalized = url_str + "/" + size + ".webp"
            return normalized
        return url_str

    json_ld = None
    for script in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(script.get_text())
            items = data if isinstance(data, list) else [data]
            for item in items:
                if item.get("@type") in ["ProductGroup", "Product"]:
                    json_ld = item
                    break
            if json_ld: break
        except Exception:
            continue

    next_data = {}
    next_script = soup.find("script", id="__NEXT_DATA__")
    if next_script:
        try:
            next_data = json.loads(next_script.get_text())
        except Exception:
            pass

    # Rating
    rating_val = 0.0
    review_count = 0
    if json_ld and "aggregateRating" in json_ld:
        ar = json_ld["aggregateRating"]
        rating_val = float(ar.get("ratingValue", 0))
        review_count = int(ar.get("ratingCount", 0))
    
    if rating_val == 0:
        rating_section = soup.select_one("#reviews, [data-bhw='CustomerReviewSection'], .rating-container")
        if rating_section:
            rt_el = rating_section.select_one("[data-testid='rating'], .text-h1")
            if rt_el:
                try:
                    rating_val = float(rt_el.get_text().strip())
                except ValueError:
                    rating_val = 0.0

    aggregate_rating = {
        "bestRating": 5,
        "ratingValue": rating_val,
        "reviewCount": review_count,
        "worstRating": 5,
    }

    # Availability
    avail = "in_stock"
    if json_ld and "hasVariant" in json_ld:
        variants = json_ld["hasVariant"]
        if variants and isinstance(variants, list):
            offers = variants[0].get("offers", {})
            if "SoldOut" in offers.get("availability", ""):
                avail = "out_of_stock"

    # Brand
    brand = ""
    if json_ld and isinstance(json_ld.get("brand"), dict):
        brand = json_ld["brand"].get("name", "")
    if not brand:
        brand_el = soup.select_one("[title='CityLove'], .text-muted span[title]")
        brand = brand_el.get_text().strip() if brand_el else ""

    # Category
    cat = ""
    cat_scripts = soup.find_all("script", type="application/ld+json")
    for script in cat_scripts:
        try:
            data = json.loads(script.get_text())
            items = data if isinstance(data, list) else [data]
            for item in items:
                if item.get("@type") == "BreadcrumbList":
                    names = []
                    for element in item.get("itemListElement", []):
                        name = element.get("name", "").strip()
                        if name and name != "Goods":
                            names.append(name)
                    if names:
                        cat = " > ".join(names[-2:]) if len(names) >= 2 else " > ".join(names)
                        break
            if cat: break
        except Exception:
            continue

    # Currency
    currency = "USD"
    if json_ld and "hasVariant" in json_ld:
        variants = json_ld["hasVariant"]
        if variants and isinstance(variants, list):
            currency = variants[0].get("offers", {}).get("priceCurrency", "USD")

    # Description
    desc = json_ld.get("description", "") if json_ld else ""
    if not desc:
        try:
            apollo = next_data.get("props", {}).get("pageProps", {}).get("apolloState", {})
            for key, val in apollo.items():
                if isinstance(val, dict) and val.get("aboutDealHtml"):
                    frag = BeautifulSoup(val["aboutDealHtml"], "html.parser")
                    text = collapse_spaces(frag.get_text())
                    if "Product Features" in text:
                        desc = text
                        break
        except Exception:
            pass
    
    if "Product Features" in desc:
        match = re.search(r"Product Features.*", desc)
        if match:
            desc = match.group().strip()
        cut_idx = desc.find("Set of 2")
        if cut_idx > 0:
            desc = desc[:cut_idx].strip()
    desc = collapse_spaces(desc)

    # Features
    features = []
    seen_features = set()
    highlight_lis = soup.select("[data-bhw='HighlightsSection'] li")
    for li in highlight_lis:
        txt = li.get_text().strip()
        if txt and txt not in seen_features and "Made in" not in txt:
            features.append(txt)
            seen_features.add(txt)
    
    if not features:
        about_lis = soup.select("#about ul li")
        for li in about_lis:
            txt = li.get_text().strip()
            if txt and txt not in seen_features and "Made in" not in txt and "sold through" not in txt:
                features.append(txt)
                seen_features.add(txt)

    # Images
    final_images = [] # List of dicts with url/alt_text
    seen_urls = set()
    color_by_prefix = {}
    color_images = []

    # Strategy 1: Extract from gallery
    gallery_selectors = "div[data-bhw*='DealImages'] img, button[data-testid*='deal-image'] img"
    for i, img in enumerate(soup.select(gallery_selectors)):
        src = img.get("src") or img.get("data-src", "")
        if not src or "ums/" in src or "icon" in src:
            continue
        alt_text = img.get("alt", "").strip()
        high_res = src
        if "grouponcdn.com" in src:
            size_code = "t2001x1212" if i == 0 else "t2100x1260"
            high_res = normalize_image_url(src, size_code)
        abs_url = make_absolute_url(high_res)
        if abs_url not in seen_urls:
            final_images.append({"url": abs_url, "alt_text": alt_text})
            seen_urls.add(abs_url)

    # Strategy 2: Color swatches
    swatch_selectors = "[data-testid='variant-selector'] img, [role='radiogroup'] img, [data-radix-collection-item] img"
    for img in soup.select(swatch_selectors):
        src = img.get("src") or img.get("data-src", "")
        if not src or "grouponcdn.com" not in src:
            continue
        alt = img.get("alt", "").strip()
        if not alt or alt.lower() in ["grey", "gray"]:
            continue
        prefix = src.split("/v1/")[0]
        if prefix and prefix not in color_by_prefix:
            color_by_prefix[prefix] = alt
        high_res = normalize_image_url(src, "t2100x1260")
        abs_url = make_absolute_url(high_res)
        if not any(ci["url"] == abs_url for ci in color_images):
            color_images.append({"url": abs_url, "color": alt})

    name_prefix = json_ld.get("name", "") if json_ld else ""
    if not name_prefix:
        title_el = soup.select_one("h1[data-testid='deal-title'], .text-h2")
        name_prefix = title_el.get_text().strip() if title_el else ""
    if not name_prefix:
        meta_tag = soup.find("meta", property="og:title")
        name_prefix = meta_tag.get("content", "").strip() if meta_tag else ""

    # Strategy 2b: Process __NEXT_DATA__
    try:
        apollo = next_data.get("props", {}).get("pageProps", {}).get("apolloState", {})
        for key, item in apollo.items():
            if not key.startswith("DealOption:") or not isinstance(item, dict):
                continue
            
            # Extract color trait
            color = ""
            for trait in item.get("traits", []):
                if trait.get("name") == "Color":
                    color = trait.get("value", "")
                    break
            
            if not color or color.lower() in ["grey", "gray"]:
                continue
            
            for img_obj in item.get("images", []):
                url_str = img_obj.get("url", "")
                if not url_str: continue
                prefix = url_str.split("/v1/")[0]
                if prefix and prefix not in color_by_prefix:
                    color_by_prefix[prefix] = color
                
                high_res = normalize_image_url(url_str, "t2100x1260")
                abs_url = make_absolute_url(high_res)
                if abs_url not in seen_urls:
                    final_images.append({
                        "url": abs_url, 
                        "alt_text": f"{name_prefix} {color}".strip()
                    })
                    seen_urls.add(abs_url)
    except Exception:
        pass

    # Merge colors and finalize alt text
    for img in final_images:
        prefix = img["url"].split("/v1/")[0]
        color = color_by_prefix.get(prefix)
        if color and ("Second Medium" in img["alt_text"] or not img["alt_text"]):
            img["alt_text"] = f"{name_prefix} {color}".strip()

    for item in color_images:
        final_images.append({
            "url": item["url"],
            "alt_text": f"{name_prefix} {item['color']}".strip()
        })

    # Strategy 3: JSON-LD Fallback
    if not final_images:
        def process_json_product(obj):
            p_name = obj.get("name", "")
            img_list = obj.get("image", [])
            if isinstance(img_list, str): img_list = [img_list]
            for u in img_list:
                if u and isinstance(u, str):
                    high_res = re.sub(r"/v1/t\d+x\d+", "/v1/t2100x1260", u)
                    abs_u = make_absolute_url(high_res)
                    if abs_u not in seen_urls:
                        final_images.append({"url": abs_u, "alt_text": p_name})
                        seen_urls.add(abs_u)

        for script in soup.find_all("script", type="application/ld+json"):
            try:
                raw = json.loads(script.get_text())
                items = raw if isinstance(raw, list) else [raw]
                for item in items:
                    process_json_product(item)
                    for variant in item.get("hasVariant", []):
                        process_json_product(variant)
            except Exception:
                continue

    # Name cleanup
    name = json_ld.get("name", "") if json_ld else ""
    if not name:
        name_el = soup.select_one("h1[data-testid='deal-title'], .text-h2")
        name = name_el.get_text().strip() if name_el else ""

    # Prices
    price_section = soup.select_one("[data-testid='featured-deal-content'], .layout_deal-page-layout__XE8vj")
    pre_price = 0.0
    if price_section:
        pre_price_el = price_section.select_one("[data-testid='strike-through-price'], .line-through")
        if pre_price_el:
            pre_price = parse_price(pre_price_el.get_text())

    curr_price = 0.0
    if price_section:
        curr_price_el = price_section.select_one("[data-testid='green-price'], .text-green-600")
        if curr_price_el:
            curr_price = parse_price(curr_price_el.get_text())
    
    if curr_price == 0 and json_ld:
        variants = json_ld.get("hasVariant", [])
        if variants and isinstance(variants, list):
            curr_price = float(variants[0].get("offers", {}).get("price", 0))

    # Product ID
    pid = json_ld.get("productGroupID", "") if json_ld else ""
    if not pid:
        bhc_el = soup.select_one("[data-bhc^='deal:']")
        if bhc_el:
            pid = bhc_el.get("data-bhc", "").replace("deal:", "")

    # Seller
    seller_name = brand or "CityLove"
    seller = {
        "name": seller_name,
        "rating": 5,
        "url": "https://www.groupon.com",
    }

    # Serial Numbers (SKUs)
    skus = []
    if json_ld:
        variants = json_ld.get("hasVariant", [])
        if variants and isinstance(variants, list):
            sku_val = variants[0].get("offers", {}).get("sku", "")
            if sku_val:
                skus.append({"type": "SKU", "value": sku_val})

    # Specifications
    specs = []
    specs_seen = set()
    for li in soup.select("#about li"):
        txt = li.get_text()
        if "Made in" in txt:
            val = txt.replace("Made in", "").strip()
            if val and val not in specs_seen:
                specs.append({"key": "Made in", "value": val})
                specs_seen.add(val)

    # URL
    canonical = soup.find("link", rel="canonical")
    canonical_url = make_absolute_url(canonical.get("href", "")) if canonical else ""

    return ScrapedData(
        aggregateRating=aggregate_rating,
        availability=avail,
        brand=brand,
        category=cat,
        currency=currency,
        description=desc,
        features=features,
        images=final_images,
        name=name,
        preDiscountPrice=pre_price,
        price=curr_price,
        productId=pid,
        seller=seller,
        serialNumbers=skus,
        specifications=specs,
        url=canonical_url
    )

def scrape_page(url: str, pipeline: DataPipeline, retries: int = 3) -> None:
    """Scrape a single page with retry logic and proxy integration."""
    payload = {
        "api_key": API_KEY,
        "url": url,
        "optimize_request": True,
    }

    tries = 0
    success = False

    while tries <= retries and not success:
        try:
            proxy_url = 'https://proxy.scrapeops.io/v1/?' + urlencode(payload)
            response = requests.get(proxy_url, timeout=30)

            if response.status_code == 200:
                soup = BeautifulSoup(response.text, "lxml")
                scraped_data = extract_data(soup)
                
                if scraped_data:
                    scraped_data.url = url if not scraped_data.url else scraped_data.url
                    pipeline.add_data(scraped_data)
                    success = True
                else:
                    logger.warning(f"No data extracted from {url}")
            else:
                logger.warning(f"Request failed for {url} with status {response.status_code}")
        except Exception as e:
            logger.error(f"Exception scraping {url}: {e}")
        finally:
            tries += 1

    if not success:
        logger.error(f"Failed to scrape {url} after {retries} retries.")

def concurrent_scraping(urls: List[str], max_threads: int = 1, max_retries: int = 3, output_file: str = None) -> None:
    """Scrape multiple URLs concurrently."""
    if output_file is None:
        output_file = generate_output_filename()
    pipeline = DataPipeline(jsonl_filename=output_file)
    with ThreadPoolExecutor(max_workers=max_threads) as executor:
        futures = [executor.submit(scrape_page, url, pipeline, max_retries) for url in urls]
        for future in futures:
            future.result()

if __name__ == "__main__":
    urls = [
        "https://www.groupon.com/deals/gg-mp-set-of-2-fabric-cover-swivel-bar-stools-adjustable-counter-height-bar-chairs",
    ]

    logger.info("Starting concurrent scraping...")
    concurrent_scraping(urls, max_threads=1, max_retries=3)
    logger.info("Scraping complete.")