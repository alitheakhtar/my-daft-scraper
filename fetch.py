"""
CLI entry: fetch, filter, upsert and notify.
"""
import logging
from scraper import fetch_listings
from airtable_client import upsert_listing
from notifier import notify_new_listings


def main():
    logging.basicConfig(level=logging.INFO)
    listings = fetch_listings()
    new = []
    for l in listings:
        upsert_listing(l)
        new.append(l)
    if new:
        notify_new_listings(new)


if __name__ == "__main__":
    main()