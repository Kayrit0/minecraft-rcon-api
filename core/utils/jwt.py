import jwt

from core.config import JWT_KEY
from core.utils.error_handlers import BadRequestError


def encode_token(data: dict) -> str:
    return jwt.encode(data, JWT_KEY, algorithm="HS256")


def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, JWT_KEY, algorithms="HS256")
    except jwt.ExpiredSignatureError as e:
        raise BadRequestError("Token expired", exception=e)
    except jwt.InvalidSignatureError as e:
        raise BadRequestError("Invalid signature", exception=e)
    except jwt.InvalidTokenError as e:
        raise BadRequestError("Invalid token", exception=e)
    except jwt.PyJWTError as e:
        raise BadRequestError("General JWT error", exception=e)
