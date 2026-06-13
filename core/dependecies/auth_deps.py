from fastapi import Depends, Request, Cookie
import jwt
from core.schemas.auth import TokenPayload
from core.utils.error_handlers import UnauthorizedHTTPException
from core.utils.jwt import decode_token
from core.config import OWNER_USERNAME, OWNER_PASSWORD


def get_cookie_token(req: Request):
    access_token = req.cookies.get("access_token")

    if not access_token:
        raise UnauthorizedHTTPException(detail="Token missing in cookies")
    return access_token


def get_token_payload(access_token: str = Depends(get_cookie_token)) -> TokenPayload:
    try:
        decoded = decode_token(access_token)
        if not decoded:
            raise jwt.PyJWTError

        return TokenPayload.model_validate(decoded)

    except (jwt.PyJWTError, ValueError) as e:
        raise UnauthorizedHTTPException(exception=e)


def owner_protection(access_token: str = Depends(get_cookie_token)) -> TokenPayload:
    data = None
    try:
        decoded = decode_token(access_token)
        if not decoded:
            raise jwt.PyJWTError

        data = TokenPayload.model_validate(decoded)
    except jwt.PyJWTError, ValueError:
        raise UnauthorizedHTTPException()

    if not (data is None) and data.username == OWNER_USERNAME:
        return data
    else:
        raise UnauthorizedHTTPException()
