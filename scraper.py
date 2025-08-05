"""
Fetch and parse Daft.ie listings according to config.
"""
import time
import logging
import requests
from bs4 import BeautifulSoup
from typing import List, Dict
from ratelimiter import RateLimiter

from config import *

logger = logging.getLogger(__name__)

# Simple rate limiter: 1 request/second
rate_limiter = RateLimiter(max_calls=1, period=1)


def fetch_search_page(area: str, page: int = 1) -> str:
    url = (
        f"https://www.daft.ie/property-for-sale/{area.replace(' ', '-')}/?page={page}"
    )
    with rate_limiter:
        response = requests.get(url, headers={"User-Agent": "MyScraper/1.0"})
        response.raise_for_status()
        time.sleep(1)  # extra politeness
        return response.text


def parse_listings(html: str) -> List[Dict]:
    soup = BeautifulSoup(html, "html.parser")
    items = []
    for card in soup.select(".search-result__listing"):  # example selector
        # extract ID, title, price, link, bedrooms, bathrooms, area, features
        # TODO: actual selectors & parsing
        items.append({
            "id": card["data-listing-id"],
            "title": card.select_one(".title").get_text(strip=True),
            # ...
        })
    return items


def filter_listings(raw: List[Dict]) -> List[Dict]:
    filtered = []
    for item in raw:
        # Budget, bedrooms, bathrooms, types, features check
        # TODO: implement actual filter logic using config constants
        filtered.append(item)
    return filtered


def fetch_listings() -> List[Dict]:
    all_listings = []
    for area in AREAS:
        html = fetch_search_page(area)
        raw = parse_listings(html)
        filtered = filter_listings(raw)
        all_listings.extend(filtered)
    return all_listings


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    listings = fetch_listings()
    print(f"Found {len(listings)} listings")