import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN not found in .env file")

# Put BOTH admin Telegram IDs here
ADMIN_IDS = [
    7409429469,   # Admin 1 ID
    551774174    # Admin 2 ID
]