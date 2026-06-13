from fastapi import APIRouter, Depends
from pydantic import BaseModel
from mcrcon import MCRcon

from core.config import RCON_HOST, RCON_PASSWORD, RCON_PORT
from core.dependecies.auth_deps import get_token_payload
from core.schemas.auth import TokenPayload
from core.utils.error_handlers import InternalServerError

console_route = APIRouter(prefix="/cons", tags=["cons"])


class RCONRequest(BaseModel):
    cmd: str


@console_route.post("")
async def make_request(
    rcon_req: RCONRequest, auth: TokenPayload = Depends(get_token_payload)
):
    try:
        with MCRcon(RCON_HOST, RCON_PASSWORD, RCON_PORT) as rcon:
            resp = rcon.command(rcon_req.cmd)
            return resp
    except Exception as e:
        InternalServerError(detail="command execution error", exception=e)
