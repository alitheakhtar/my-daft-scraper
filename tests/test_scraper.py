import pytest
from scraper import parse_listings, filter_listings


def test_parse_and_filter_empty():
    html = "<html><body></body></html>"
    parsed = parse_listings(html)
    assert isinstance(parsed, list)
    filtered = filter_listings(parsed)
    assert filtered == []