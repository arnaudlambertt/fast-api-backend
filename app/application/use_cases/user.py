from typing import Protocol

from app.domain.user import User, UserNotFound


class UserRepository(Protocol):
    async def get(self, id: int) -> User | None: ...

    async def list(self) -> list[User]: ...

    async def create(self, name: str, email: str) -> User: ...

    async def delete(self, id: int) -> None: ...


class UserService:
    def __init__(self, repo: UserRepository):
        self._repo = repo

    async def get(self, id: int) -> User:
        user = await self._repo.get(id)
        if user is None:
            raise UserNotFound(id)
        return user

    async def list(self) -> list[User]:
        return await self._repo.list()

    async def create(self, name: str, email: str) -> User:
        return await self._repo.create(name=name, email=email)

    async def delete(self, id: int) -> None:
        if await self._repo.get(id) is None:
            raise UserNotFound(id)
        await self._repo.delete(id)
