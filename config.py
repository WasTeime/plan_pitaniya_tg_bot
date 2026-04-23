import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
PROXY_URL: str = os.getenv("PROXY_URL", "")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не задан в .env файле")
