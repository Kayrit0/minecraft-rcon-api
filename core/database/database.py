from tortoise import Tortoise
from .models import User
from core.config import OWNER_USERNAME, OWNER_PASSWORD
from core.utils.crypto import hash_password, check_password


async def init():
    await Tortoise.init(
        db_url="sqlite://db.sqlite3", modules={"models": ["core.database.models"]}
    )
    await Tortoise.generate_schemas()
    if OWNER_PASSWORD == "" or OWNER_USERNAME == "":
        raise Exception("OWNER_USERNAME and OWNER_PASSWORD isnt set")
