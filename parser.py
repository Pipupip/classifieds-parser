"""

УНИВЕРСАЛЬНЫЙ ШАБЛОН ПАРСЕРА ОБЪЯВЛЕНИЙ С УВЕДОМЛЕНИЕМ В TELEGRAM

Как использовать:
1. Укажите BOT_TOKEN и CHAT_ID.
2. Укажите URL целевого сайта.
3. Настройте CSS-селекторы / классы для заголовка, цены и ссылки.
4. Запустите скрипт: python parser.py

Скрипт каждые N секунд проверяет новые объявления и отправляет уведомления в Telegram.
"""

import json
import sqlite3
import time
import os
from datetime import datetime

import requests
from bs4 import BeautifulSoup

# ─── НАСТРОЙКИ ─────────────────────────────────────────────
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
CHAT_ID = "YOUR_CHAT_ID_HERE"

# URL страницы, которую парсим
TARGET_URL = "https://example.com/board"

# Интервал проверки (в секундах)
CHECK_INTERVAL = 300  # 5 минут

# CSS-классы элементов на сайте (настройте под свой сайт)
CLASS_TITLE = "post__title"           # класс заголовка объявления
CLASS_PRICE = "post__price"           # класс цены
CLASS_LINK_PARENT = "post__link"      # класс родительской ссылки
CLASS_CONTAINER = "post"              # класс контейнера каждого объявления

# HTML-теги (если нужны не div)
TAG_TITLE = "a"
TAG_PRICE = "span"
TAG_CONTAINER = "div"

# Селекторы (альтернатива классам — полный CSS-селектор)
# Если CLASS_* не сработают, укажите селекторы ниже:
SELECTOR_TITLE = "a.post__title"
SELECTOR_PRICE = "span.post__price"
SELECTOR_LINK = "a.post__link"
SELECTOR_CONTAINER = "div.post"

# Если True — использует SELECTOR_*, иначе CLASS_*
USE_CSS_SELECTORS = False

# ─── БАЗА ДАННЫХ ───────────────────────────────────────────
DB_PATH = os.path.join(os.path.dirname(__file__), "parsed_items.db")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS seen (
            id TEXT PRIMARY KEY,
            title TEXT,
            price TEXT,
            link TEXT,
            seen_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def is_seen(item_id: str) -> bool:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.execute("SELECT 1 FROM seen WHERE id = ?", (item_id,))
    result = cur.fetchone() is not None
    conn.close()
    return result


def mark_seen(item_id: str, title: str, price: str, link: str):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT OR IGNORE INTO seen (id, title, price, link) VALUES (?, ?, ?, ?)",
        (item_id, title, price, link),
    )
    conn.commit()
    conn.close()


# ─── ПАРСИНГ ───────────────────────────────────────────────
def parse_page() -> list[dict]:
    """Возвращает список объявлений: [{id, title, price, link}, ...]"""
    try:
        response = requests.get(TARGET_URL, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "text/html,application/xhtml+xml",
        }, timeout=15)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"[{datetime.now()}] Ошибка запроса: {e}")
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
            print(f"[{datetime.now()}] Ошибка парсинга элемента: {e}")
            continue

    return items


# ─── УВЕДОМЛЕНИЕ В TELEGRAM ───────────────────────────────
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
        print(f"[{datetime.now()}] Отправлено: {item['title']}")
    except requests.RequestException as e:
        print(f"[{datetime.now()}] Ошибка отправки в Telegram: {e}")


# ─── ГЛАВНЫЙ ЦИКЛ ──────────────────────────────────────────
def main():
    print(f"[{datetime.now()}] Парсер запущен. Интервал: {CHECK_INTERVAL}с")
    init_db()

    while True:
        items = parse_page()
        if not items:
            print(f"[{datetime.now()}] Нет данных или ошибка парсинга.")
            time.sleep(CHECK_INTERVAL)
            continue

        new_found = 0
        for item in items:
            if not is_seen(item["id"]):
                mark_seen(item["id"], item["title"], item["price"], item["link"])
                send_telegram(item)
                new_found += 1

        print(f"[{datetime.now()}] Проверено {len(items)} объявлений. Новых: {new_found}")
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()
