"""
Configuration for scraping filters, image & BER flags,
and Airtable credentials via environment variables.
"""
from typing import List
import os

# Areas & basic filters
AREAS: List[str] = ["Dublin 4", "Dublin 6W", "Rathmines"]
BUDGET_MIN: int = 350_000
BUDGET_MAX: int = 450_000
MIN_BEDROOMS: int = 2
MIN_BATHROOMS: int = 1
PROPERTY_TYPES: List[str] = ["House", "Apartment"]
REQUIRED_FEATURES: List[str] = ["Garden", "Off-street parking"]

# New: images & BER
FETCH_IMAGES: bool = True
IMAGES_PER_LISTING: int = 3       # how many images to scrape/store
FETCH_BER_RATING: bool = True

# Airtable credentials from environment
AIRTABLE_BASE_ID: str = os.getenv("AIRTABLE_BASE_ID", "")
AIRTABLE_TABLE_NAME: str = os.getenv("AIRTABLE_TABLE_NAME", "Daft Listings")
AIRTABLE_API_KEY: str = os.getenv("AIRTABLE_API_KEY", "")