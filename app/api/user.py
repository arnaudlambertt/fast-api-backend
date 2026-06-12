from typing import Protocol

from fastapi import APIRouter, Depends, HTTPException, Request

from app.domain.user import User, UserCreate, UserNotFound

router = APIRouter(prefix="/users", tags=["users"])


class UserUseCases(Protocol):
    async def get(self, id: int) -> User: ...

    async def list(self) -> list[User]: ...

    async def create(self, name: str, email: str) -> User: ...

    async def delete(self, id: int) -> None: ...


def get_user_use_cases(request: Request) -> UserUseCases:
    return request.app.state.user_service


@router.get("", response_model=list[User])
async def list_users(use_cases: UserUseCases = Depends(get_user_use_cases)):
    return await use_cases.list()


@router.get("/{user_id}", response_model=User)
async def get_user(
    user_id: int, use_cases: UserUseCases = Depends(get_user_use_cases)
):
    try:
        return await use_cases.get(user_id)
    except UserNotFound:
        raise HTTPException(status_code=404, detail="User not found")


@router.post("", response_model=User, status_code=201)
async def create_user(
    body: UserCreate, use_cases: UserUseCases = Depends(get_user_use_cases)
):
    return await use_cases.create(name=body.name, email=body.email)


@router.delete("/{user_id}", status_code=204)
async def delete_user(
    user_id: int, use_cases: UserUseCases = Depends(get_user_use_cases)
):
    try:
        await use_cases.delete(user_id)
    except UserNotFound:
        raise HTTPException(status_code=404, detail="User not found")
