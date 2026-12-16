# price-monitor-sheets-alert

Small script to watch product prices.

- saves last price in `prices.json`
- if price changes, adds a row to `changes.csv` and prints an alert
- run it daily/weekly with cron, or from n8n

```bash
pip install -r requirements.txt
python monitor.py
```

Change `TARGETS` in `monitor.py` for your own links.
The `alert()` function is where I plug in Telegram/email when needed.
For Google Sheets, swap the CSV writing part with gspread.
