"""Price / listing monitor demo.

Checks a list of public product pages, compares the current price with
the last saved value in prices.json, appends changes to changes.csv and
prints an alert line (swap print_alert for Telegram/email in production).

For client work this runs on a schedule (cron / n8n) and writes to
Google Sheets instead of CSV.
"""
import csv
import json
import os
import re
from datetime import datetime, timezone

import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; PriceMonitor/1.0)"}
STATE_FILE = "prices.json"
LOG_FILE = "changes.csv"

# Demo targets: public practice catalogue pages.
TARGETS = [
    {"name": "Demo Book A", "url": "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"},
    {"name": "Demo Book B", "url": "https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html"},
]


def fetch_price(url):
    response = requests.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()
    response.encoding = 'utf-8'
    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.select_one(".price_color").get_text(strip=True)
    return float(re.sub(r"[^0-9.]", "", text))


def print_alert(name, old, new, url):
    print(f"ALERT: {name} changed {old} -> {new} ({url})")


def main():
    state = {}
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, encoding="utf-8") as f:
            state = json.load(f)

    now = datetime.now(timezone.utc).isoformat()
    changes = []
    for target in TARGETS:
        price = fetch_price(target["url"])
        old = state.get(target["url"])
        if old is not None and old != price:
            changes.append([now, target["name"], old, price, target["url"]])
            print_alert(target["name"], old, price, target["url"])
        state[target["url"]] = price

    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)

    if changes:
        new_file = not os.path.exists(LOG_FILE)
        with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if new_file:
                writer.writerow(["checked_at_utc", "name", "old_price", "new_price", "url"])
            writer.writerows(changes)
    print(f"Checked {len(TARGETS)} targets, {len(changes)} change(s).")


if __name__ == "__main__":
    main()
