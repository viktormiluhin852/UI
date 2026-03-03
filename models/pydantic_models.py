"""Pydantic-модели для тестовых данных."""

from pydantic import BaseModel


class RegisteredUser(BaseModel):
    """Учётные данные зарегистрированного пользователя."""

    email: str
    password: str
