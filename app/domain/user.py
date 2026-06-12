import datetime

import pydantic


class UserCreate(pydantic.BaseModel):
    name: str
    email: pydantic.EmailStr


class User(pydantic.BaseModel):
    id: int
    name: str
    email: str
    created_at: datetime.datetime


class UserNotFound(Exception):
    def __init__(self, id: int):
        self.id = id
        super().__init__(f"user {id} not found")
