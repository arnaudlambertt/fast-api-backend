from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from config import Settings


def create_engine(settings: Settings) -> AsyncEngine:
    return create_async_engine(settings.async_database_url)
