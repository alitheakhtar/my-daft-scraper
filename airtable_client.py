"""
Upsert listings into Airtable via pyairtable.
"""
import os
from pyairtable import Table
from typing import Dict, Any
from config import AIRTABLE_API_KEY, AIRTABLE_BASE_ID, AIRTABLE_TABLE_NAME


table = Table(AIRTABLE_API_KEY, AIRTABLE_BASE_ID, AIRTABLE_TABLE_NAME)


def upsert_listing(listing: Dict[str, Any]) -> None:
    record_key = listing["id"]
    fields = {
        "Title": listing.get("title"),
        "Price (€)": listing.get("price"),
        "Link": listing.get("url"),
        "Bedrooms": listing.get("bedrooms"),
        "Bathrooms": listing.get("bathrooms"),
        "Area": listing.get("area"),
        "Garden (Y/N)": listing.get("garden"),
        "Parking (Y/N)": listing.get("parking"),
        "BER Rating": listing.get("ber_rating"),
        # Images attachments can be list of URLs
        "Images": listing.get("images"),
    }
    table.create_or_update(
        field_name="Listing ID", field_value=record_key, fields=fields
    )