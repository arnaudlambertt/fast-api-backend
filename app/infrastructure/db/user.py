from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncEngine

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
    def __init__(self, engine: AsyncEngine):
        self._engine = engine

    async def get(self, id: int) -> User | None:
        async with self._engine.connect() as conn:
            row = await AsyncQuerier(conn).get_user(id=id)
            return _to_domain(row) if row is not None else None

    async def list(self) -> list[User]:
        async with self._engine.connect() as conn:
            return [_to_domain(row) async for row in AsyncQuerier(conn).list_users()]

    async def create(self, name: str, email: str) -> User:
        async with self._engine.connect() as conn:
            async with conn.begin():
                row = await AsyncQuerier(conn).create_user(name=name, email=email)
                if row is None:
                    raise RuntimeError("create_user returned no row")
                return _to_domain(row)

    async def delete(self, id: int) -> None:
        async with self._engine.connect() as conn:
            async with conn.begin():
                await AsyncQuerier(conn).delete_user(id=id)
