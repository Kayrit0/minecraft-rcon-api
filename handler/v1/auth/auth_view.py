from fastapi.routing import APIRouter
from fastapi import Depends, Cookie, Response, Request
from core.dependecies.auth_deps import get_token_payload, owner_protection
from core.schemas.auth import SignInDTO, TokenPayload
from core.schemas.user import CreateUserSchema
from core.utils.error_handlers import BadRequestError
from core.utils.crypto import hash_password, check_password
from .auth_repo import get_user_by_username, create_user
from core.utils.jwt import encode_token
from core.config import OWNER_USERNAME, OWNER_PASSWORD

auth_route = APIRouter(prefix="/auth", tags=["auth"])


@auth_route.post("/sign-in")
async def sign_in(data: SignInDTO, res: Response, req: Request):
    access_token = req.cookies.get("access_token")

    if not (access_token is None):
        raise BadRequestError("you are signed yet")

    if data.username == OWNER_USERNAME and data.password == OWNER_PASSWORD:
        token = encode_token(TokenPayload(username=OWNER_USERNAME).model_dump())
        set_token_cookie(res, token)
        return {"message": "signed"}

    user = await get_user_by_username(data.username)
    if user is None:
        raise BadRequestError("wrong username or password")

    if check_password(data.password, user.password):
        token = encode_token(TokenPayload(username=user.username).model_dump())
        set_token_cookie(res, token)
        return {"message": "signed"}

    return


@auth_route.post("/sign-up")
async def add_admin(
    data: CreateUserSchema, owner_data: TokenPayload = Depends(owner_protection)
):
    await create_user(data)
    return data


def set_token_cookie(res: Response, token: str):
    res.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        max_age=3600,
        samesite="lax",
        secure=False,
    )
