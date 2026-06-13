import os

from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

RCON_PORT = int(os.getenv("RCON_PORT", ""))
RCON_HOST = os.getenv("RCON_HOST", "")
RCON_PASSWORD = os.getenv("RCON_PASSWORD", "")

JWT_KEY = os.getenv("JWT_KEY", "")

OWNER_USERNAME = os.getenv("OWNER_USERNAME", "")
OWNER_PASSWORD = os.getenv("OWNER_PASSWORD", "")

DB_PATH = os.getenv("DB_PATH", "")
