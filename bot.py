import logging
import time
from datetime import datetime

from config import CHECK_INTERVAL
from database import init_db, is_seen, mark_seen
from parser import parse_page, send_telegram

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    logger.info(f"Парсер запущен. Интервал: {CHECK_INTERVAL}с")
    init_db()

    while True:
        items = parse_page()
        if not items:
            logger.info("Нет данных или ошибка парсинга.")
            time.sleep(CHECK_INTERVAL)
            continue

        new_found = 0
        for item in items:
            if not is_seen(item["id"]):
                mark_seen(item["id"], item["title"], item["price"], item["link"])
                send_telegram(item)
                new_found += 1

        logger.info(f"Проверено {len(items)} объявлений. Новых: {new_found}")
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()
