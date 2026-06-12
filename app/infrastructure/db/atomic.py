from __future__ import annotations

from typing import Awaitable, Callable, TypeVar

from sqlalchemy.ext.asyncio import AsyncConnection, AsyncEngine

T = TypeVar("T")
R = TypeVar("R")


class Atomic:
    def __init__(self, engine: AsyncEngine):
        self._engine = engine

    async def run(self, factory: Callable[[AsyncConnection], R], fn: Callable[[R], Awaitable[T]]) -> T:
        async with self._engine.connect() as conn:
            async with conn.begin():
                return await fn(factory(conn))

    async def query(self, factory: Callable[[AsyncConnection], R], fn: Callable[[R], Awaitable[T]]) -> T:
        async with self._engine.connect() as conn:
            return await fn(factory(conn))
