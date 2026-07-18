# Classifieds Parser

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/BeautifulSoup-4-green?style=for-the-badge" alt="BeautifulSoup">
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite" alt="SQLite">
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="License">
</p>

A universal script for monitoring classifieds boards. It automatically collects new listings matching your filters and sends instant notifications to Telegram.

## Features

- Parse listings using CSS selectors
- Deduplication — skips already-sent listings
- Telegram notifications for new matches
- Configurable filters (price, region, category)
- Continuous monitoring mode with configurable interval
- Pure Python, no Selenium required

## Tech Stack

- **Python** 3.8+
- **BeautifulSoup 4**
- **Requests**
- **SQLite**
- **Telegram Bot API**

## Installation

```bash
git clone https://github.com/pipupip/classifieds-parser
cd classifieds-parser
pip install -r requirements.txt
```

## Configuration

Open `parser.py` and set the following variables:

```python
BOT_TOKEN = "your-telegram-bot-token"
CHAT_ID = "your-telegram-chat-id"
TARGET_URL = "https://example.com/listings"
```

You can also configure CSS selectors for parsing and filter parameters (price range, categories, etc.).

## Running

```bash
python parser.py
```

The script will start monitoring and send new listings to your Telegram chat. By default, it checks every 5 minutes.

## Project Structure

```
bot_3_parser/
├── parser.py           # Main parser script
├── requirements.txt    # Dependencies
└── database.py         # Deduplication logic (SQLite)
```

## Deployment

Run on any VPS, Raspberry Pi, or a scheduled task (cron). For 24/7 monitoring, consider deploying on a cloud VPS or using a background process.

---

<p align="center">Built with ❤️ by <a href="https://github.com/pipupip">pipupip</a></p>
