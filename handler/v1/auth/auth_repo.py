from core.database.models import User
from core.schemas.user import CreateUserSchema
from core.utils.error_handlers import InternalDatabaseError, BadRequestError
from tortoise.exceptions import IntegrityError


async def get_user_by_username(username: str):
    try:
        return await User.filter(username=username).first()
    except Exception as e:
        raise InternalDatabaseError(exception=e)


async def create_user(data: CreateUserSchema):
    new_user = User(**data.model_dump(exclude_unset=True))

    try:
        await new_user.save()
    except IntegrityError as e:
        raise BadRequestError("same username is exist yet", exception=e)
    except Exception as e:
        raise InternalDatabaseError(exception=e)

    return new_user
