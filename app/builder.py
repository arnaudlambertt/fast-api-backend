from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI

from app.api.user import router as user_router
from app.application.use_cases.user import UserService
from app.infrastructure.db.postgres.engine import create_engine
from app.infrastructure.db.user import UserRepository
from config import Settings


def build_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()

    engine = create_engine(settings.async_database_url)
    user_service = UserService(UserRepository(engine))

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        yield
        await engine.dispose()

    app = FastAPI(lifespan=lifespan)
    app.include_router(user_router)

    app.state.user_service = user_service

    return app
