from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncConnection

from app.domain.user import User

from .postgres.models import User as PostgresUser
from .postgres.user import AsyncQuerier


def _to_domain(row: PostgresUser) -> User:
    return User(
        id=row.id,
        name=row.name,
        email=row.email,
        created_at=row.created_at,
    )


class UserRepository:
    def __init__(self, conn: AsyncConnection):
        self._q = AsyncQuerier(conn)

    async def get(self, id: int) -> User | None:
        row = await self._q.get_user(id=id)
        return _to_domain(row) if row is not None else None

    async def list(self) -> list[User]:
        return [_to_domain(row) async for row in self._q.list_users()]

    async def create(self, name: str, email: str) -> User:
        row = await self._q.create_user(name=name, email=email)
        if row is None:
            raise RuntimeError("create_user returned no row")
        return _to_domain(row)

    async def delete(self, id: int) -> None:
        await self._q.delete_user(id=id)
