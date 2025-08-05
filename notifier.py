"""
Console notifier for new listings; hooks for email/SMS can be added later.
"""
from typing import List, Dict
from rich.console import Console
from rich.table import Table

console = Console()


def notify_new_listings(listings: List[Dict]) -> None:
    table = Table(title="New Daft.ie Listings")
    table.add_column("Title", style="bold")
    table.add_column("Price (€)", justify="right")
    table.add_column("Link", overflow="fold")
    if listings and "ber_rating" in listings[0]:
        table.add_column("BER")

    for l in listings:
        row = [l.get("title", ""), str(l.get("price", "")), l.get("url", "")]
        if "ber_rating" in l:
            row.append(l.get("ber_rating", ""))
        table.add_row(*row)

    console.print(table)