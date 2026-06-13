import logging
from typing import Any

from fastapi import HTTPException


class LoggedHTTPException(HTTPException):
    def __init__(
        self,
        status_code,
        detail=None,
        headers=None,
        exception: Exception | None = None,
    ):
        logging.warning(detail, exc_info=exception)
        super().__init__(status_code, detail, headers)


class NotFoundException(LoggedHTTPException):
    def __init__(
        self,
        detail,
        headers=None,
        exception=None,
    ):
        super().__init__(404, detail, headers, exception)


class InternalServerError(LoggedHTTPException):
    def __init__(
        self,
        detail,
        headers=None,
        exception=None,
    ):
        super().__init__(500, detail, headers, exception)


class BadRequestError(LoggedHTTPException):
    def __init__(
        self,
        detail,
        headers=None,
        exception=None,
    ):
        super().__init__(400, detail, headers, exception)


class InternalDatabaseError(InternalServerError):
    def __init__(
        self,
        detail="internal database error",
        headers=None,
        exception=None,
    ):
        super().__init__(detail, headers, exception)


class UnauthorizedHTTPException(LoggedHTTPException):
    def __init__(
        self,
        detail: Any | None = "bad token",
        exception=None,
    ):
        super().__init__(
            status_code=401,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
            exception=exception,
        )


class ForbiddenError(LoggedHTTPException):
    def __init__(
        self,
        detail: Any | None = None,
        headers=None,
        exception=None,
    ):
        super().__init__(
            status_code=403, detail=detail, headers=headers, exception=exception
        )
