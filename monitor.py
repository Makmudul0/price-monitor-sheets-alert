# Price monitor.
# Checks a few product pages, compares with last saved price,
# and logs only the changes. Run it from cron / Task Scheduler.

import csv
import json
import os
import re
from datetime import datetime, timezone

import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0"}

# add your own urls here
TARGETS = [
    {"name": "A Light in the Attic", "url": "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"},
    {"name": "Tipping the Velvet", "url": "https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html"},
]


def get_price(url):
    r = requests.get(url, headers=HEADERS, timeout=20)
    r.raise_for_status()
    r.encoding = "utf-8"

    soup = BeautifulSoup(r.text, "html.parser")
    text = soup.select_one(".price_color").text.strip()
    return float(re.sub(r"[^0-9.]", "", text))


def alert(name, old, new, url):
    # TODO: send telegram / email from here
    print(f"price changed: {name} {old} -> {new}  {url}")


def main():
    old_prices = {}
    if os.path.exists("prices.json"):
        with open("prices.json", encoding="utf-8") as f:
            old_prices = json.load(f)

    changes = []
    for item in TARGETS:
        price = get_price(item["url"])
        old = old_prices.get(item["url"])

        if old is not None and old != price:
            changes.append([
                datetime.now(timezone.utc).isoformat(),
                item["name"], old, price, item["url"],
            ])
            alert(item["name"], old, price, item["url"])

        old_prices[item["url"]] = price

    with open("prices.json", "w", encoding="utf-8") as f:
        json.dump(old_prices, f, indent=2)

    if changes:
        new_file = not os.path.exists("changes.csv")
        with open("changes.csv", "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if new_file:
                writer.writerow(["checked_at_utc", "name", "old_price", "new_price", "url"])
            writer.writerows(changes)

    print("checked", len(TARGETS), "items,", len(changes), "changed")


if __name__ == "__main__":
    main()
