import logging
from datetime import datetime

import requests
from bs4 import BeautifulSoup

from config import (
    TARGET_URL, CLASS_TITLE, CLASS_PRICE, CLASS_LINK_PARENT, CLASS_CONTAINER,
    TAG_TITLE, TAG_PRICE, TAG_CONTAINER,
    SELECTOR_TITLE, SELECTOR_PRICE, SELECTOR_LINK, SELECTOR_CONTAINER,
    USE_CSS_SELECTORS, BOT_TOKEN, CHAT_ID,
)

logger = logging.getLogger(__name__)


def parse_page() -> list[dict]:
    try:
        response = requests.get(TARGET_URL, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "text/html,application/xhtml+xml",
        }, timeout=15)
        response.raise_for_status()
    except requests.RequestException as e:
        logger.error(f"Ошибка запроса: {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    if USE_CSS_SELECTORS:
        containers = soup.select(SELECTOR_CONTAINER)
    else:
        containers = soup.find_all(TAG_CONTAINER, class_=CLASS_CONTAINER)

    items = []
    for container in containers:
        try:
            if USE_CSS_SELECTORS:
                title_el = container.select_one(SELECTOR_TITLE)
                price_el = container.select_one(SELECTOR_PRICE)
                link_el = container.select_one(SELECTOR_LINK)
            else:
                title_el = container.find(TAG_TITLE, class_=CLASS_TITLE)
                price_el = container.find(TAG_PRICE, class_=CLASS_PRICE)
                link_el = container.find("a", class_=CLASS_LINK_PARENT)

            if not title_el:
                continue

            title = title_el.get_text(strip=True)
            price = price_el.get_text(strip=True) if price_el else "—"
            link = link_el.get("href", "") if link_el else ""
            if link and not link.startswith("http"):
                from urllib.parse import urljoin
                link = urljoin(TARGET_URL, link)

            item_id = link if link else title

            items.append({
                "id": item_id,
                "title": title,
                "price": price,
                "link": link,
            })
        except Exception as e:
            logger.error(f"Ошибка парсинга элемента: {e}")
            continue

    return items


def send_telegram(item: dict):
    text = (
        f"🚨 <b>Новое объявление!</b>\n\n"
        f"📌 <b>Название:</b> {item['title']}\n"
        f"💰 <b>Цена:</b> {item['price']}\n"
        f"🔗 <b>Ссылка:</b> {item['link']}"
    )
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        resp = requests.post(url, json={
            "chat_id": CHAT_ID,
            "text": text,
            "parse_mode": "HTML",
            "disable_web_page_preview": False,
        }, timeout=10)
        resp.raise_for_status()
        logger.info(f"Отправлено: {item['title']}")
    except requests.RequestException as e:
        logger.error(f"Ошибка отправки в Telegram: {e}")
