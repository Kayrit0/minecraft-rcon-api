import logging
import os

import uvicorn
from fastapi import FastAPI

from core.config import DB_PATH
from handler.v1.auth.auth_view import auth_route
from handler.v1.console.console_view import console_route
from tortoise.contrib.fastapi import register_tortoise

logger = logging.getLogger(__name__)

app = FastAPI()

register_tortoise(
    app,
    db_url=DB_PATH,
    modules={"models": ["core.database.models"]},
    generate_schemas=True,
    add_exception_handlers=True,
)

app.include_router(auth_route)
app.include_router(console_route)

if __name__ == "__main__":
    uvicorn.run("main:app", port=3000)
