# Placeholder for future configs
from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    APP_NAME = "Todo App"
    DATABASE_URL = os.getenv("DATABASE_URL")

settings = Settings()
