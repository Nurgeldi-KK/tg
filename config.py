import os
from dotenv import load_dotenv

load_dotenv()

# Достаем значения по их именам из .env
TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))