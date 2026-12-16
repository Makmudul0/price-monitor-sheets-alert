# Price Monitor with Change Alerts

Scheduled monitoring for public product/listing pages: check prices,
compare with the last saved value, log only the changes, and alert.

## What it shows
- Change detection against saved state (`prices.json`)
- Append-only change log (`changes.csv`) — easy to swap for Google Sheets
- Alert hook ready for Telegram or email
- Polite requests with timeouts and a clear user-agent

## Run it
```bash
pip install -r requirements.txt
python monitor.py
```
Run it again after a price changes to see the alert and log entry.
Schedule with cron, Task Scheduler, or n8n for daily/weekly checks.

## For client work
Competitor price tracking, new-listing alerts, stock/status monitoring,
Google Sheets/Airtable delivery, Telegram/email notifications.

Public data only. No login, paywall or CAPTCHA bypass.
