import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
CHAT_ID = os.getenv("CHAT_ID", "YOUR_CHAT_ID_HERE")

TARGET_URL = os.getenv("TARGET_URL", "https://example.com/board")

CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "300"))

CLASS_TITLE = os.getenv("CLASS_TITLE", "post__title")
CLASS_PRICE = os.getenv("CLASS_PRICE", "post__price")
CLASS_LINK_PARENT = os.getenv("CLASS_LINK_PARENT", "post__link")
CLASS_CONTAINER = os.getenv("CLASS_CONTAINER", "post")

TAG_TITLE = os.getenv("TAG_TITLE", "a")
TAG_PRICE = os.getenv("TAG_PRICE", "span")
TAG_CONTAINER = os.getenv("TAG_CONTAINER", "div")

SELECTOR_TITLE = os.getenv("SELECTOR_TITLE", "a.post__title")
SELECTOR_PRICE = os.getenv("SELECTOR_PRICE", "span.post__price")
SELECTOR_LINK = os.getenv("SELECTOR_LINK", "a.post__link")
SELECTOR_CONTAINER = os.getenv("SELECTOR_CONTAINER", "div.post")

USE_CSS_SELECTORS = os.getenv("USE_CSS_SELECTORS", "False").lower() == "true"
