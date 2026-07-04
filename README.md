# ClassifiedsParser — мониторинг объявлений

Скрипт для мониторинга досок объявлений. Автоматически собирает новые объявления по заданным фильтрам и отправляет уведомления в Telegram.

## Возможности

- Парсинг объявлений по CSS-селекторам
- Дедубликация — пропускает уже отправленные объявления
- Уведомления в Telegram о новых находках
- Настраиваемые фильтры (цена, регион, категория)
- Режим непрерывного мониторинга

## Стек

- Python 3.8+
- BeautifulSoup
- Requests
- SQLite
- Telegram Bot API

## Установка

```bash
git clone https://github.com/pipupip/classifieds-parser
cd classifieds-parser
pip install -r requirements.txt
# настройте BOT_TOKEN, CHAT_ID, TARGET_URL
python parser.py
```
