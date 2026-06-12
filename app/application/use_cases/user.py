from typing import Awaitable, Callable, Protocol, TypeVar

from app.domain.user import User, UserNotFound

T = TypeVar("T")
R = TypeVar("R")


class UserRepository(Protocol):
    async def get(self, id: int) -> User | None: ...

    async def list(self) -> list[User]: ...

    async def create(self, name: str, email: str) -> User: ...

    async def delete(self, id: int) -> None: ...


class Atomic(Protocol):
    async def run(self, factory: Callable[..., R], fn: Callable[[R], Awaitable[T]]) -> T: ...

    async def query(self, factory: Callable[..., R], fn: Callable[[R], Awaitable[T]]) -> T: ...


class UserService:
    def __init__(self, atomic: Atomic, factory: Callable[..., UserRepository]):
        self._atomic = atomic
        self._factory = factory

    async def get(self, id: int) -> User:
        user = await self._atomic.query(self._factory, lambda repo: repo.get(id))
        if user is None:
            raise UserNotFound(id)
        return user

    async def list(self) -> list[User]:
        return await self._atomic.query(self._factory, lambda repo: repo.list())

    async def create(self, name: str, email: str) -> User:
        return await self._atomic.run(self._factory, lambda repo: repo.create(name=name, email=email))

    async def delete(self, id: int) -> None:
        await self._atomic.run(self._factory, lambda repo: repo.delete(id))
