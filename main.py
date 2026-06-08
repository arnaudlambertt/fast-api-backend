import os
from contextlib import asynccontextmanager

import asyncpg
from fastapi import FastAPI, HTTPException, Request

from db.models import User
from db.queries import CREATE_USER, DELETE_USER, GET_USER, LIST_USERS


def build_database_url() -> str:
    user = os.environ.get("POSTGRES_USER", "postgres")
    password = os.environ.get("POSTGRES_PASSWORD", "postgres")
    host = os.environ.get("POSTGRES_HOST", "localhost")
    port = os.environ.get("POSTGRES_PORT", "5432")
    db = os.environ.get("POSTGRES_DB", "app")
    return f"postgresql://{user}:{password}@{host}:{port}/{db}"


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.pool = await asyncpg.create_pool(build_database_url())
    yield
    await app.state.pool.close()


app = FastAPI(lifespan=lifespan)


@app.get("/")
def read_root():
    return {"message": "Hello, World!"}


@app.get("/users", response_model=list[User])
async def list_users(request: Request):
    async with request.app.state.pool.acquire() as conn:
        rows = await conn.fetch(LIST_USERS)
    return [User(**row) for row in rows]


@app.get("/users/{user_id}", response_model=User)
async def get_user(user_id: int, request: Request):
    async with request.app.state.pool.acquire() as conn:
        row = await conn.fetchrow(GET_USER, user_id)
    if row is None:
        raise HTTPException(status_code=404, detail="User not found")
    return User(**row)


@app.post("/users", response_model=User)
async def create_user(name: str, email: str, request: Request):
    async with request.app.state.pool.acquire() as conn:
        row = await conn.fetchrow(CREATE_USER, name, email)
    return User(**row)


@app.delete("/users/{user_id}", status_code=204)
async def delete_user(user_id: int, request: Request):
    async with request.app.state.pool.acquire() as conn:
        await conn.execute(DELETE_USER, user_id)
